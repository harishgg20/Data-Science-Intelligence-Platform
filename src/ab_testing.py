import random
from src.db_ops import get_db_connection

def get_or_assign_variant(user_id):
    """
    Checks if user has an assigned A/B variant.
    If not, randomly assigns 'A' or 'B' and persists it.
    
    Variant A: "Analyst" (Concise, structured)
    Variant B: "Teacher" (Exploratory, usage of metaphors)
    """
    conn = get_db_connection()
    if not conn: return 'A' # Default fallback
    
    variant = 'A'
    try:
        with conn.cursor() as cur:
            # Check existing
            cur.execute("SELECT variant FROM ai_experiments WHERE user_id = %s", (user_id,))
            row = cur.fetchone()
            
            if row:
                variant = row[0]
            else:
                # Assign new
                variant = random.choice(['A', 'B'])
                cur.execute("""
                    INSERT INTO ai_experiments (user_id, variant, assigned_at)
                    VALUES (%s, %s, NOW())
                """, (user_id, variant))
                conn.commit()
                
    except Exception as e:
        print(f"Error in A/B assignment: {e}")
    finally:
        conn.close()
        
    return variant

def get_variant_instruction(variant):
    if variant == 'A':
        return "MODE: ANALYST. Be extremely concise. Use bullet points. Avoid fluff. Focus on data facts."
    elif variant == 'B':
        return "MODE: TEACHER. Be encouraging and explanatory. Use analogies. Engage in a friendly dialogue."
    return ""
