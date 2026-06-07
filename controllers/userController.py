"""
User Controller
API endpoints for user operations
"""
from fastapi import HTTPException, status, Depends
from schema import user
from services.userServices import UserService
from config import get_user_service


class UserController:
    """User controller handling user-related API endpoints"""
    
    def __init__(self, app):
        """
        Initialize controller with FastAPI app instance
        
        Args:
            app: FastAPI application instance
        """
        self.app = app
        self._register_routes()
    
    def _register_routes(self):
        """Register all user-related routes"""
        self.app.post("/register")(self.register)
        self.app.post("/login")(self.login)
        self.app.get("/list-of-user")(self.get_list_of_users)
    
    async def register(
        self,
        request_body: user.User,
        service: UserService = Depends(get_user_service)
    ):
        """
        Register a new user
        
        Args:
            request_body: User registration data
            service: UserService dependency
        
        Returns:
            dict: Registration success response
        
        Raises:
            HTTPException: If registration fails
        """
        try:
            response = await service.register_user(request_body)
            return response
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error: {str(e)}"
            )
    
    async def login(
        self,
        request_body: user.LoginUser,
        service: UserService = Depends(get_user_service)
    ):
        """
        Authenticate user login
        
        Args:
            request_body: User login credentials
            service: UserService dependency
        
        Returns:
            dict: Login success response with user info
        
        Raises:
            HTTPException: If authentication fails
        """
        try:
            response = await service.login_user(request_body)
            return response
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=str(e)
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Login error: {str(e)}"
            )
    
    async def get_list_of_users(
        self,
        service: UserService = Depends(get_user_service)
    ):
        """
        Get list of all users
        
        Args:
            service: UserService dependency
        
        Returns:
            dict: List of users with count
        
        Raises:
            HTTPException: If operation fails
        """
        try:
            response = await service.get_all_users()
            return response
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=str(e)
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error: {str(e)}"
            )
