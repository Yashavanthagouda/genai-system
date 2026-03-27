from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
import re
 
SECRET_KEY = "secret"
ALGORITHM = "HS256"
 
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
 
 
# Strong password validation
def validate_password(password: str):
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
 
    if len(password) > 72:
        raise ValueError("Password too long (max 72 characters)")
 
    if not re.search(r"[A-Z]", password):
        raise ValueError("Must contain at least one uppercase letter")
 
    if not re.search(r"[a-z]", password):
        raise ValueError("Must contain at least one lowercase letter")
 
    if not re.search(r"\d", password):
        raise ValueError("Must contain at least one number")
 
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        raise ValueError("Must contain at least one special character")
 
 
# Hash password
def hash_password(password: str):
    validate_password(password)
    return pwd_context.hash(password)
 
 
# Verify password
def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)
 
 
# JWT token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=2)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
 