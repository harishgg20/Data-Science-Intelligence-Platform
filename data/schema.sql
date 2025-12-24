-- EXTENSIONS
-- CREATE EXTENSION IF NOT EXISTS vector; -- pgvector not installed on host

-- USERS
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(50) UNIQUE,
  password_hash TEXT,
  role VARCHAR(10) DEFAULT 'user',
  created_at TIMESTAMP DEFAULT NOW()
);

-- USER ACTIVITY
CREATE TABLE IF NOT EXISTS user_activity (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id) ON DELETE CASCADE,
  action TEXT,
  page TEXT,
  timestamp TIMESTAMP DEFAULT NOW()
);

-- AI SESSIONS
CREATE TABLE IF NOT EXISTS ai_sessions (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id) ON DELETE CASCADE,
  started_at TIMESTAMP DEFAULT NOW()
);

-- AI HISTORY
CREATE TABLE IF NOT EXISTS ai_history (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id) ON DELETE CASCADE,
  session_id INT REFERENCES ai_sessions(id) ON DELETE SET NULL,
  agent TEXT,
  prompt TEXT,
  response TEXT,
  confidence_score INT,
  -- embedding VECTOR(768), -- Requires pgvector
  embedding FLOAT8[],      -- Fallback to standard array
  created_at TIMESTAMP DEFAULT NOW()
);

-- AI MEMORY SUMMARY
CREATE TABLE IF NOT EXISTS ai_memory_summary (
  user_id INT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  summary TEXT,
  updated_at TIMESTAMP DEFAULT NOW()
);

-- USER PROFILE / PREFERENCES
CREATE TABLE IF NOT EXISTS user_profile (
  user_id INT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  tone TEXT,
  skill_level TEXT,
  explainability_mode BOOLEAN DEFAULT FALSE
);

-- AI EXPERIMENTS (A/B TESTING)
CREATE TABLE IF NOT EXISTS ai_experiments (
  user_id INT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  variant CHAR(1),
  assigned_at TIMESTAMP DEFAULT NOW()
);

-- AI FEEDBACK / SELF-CORRECTION
CREATE TABLE IF NOT EXISTS ai_feedback (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id) ON DELETE SET NULL,
  ai_history_id INT REFERENCES ai_history(id) ON DELETE CASCADE,
  rating INT,
  correction TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- SKILL PROGRESSION
CREATE TABLE IF NOT EXISTS user_skill_progress (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id) ON DELETE CASCADE,
  skill_level TEXT,
  confidence INT,
  recorded_at TIMESTAMP DEFAULT NOW()
);
