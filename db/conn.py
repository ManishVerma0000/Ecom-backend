import os
import pymssql
import asyncio
from concurrent.futures import ThreadPoolExecutor

SERVER = os.getenv("DB_SERVER", "localhost")
DATABASE_NAME = os.getenv("DB_NAME", "FastAPIApp")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

executor = ThreadPoolExecutor(max_workers=5)


def _get_connection_sync(database: str = DATABASE_NAME):
    """Create a synchronous connection to the given database."""
    try:
        connect_args = {
            "server": SERVER,
            "database": database,
            "timeout": 0,
            "appname": "SQL Server Management Studio",
        }

        if DB_USER is not None or DB_PASSWORD is not None:
            connect_args["user"] = DB_USER
            connect_args["password"] = DB_PASSWORD

        return pymssql.connect(**connect_args)
    except Exception as e:
        print("Error connecting to database:", e)
        return None


async def get_connection(database: str = DATABASE_NAME):
    """Create an async-wrapped connection to the given database."""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(executor, _get_connection_sync, database)


def create_database_if_not_exists():
    """Create the application database if it does not already exist."""
    try:
        # Enable autocommit for DDL statements
        connection = pymssql.connect(
            server=SERVER,
            database="master",
            timeout=0,
            appname="SQL Server Management Studio",
            autocommit=True,
            user=DB_USER,
            password=DB_PASSWORD,
        ) if (DB_USER is not None or DB_PASSWORD is not None) else pymssql.connect(
            server=SERVER,
            database="master",
            timeout=0,
            appname="SQL Server Management Studio",
            autocommit=True,
        )
        
        if connection is None:
            return False

        cursor = connection.cursor()
        cursor.execute(f"IF DB_ID(N'{DATABASE_NAME}') IS NULL CREATE DATABASE [{DATABASE_NAME}]")
        return True
    except Exception as e:
        print("Error creating database:", e)
        return False
    finally:
        cursor.close()
        connection.close()



async def create_users_table():
    """Create the users table if it does not already exist."""
    connection = await get_connection()
    if connection is None:
        return False

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            IF OBJECT_ID(N'dbo.users', N'U') IS NULL
            CREATE TABLE dbo.users (
                id INT IDENTITY(1,1) PRIMARY KEY,
                name NVARCHAR(100) NOT NULL,
                email NVARCHAR(100) NOT NULL,
                password NVARCHAR(100) NOT NULL,
                address NVARCHAR(200) NULL,
                state NVARCHAR(100) NULL,
                city NVARCHAR(100) NULL,
                pincode NVARCHAR(20) NULL
            );
            """
        )
        connection.commit()
        return True
    except Exception as e:
        print("Error creating users table:", e)
        return False
    finally:
        if cursor:
            cursor.close()
        connection.close()

async def get_user_details(user_id: int):
    connection=await get_connection()
    if connection is None:
        raise ValueError("Failed to connect to database")
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user_details = cursor.fetchone()
        return user_details if user_details else None
    except Exception as e:
        print("Error fetching user details:", e)
        return None

async def get_user_details_by_email(email: str):
    connection=await get_connection()
    if connection is None:
        raise ValueError("Failed to connect to database")
    
    try:
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user_details = cursor.fetchone()
        return user_details if user_details else None
    except Exception as e:
        print("Error fetching user details by email:", e)
        return None


async def get_users_details():
    """
    list of the users
    """
    connection=await get_connection()
    if connection is None:
        raise ValueError("Failed to connect to database")
    
    try:
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM users")
        user_details = cursor.fetchall()
        return user_details if user_details else None
    except Exception as e:
        print("Error fetching user details:", e)
        return None
    finally:
        cursor.close()
        connection.close()

async def init_db():
    """Initialize the database and create tables automatically."""
    if not create_database_if_not_exists():
        return False
    return await create_users_table()
 

