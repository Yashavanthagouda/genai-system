from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.utils.auth import hash_password, verify_password, create_token
from app.schemas.auth import SignupRequest, LoginRequest
from app.models.models import User
 
router = APIRouter(prefix="/auth", tags=["Auth"])
 
 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 
 
# Signup
@router.post("/signup")
def signup(request: SignupRequest, db: Session = Depends(get_db)):
    try:
        password = request.password.encode("utf-8").decode("utf-8").strip()
 
        if len(password.encode("utf-8")) > 72:
            password = password.encode("utf-8")[:72].decode("utf-8", errors="ignore")
 
        hashed_pwd = hash_password(password)
 
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
 
    user = User(
        email=request.email,
        password=hashed_pwd
    )
 
    db.add(user)
    db.commit()
    db.refresh(user)
 
    return {"status": "success", "message": "User created"}
 
 
# Login
@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()
 
    if not user or not verify_password(request.password[:72], user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
 
    token = create_token({"user_id": user.id})
 
    return {"status": "success", "access_token": token}