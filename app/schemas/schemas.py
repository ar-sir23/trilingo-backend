from pydantic import BaseModel, EmailStr
from typing import Optional, List

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    is_premium: bool
    streak_days: int
    total_words_learned: int
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut

class CategoryOut(BaseModel):
    id: int
    name_en: str
    name_ar: str
    name_bn: str
    icon: Optional[str] = None
    level: int
    word_count: Optional[int] = 0
    class Config:
        from_attributes = True

class WordOut(BaseModel):
    id: int
    category_id: int
    english: str
    arabic: str
    arabic_romanized: Optional[str] = None
    bangla: str
    bangla_romanized: Optional[str] = None
    phonetic_en: Optional[str] = None
    example_en: Optional[str] = None
    example_ar: Optional[str] = None
    example_bn: Optional[str] = None
    level: int
    is_learned: Optional[bool] = False
    class Config:
        from_attributes = True

class ProgressUpdate(BaseModel):
    word_id: int
    is_learned: bool
    correct: bool
