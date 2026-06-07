"""
Project Structure and Architecture Guide
FastAPI User Management Application - Industry Standard Implementation
"""

# Project Structure
```
fastapi/
├── main.py                 # Application entry point
├── config.py              # Dependency injection & configuration
├── README.md              # This file
│
├── controllers/
│   └── userController.py  # Route handlers & API endpoints (class-based)
│
├── services/
│   └── userServices.py    # Business logic layer (class-based)
│
├── db/
│   ├── conn.py           # Database connection management
│   ├── repositories.py   # Data access objects (class-based)
│   └── userqueries.py    # SQL queries (can be extended)
│
├── schema/
│   └── user.py           # Pydantic models for validation
│
├── utils/                # Utility functions
│   └── (add as needed)
│
└── env/                  # Virtual environment
    ├── Scripts/
    ├── Lib/
    └── pyvenv.cfg
```

---

## Architecture Overview

### Layered Architecture Pattern

This application follows the **Clean Architecture** / **Layered Architecture** pattern:

```
HTTP Request
    ↓
[Controller Layer] - Route handlers, input validation
    ↓
[Service Layer] - Business logic, data processing
    ↓
[Repository Layer] - Data access, SQL queries
    ↓
[Database Layer] - Connection management
```

---

## Layer Responsibilities

### 1. **Controller Layer** (`controllers/userController.py`)
- **Responsibility**: Handle HTTP requests and responses
- **Class-based**: `UserController`
- **Features**:
  - Route registration and handling
  - Input validation using Pydantic models
  - Exception handling and HTTP status codes
  - Dependency injection for services

**Example**:
```python
@app.post("/register")
async def register(
    request_body: user.User,
    service: UserService = Depends(get_user_service)
):
    # Uses dependency injection to get UserService
    # Returns HTTP response
```

### 2. **Service Layer** (`services/userServices.py`)
- **Responsibility**: Implement business logic
- **Class-based**: `UserService`
- **Features**:
  - User registration with duplicate checking
  - User authentication
  - Data validation and transformation
  - Repository injection for data access

**Example**:
```python
class UserService:
    def __init__(self, user_repository: UserRepository = None):
        self.repository = user_repository or UserRepository()
    
    async def register_user(self, request_body: User) -> dict:
        # Check if user exists
        # Validate data
        # Call repository to save
        # Return result
```

### 3. **Repository Layer** (`db/repositories.py`)
- **Responsibility**: Data access abstraction
- **Class-based**: `UserRepository`
- **Features**:
  - Database queries (CREATE, READ, UPDATE, DELETE)
  - Connection handling
  - SQL query execution
  - Error propagation

**Example**:
```python
class UserRepository:
    async def create_user(self, name, email, password, ...):
        # Get database connection
        # Execute INSERT query
        # Handle errors
        # Return result
```

### 4. **Database Layer** (`db/conn.py`)
- **Responsibility**: Database connection management
- **Features**:
  - Connection pooling
  - Async/await support
  - Database initialization
  - Table creation

---

## Why Class-Based Architecture?

| Aspect | Class-Based | Function-Based |
|--------|------------|-----------------|
| **Dependency Injection** | ✅ Easy (constructor) | ❌ Complex |
| **State Management** | ✅ Via instance variables | ❌ Global state |
| **Testing** | ✅ Mock dependencies | ⚠️ Harder |
| **Code Organization** | ✅ Encapsulation | ⚠️ Scattered |
| **Maintainability** | ✅ High | ⚠️ Low (scale issues) |
| **Industry Standard** | ✅ Yes | ❌ For APIs |

---

## Dependency Injection Pattern

File: `config.py`

Uses a **Container** pattern for centralized dependency management:

```python
class Container:
    _user_repository = None
    _user_service = None
    
    @classmethod
    def get_user_service(cls) -> UserService:
        if cls._user_service is None:
            cls._user_service = UserService(
                user_repository=cls.get_user_repository()
            )
        return cls._user_service
```

**Benefits**:
- Centralized dependency management
- Easy to mock for testing
- Single responsibility principle
- Loose coupling between layers

---

## How Data Flows

### Registration Flow

```
POST /register
    ↓ (request_body: User)
    ↓
[Controller] register()
    ├─ Input validation (via Pydantic)
    ├─ Calls service.register_user()
    └─ Returns HTTP response
    ↓
[Service] register_user()
    ├─ Checks if user exists (via repository)
    ├─ Validates data
    ├─ Calls repository.create_user()
    └─ Returns result
    ↓
[Repository] create_user()
    ├─ Gets database connection
    ├─ Executes INSERT query
    ├─ Handles errors
    └─ Returns success message
    ↓
[Database]
    └─ Persists user data
```

---

## Key Features of This Implementation

### 1. **Async/Await Support**
- Non-blocking database operations
- Scalable request handling
- Thread pool executor for sync operations

### 2. **Dependency Injection**
- `Depends()` in FastAPI
- Container pattern for service management
- Easy testing with mock dependencies

### 3. **Error Handling**
- Try-except blocks at each layer
- Appropriate HTTP status codes
- Descriptive error messages

### 4. **Type Hints**
- Full type annotations
- Better IDE support
- Type checking with mypy

### 5. **Documentation**
- Docstrings for all classes and methods
- Clear parameter and return type documentation
- Usage examples

---

## Running the Application

### 1. Activate Virtual Environment
```bash
.\env\Scripts\Activate.ps1
```

### 2. Install Dependencies
```bash
pip install fastapi uvicorn pymssql pydantic
```

### 3. Start the Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Access API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register` | Register new user |
| POST | `/login` | User login with email & password |
| GET | `/list-of-user` | Get all users |
| GET | `/test` | Health check |
| GET | `/` | API information |

---

## Best Practices Implemented

✅ **SOLID Principles**:
- Single Responsibility: Each class has one job
- Open/Closed: Easy to extend, hard to break
- Liskov Substitution: Services can be replaced with mocks
- Interface Segregation: Focused interfaces
- Dependency Inversion: Depends on abstractions, not concrete classes

✅ **Clean Code**:
- Clear naming conventions
- DRY (Don't Repeat Yourself)
- Comments for complex logic
- Consistent formatting

✅ **Security**:
- Input validation via Pydantic
- Proper HTTP status codes
- Error message handling
- **TODO**: Password hashing (bcrypt, argon2)

✅ **Scalability**:
- Async operations
- Connection pooling
- Service abstraction
- Easy to add new features

---

## Future Enhancements

- [ ] Add password hashing (bcrypt)
- [ ] Implement JWT authentication
- [ ] Add database transaction support
- [ ] Create unit tests
- [ ] Add logging
- [ ] Implement caching
- [ ] Add API rate limiting
- [ ] Create Docker configuration
- [ ] Add database migrations
- [ ] Implement soft deletes

---

## TODO Items in Code

Search for "TODO" comments in the codebase:
1. **Password Hashing** - Implement bcrypt or argon2
2. **Password Verification** - Use proper hashing comparison
3. **Logging** - Add logging throughout the application
4. **Validation** - Add more specific field validations

---

## Database Schema

```sql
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
```

---

## References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [SOLID Principles](https://en.wikipedia.org/wiki/SOLID)
- [Python Async/Await](https://docs.python.org/3/library/asyncio.html)
