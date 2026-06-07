"""
Configuration and Dependency Injection
Centralized management of application dependencies
"""
from db.repositories import UserRepository
from services.userServices import UserService


class Container:
    """Dependency Injection Container"""
    
    _user_repository = None
    _user_service = None
    
    @classmethod
    def get_user_repository(cls) -> UserRepository:
        """Get or create UserRepository singleton"""
        if cls._user_repository is None:
            cls._user_repository = UserRepository()
        return cls._user_repository
    
    @classmethod
    def get_user_service(cls) -> UserService:
        """Get or create UserService singleton with repository dependency"""
        if cls._user_service is None:
            cls._user_service = UserService(
                user_repository=cls.get_user_repository()
            )
        return cls._user_service
    
    @classmethod
    def reset(cls):
        """Reset all singletons (useful for testing)"""
        cls._user_repository = None
        cls._user_service = None


# Convenience functions for dependency injection
def get_user_service() -> UserService:
    """FastAPI dependency for UserService"""
    return Container.get_user_service()


def get_user_repository() -> UserRepository:
    """FastAPI dependency for UserRepository"""
    return Container.get_user_repository()
