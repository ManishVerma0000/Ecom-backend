"""
FastAPI Application Entry Point
Main application file with startup configuration
"""
from fastapi import FastAPI
from pydantic import BaseModel
from db import conn
from controllers.userController import UserController
from controllers.productController import ProductController

# Initialize FastAPI app
app = FastAPI(
    title="FastAPI User Management",
    description="User management API with authentication",
    version="1.0.0"
)

# Register user controller (routes will be registered automatically)
user_controller = UserController(app)
product_controller=ProductController(app)


# ==================== Startup Events ====================

@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup"""
    print("Creating database if not exists...")
    conn.create_database_if_not_exists()
    
    print("Creating tables...")
    await conn.create_users_table()
    print("Database initialization complete!")


# ==================== Test Endpoints ====================

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/test")
def test():
    """Health check endpoint"""
    return {"message": "Hello World", "status": "ok"}


@app.post("/items/")
def create_item(item: Item):
    """Test endpoint for creating items"""
    return item


# ==================== Root Endpoint ====================

@app.get("/")
def root():
    """Root endpoint with API information"""
    return {
        "message": "FastAPI User Management API",
        "version": "1.0.0",
        "endpoints": {
            "register": "POST /register",
            "login": "POST /login",
            "list_users": "GET /list-of-user",
            "test": "GET /test"
        }
    }

