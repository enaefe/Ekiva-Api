from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class VendorCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    password: str
    store_name: str
    store_description: Optional[str] = None


class VendorLogin(BaseModel):
    email: EmailStr
    password: str


class VendorResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    store_name: str
    store_description: Optional[str]
    is_active: bool
    is_verified: bool
    created_at: datetime

    model_config = {"from_attributes": True}