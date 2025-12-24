import os
import bcrypt
import psycopg2
from dotenv import load_dotenv

load_dotenv()

class AuthService:
    def __init__(self):
        self.db_url = os.getenv("DATABASE_URL")

    def get_connection(self):
        return psycopg2.connect(self.db_url)

    def register_user(self, password, email, full_name, role='user'):
        """
        Registers a new user with extended profile. 
        Email is used as the username for uniqueness constraints.
        Returns: (success: bool, message: str)
        """
        try:
            conn = self.get_connection()
            cur = conn.cursor()
            
            # Hash password
            hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

            # We use email as username since we removed username field
            username = email 

            # Hardcoded Super Admin Promotion
            if email.strip().lower() == "harishgouda52001@gmail.com":
                role = "Admin"

            cur.execute("""
                INSERT INTO users (username, password_hash, email, full_name, role)
                VALUES (%s, %s, %s, %s, %s)
            """, (username, hashed_pw, email, full_name, role))
            
            conn.commit()
            cur.close()
            conn.close()
            return True, "User registered successfully."
        
        except psycopg2.errors.UniqueViolation:
            return False, "Email already exists."
        except Exception as e:
            return False, f"Registration error: {str(e)}"

    def login_user(self, email, password):
        """
        Authenticates a user via Email.
        Returns: (user_data: dict or None, message: str)
        """
        try:
            conn = self.get_connection()
            cur = conn.cursor()
            
            cur.execute("""
                SELECT id, username, password_hash, role 
                FROM users 
                WHERE email = %s
            """, (email,))
            
            user = cur.fetchone()
            cur.close()
            conn.close()

            if user:
                user_id, db_username, db_hash, role = user
                
                # Check password
                if bcrypt.checkpw(password.encode('utf-8'), db_hash.encode('utf-8')):
                    
                    # Hardcoded Super Admin Enforcement
                    if email.strip().lower() == "harishgouda52001@gmail.com":
                        role = "Admin"
                        # Optional: Auto-fix DB if it was wrong
                        # cur.execute("UPDATE users SET role = 'Admin' WHERE id = %s", (user_id,))
                        # conn.commit()
                        
                    return {
                        "id": user_id,
                        "username": db_username,
                        "role": role
                    }, "Login successful."
                else:
                    return None, "Invalid password."
            else:
                return None, "User not found."

        except Exception as e:
            return None, f"Login error: {str(e)}"
