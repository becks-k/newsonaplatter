from pydantic import BaseModel, Field
from enum import Enum

class UserProfile(BaseModel):
    id: str
    name: str
    location: str
    profession: str
    industry: list[str]
    interests: list[str]
    goals: list[str]

class UserProfiles(BaseModel):
    profiles: list[UserProfile]
    
class UserNewsPreference:
    news_preference: dict[str, list[str]]
    
class UserLogin(BaseModel):
    id: str
    username: str
    password: str   