"""
User Service Layer
Contains business logic for user operations
"""
from db.repositories import UserRepository
from schema.user import User, LoginUser


class UserService:
    """Service layer for user operations"""
    
    def __init__(self, user_repository: UserRepository = None):
        """
        Initialize UserService with repository dependency
        
        Args:
            user_repository: UserRepository instance (defaults to new instance)
        """
        self.repository = user_repository or UserRepository()
    
    async def register_user(self, request_body: User) -> dict:
        """
        Register a new user
        
        Args:
            request_body: User registration data
        
        Returns:
            dict: Registration success message
        
        Raises:
            ValueError: If user already exists or validation fails
            Exception: If database operation fails
        """
        # Check if user already exists
        if await self.repository.user_exists(request_body.email):
            raise ValueError(f"User with email {request_body.email} already exists")
        
        # Create user in database
        result = await self.repository.create_user(
            name=request_body.name,
            email=request_body.email,
            password=request_body.password,  # TODO: Hash password before storing
            address=request_body.address,
            state=request_body.state,
            city=request_body.city,
            pincode=request_body.pincode
        )
        
        return result
    
    async def login_user(self, request_body: LoginUser) -> dict:
        """
        Authenticate user login
        
        Args:
            request_body: User login credentials
        
        Returns:
            dict: Login success message with user info
        
        Raises:
            ValueError: If user not found or password is incorrect
        """
        # Fetch user by email
        user = await self.repository.get_user_by_email(request_body.email)
        
        if user is None:
            raise ValueError("User not found")
        
        # Verify password (TODO: Use proper password hashing/verification)
        if user["password"] != request_body.password:
            raise ValueError("Invalid password")
        
        return {
            "message": "Login successful",
            "user": {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }
        }
    
    async def get_all_users(self) -> dict:
        """
        Get list of all users
        
        Returns:
            dict: List of users and count
        
        Raises:
            ValueError: If database operation fails
        """
        users = await self.repository.get_all_users()
        
        return {
            "total": len(users),
            "users": users
        }
    
    async def get_user_by_email(self, email: str) -> dict:
        """
        Get user details by email
        
        Args:
            email: User's email address
        
        Returns:
            dict: User details
        
        Raises:
            ValueError: If user not found
        """
        user = await self.repository.get_user_by_email(email)
        
        if user is None:
            raise ValueError(f"User with email {email} not found")
        
        return user