import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
from src.logger import logger

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except Exception as e:
        logger.error(f"DB Connection Error: {e}")
        return None

def get_user_history(user_id, limit=50):
    """Fetches text-based AI history for a user."""
    conn = get_db_connection()
    if not conn: return []
    
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT id, prompt, response, created_at, agent 
                FROM ai_history 
                WHERE user_id = %s 
                ORDER BY created_at DESC 
                LIMIT %s
            """, (user_id, limit))
            rows = cur.fetchall()
        return rows
    except Exception as e:
        logger.error(f"Error fetching history: {e}")
        return []
    finally:
        conn.close()

def get_admin_stats():
    """Fetches high-level system stats."""
    conn = get_db_connection()
    if not conn: return {}
    
    stats = {}
    try:
        with conn.cursor() as cur:
            # 1. User Growth
            cur.execute("SELECT COUNT(*) FROM users;")
            stats['total_users'] = cur.fetchone()[0]
            
            # 2. Daily Active Users (Last 24h)
            cur.execute("""
                SELECT COUNT(DISTINCT user_id) 
                FROM user_activity 
                WHERE timestamp > NOW() - INTERVAL '24 hours'
            """)
            stats['dau'] = cur.fetchone()[0]
            
            # 3. Total AI Load
            cur.execute("SELECT COUNT(*) FROM ai_history;")
            stats['total_ai_interactions'] = cur.fetchone()[0]
            
            # 4. Agent Popularity
            cur.execute("""
                SELECT agent, COUNT(*) as c 
                FROM ai_history 
                GROUP BY agent 
                ORDER BY c DESC 
                LIMIT 5
            """)
            stats['agent_usage'] = cur.fetchall()
            
            # 5. A/B Test Distribution
            cur.execute("""
                SELECT variant, COUNT(*) as c 
                FROM ai_experiments 
                GROUP BY variant
            """)
            stats['ab_distribution'] = cur.fetchall()
            
            # 6. Recent Activity
            cur.execute("""
                SELECT u.username, a.action, a.page, a.timestamp 
                FROM user_activity a
                JOIN users u ON a.user_id = u.id
                ORDER BY a.timestamp DESC 
                LIMIT 10
            """)
            stats['recent_logs'] = cur.fetchall()
            
    except Exception as e:
        logger.error(f"Error fetching stats: {e}")
    finally:
        conn.close()
    return stats

def save_interaction(user_id, agent_name, prompt, response_text, confidence_score=0, embedding=None):
    """Saves an AI interaction to the database."""
    conn = get_db_connection()
    if not conn: return
    
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO ai_history (user_id, agent, prompt, response, confidence_score, embedding)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (user_id, agent_name, prompt, response_text, confidence_score, embedding))
            conn.commit()
    except Exception as e:
        logger.error(f"Error saving interaction: {e}")
    finally:
        conn.close()

def search_user_memory(user_id, query_embedding, top_k=5):
    """Semantic search using Python-side Cosine Similarity."""
    import numpy as np
    
    conn = get_db_connection()
    if not conn: return []
    
    results = []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Fetch all embeddings for user
            cur.execute("SELECT id, agent, prompt, response, embedding FROM ai_history WHERE user_id = %s AND embedding IS NOT NULL", (user_id,))
            rows = cur.fetchall()
            
        if not rows: return []

        # Vector math
        query_vec = np.array(query_embedding)
        norm_q = np.linalg.norm(query_vec)
        
        scored_rows = []
        for row in rows:
            if not row['embedding']: continue
            doc_vec = np.array(row['embedding'])
            norm_d = np.linalg.norm(doc_vec)
            
            # Cosine Similarity
            if norm_q == 0 or norm_d == 0:
                score = 0
            else:
                score = np.dot(query_vec, doc_vec) / (norm_q * norm_d)
                
            scored_rows.append((score, row))
            
        # Sort and Top-K
        scored_rows.sort(key=lambda x: x[0], reverse=True)
        results = [{"score": s, **r} for s, r in scored_rows[:top_k]]
            
    except Exception as e:
        logger.error(f"Error searching memory: {e}")
    finally:
        conn.close()
    return results

def get_user_summary(user_id):
    """Fetches the latest AI-generated user profile."""
    conn = get_db_connection()
    if not conn: return None
    
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT summary FROM ai_memory_summary WHERE user_id = %s", (user_id,))
            row = cur.fetchone()
            return row[0] if row else None
    except Exception as e:
        logger.error(f"Error fetching summary: {e}")
        return None
    finally:
        conn.close()

def save_user_summary(user_id, summary):
    """Upserts the AI-generated user profile."""
    conn = get_db_connection()
    if not conn: return
    
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO ai_memory_summary (user_id, summary, updated_at)
                VALUES (%s, %s, NOW())
                ON CONFLICT (user_id) 
                DO UPDATE SET summary = EXCLUDED.summary, updated_at = NOW();
            """, (user_id, summary))
            conn.commit()
    except Exception as e:
        logger.error(f"Error saving summary: {e}")
    finally:
        conn.close()

def save_feedback(user_id, agent_name, rating, feedback_text=None):
    """Saves user feedback (thumbs up/down)."""
    conn = get_db_connection()
    if not conn: return
    
    try:
        with conn.cursor() as cur:
            # linking to most recent history item for this user/agent is a simple heuristic
            # In a real app we'd pass the exact history_id, but for now this is sufficient
            cur.execute("""
                INSERT INTO ai_feedback (user_id, rating, correction, created_at)
                VALUES (%s, %s, %s, NOW())
            """, (user_id, rating, f"Agent: {agent_name} | Note: {feedback_text}"))
            conn.commit()
    except Exception as e:
        logger.error(f"Error saving feedback: {e}")
    finally:
        conn.close()

def log_activity(user_id, action, page_name=None):
    """Logs a user action (e.g., VIEW_PAGE, CLICK_BUTTON)."""
    conn = get_db_connection()
    if not conn: return

    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO user_activity (user_id, action, page, timestamp)
                VALUES (%s, %s, %s, NOW())
            """, (user_id, action, page_name))
            conn.commit()
    except Exception as e:
        logger.error(f"Error logging activity: {e}")
    finally:
        conn.close()

def get_user_dashboard_stats(user_id):
    """Aggregates stats for the user dashboard."""
    conn = get_db_connection()
    if not conn: return {}

    stats = {
        "total_queries": 0,
        "favorite_agent": "None",
        "models_trained": 0,
        "activity_trend": []
    }
    
    try:
        with conn.cursor() as cur:
            # 1. Total Queries
            cur.execute("SELECT COUNT(*) FROM ai_history WHERE user_id = %s", (user_id,))
            stats["total_queries"] = cur.fetchone()[0]
            
            # 2. Favorite Agent
            cur.execute("""
                SELECT agent, COUNT(*) as c 
                FROM ai_history 
                WHERE user_id = %s 
                GROUP BY agent 
                ORDER BY c DESC 
                LIMIT 1
            """, (user_id,))
            row = cur.fetchone()
            if row:
                stats["favorite_agent"] = row[0]
                
            # 3. Models Trained (heuristic: check user_activity for START_TRAINING)
            cur.execute("""
                SELECT COUNT(*) FROM user_activity 
                WHERE user_id = %s AND action = 'START_TRAINING'
            """, (user_id,))
            stats["models_trained"] = cur.fetchone()[0]
            
            # 4. Activity Trend (Last 7 days)
            cur.execute("""
                SELECT DATE(timestamp) as d, COUNT(*) as c
                FROM user_activity
                WHERE user_id = %s AND timestamp > NOW() - INTERVAL '7 days'
                GROUP BY d
                ORDER BY d ASC
            """, (user_id,))
            stats["activity_trend"] = cur.fetchall()

            # 5. Gamification (Phase 17 Bonus)
            # XP Formula: (Queries * 10) + (Models * 50) + (Days Active * 5)
            xp = (stats["total_queries"] * 10) + (stats["models_trained"] * 50)
            
            # Add Days Active factor
            cur.execute("SELECT COUNT(DISTINCT DATE(created_at)) FROM ai_history WHERE user_id = %s", (user_id,))
            days_active = cur.fetchone()[0]
            xp += (days_active * 5)
            
            stats["xp"] = xp
            stats["level"] = int(xp / 1000) + 1
            stats["next_level_xp"] = stats["level"] * 1000
            
    except Exception as e:
        logger.error(f"Error fetching dashboard stats: {e}")
    finally:
        conn.close()
    
    return stats
