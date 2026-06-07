"""
Database Repository Layer
Handles all database operations for entities
"""
import asyncio
from db import conn


class UserRepository:
    """Repository for user database operations"""
    
    def __init__(self):
        self.conn_manager = conn
    
    async def create_user(self, name: str, email: str, password: str, 
                         address: str, state: str, city: str, pincode: str) -> dict:
        """
        Create a new user in the database
        
        Args:
            name: User's full name
            email: User's email address
            password: User's password (should be hashed)
            address: User's address
            state: User's state
            city: User's city
            pincode: User's pincode
        
        Returns:
            dict: Success message
            
        Raises:
            ValueError: If database connection fails
            Exception: If query execution fails
        """
        loop = asyncio.get_event_loop()
        connection = await self.conn_manager.get_connection()
        
        if connection is None:
            raise ValueError("Failed to connect to database")
        
        cursor = connection.cursor()
        
        def execute_query():
            cursor.execute(
                "INSERT INTO users (name, email, password, address, state, city, pincode) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (name, email, password, address, state, city, pincode)
            )
            connection.commit()
        
        try:
            await loop.run_in_executor(None, execute_query)
            return {"message": "User created successfully", "email": email}
        except Exception as e:
            raise e
        finally:
            cursor.close()
            connection.close()
    
    async def get_user_by_email(self, email: str) -> dict or None:
        """
        Retrieve user details by email
        
        Args:
            email: User's email address
        
        Returns:
            dict: User details if found, None otherwise
        """
        connection = await self.conn_manager.get_connection()
        
        if connection is None:
            raise ValueError("Failed to connect to database")
        
        cursor = connection.cursor()
        
        try:
            cursor.execute(
                "SELECT id, name, email, password, address, state, city, pincode FROM users WHERE email = %s",
                (email,)
            )
            row = cursor.fetchone()
            
            if row:
                return {
                    "id": row[0],
                    "name": row[1],
                    "email": row[2],
                    "password": row[3],
                    "address": row[4],
                    "state": row[5],
                    "city": row[6],
                    "pincode": row[7]
                }
            return None
        except Exception as e:
            raise e
        finally:
            cursor.close()
            connection.close()
    
    async def get_all_users(self) -> list:
        """
        Retrieve all users from database
        
        Returns:
            list: List of all users
        """
        connection = await self.conn_manager.get_connection()
        
        if connection is None:
            raise ValueError("Failed to connect to database")
        
        cursor = connection.cursor()
        
        try:
            cursor.execute(
                "SELECT id, name, email, address, state, city, pincode FROM users"
            )
            rows = cursor.fetchall()
            
            users = []
            for row in rows:
                users.append({
                    "id": row[0],
                    "name": row[1],
                    "email": row[2],
                    "address": row[3],
                    "state": row[4],
                    "city": row[5],
                    "pincode": row[6]
                })
            return users
        except Exception as e:
            raise e
        finally:
            cursor.close()
            connection.close()
    
    async def user_exists(self, email: str) -> bool:
        """
        Check if user exists by email
        
        Args:
            email: User's email address
        
        Returns:
            bool: True if user exists, False otherwise
        """
        user = await self.get_user_by_email(email)
        return user is not None
