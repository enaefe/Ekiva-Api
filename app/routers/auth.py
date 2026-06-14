from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.vendor import Vendor
from app.schemas.vendor import VendorCreate, VendorLogin, VendorResponse
from app.config import get_settings
import bcrypt
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter(prefix="/auth", tags=["Authentication"])

settings = get_settings()


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


@router.post("/register", response_model=VendorResponse, status_code=201)
def register(vendor: VendorCreate, db: Session = Depends(get_db)):
    if db.query(Vendor).filter(Vendor.email == vendor.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    if db.query(Vendor).filter(Vendor.phone == vendor.phone).first():
        raise HTTPException(status_code=400, detail="Phone already registered")
    if db.query(Vendor).filter(Vendor.store_name == vendor.store_name).first():
        raise HTTPException(status_code=400, detail="Store name already taken")

    new_vendor = Vendor(
        full_name=vendor.full_name,
        email=vendor.email,
        phone=vendor.phone,
        password=hash_password(vendor.password),
        store_name=vendor.store_name,
        store_description=vendor.store_description
    )
    db.add(new_vendor)
    db.commit()
    db.refresh(new_vendor)
    return new_vendor


@router.post("/login")
def login(credentials: VendorLogin, db: Session = Depends(get_db)):
    vendor = db.query(Vendor).filter(Vendor.email == credentials.email).first()
    if not vendor or not verify_password(credentials.password, vendor.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token({"sub": str(vendor.id), "email": vendor.email})
    return {"access_token": token, "token_type": "bearer"}