from repositories.user_repository import UserRepository
from models.user_model import UserProfile, UserLogin, UserNewsPreference
from fastapi import HTTPException

class UserService:
    
    def __init__(self):
            self.repository = UserRepository()
    
    def get_user_profile(self, id:str):
        print("Getting user profile service....")
        profile = self.repository.get_user_profile(id)
        if profile is None:
            raise HTTPException(status_code=404, detail=f"User profile id:{id} not found")
        return UserProfile.model_validate(profile)
    
    def create_user_profile(self, profile):
        self.repository.create_user_profile(profile)
    
    def update_user_profile(self, id, updated_profile):
        self.repository.update_user_profile(id, updated_profile)
    
    