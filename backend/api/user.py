from fastapi import APIRouter
from services.user_service import UserService
from models.user_model import UserProfile, UserNewsPreference, UserLogin

router = APIRouter(prefix="/v1", tags=["User"])
service = UserService()

# GET user profile - retrieve
@router.get("/user/{id}")
def get_user_profile(id: str):
    return service.get_user_profile(id)

# POST user profile - new
@router.post("/users")
def create_user_profile(profile: UserProfile):
    service.create_user_profile(profile)

# PUT user profile - update
@router.put("/user/{id}")
def update_user_profile(id: str, profile: UserProfile):
    service.update_user_profile(id, profile)