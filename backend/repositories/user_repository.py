import json
import os
from pathlib import Path

class UserRepository:
    
    def __init__(self):
        self.file = Path("data/user_profile.json")
    
    def load_profiles(self):
        if not os.path.exists(self.file):
            return []
        else:
            with open(self.file, "r") as f:
                return json.load(f)
    
    def save_profiles(self, profiles):
        with open(self.file, "w") as f:
            json.dump(profiles, f, indent=4)
        
    def get_user_profile(self, id: str):
        profiles = self.load_profiles()
        for profile in profiles:
            if profile.get("id") == id:
                return profile
        return None
    
    def create_user_profile(self, profile):
        profiles = self.load_profiles()
        # Convert profile pydantic model into a dictionary
        profile_dict = profile.model_dump()
        profiles.append(profile_dict)
        self.save_profiles(profiles)
        print(f"Profile {profile} is created successfully.")
    
    def update_user_profile(self, id: str, updated_profile):
        profiles = self.load_profiles()
        for i, profile in enumerate(profiles):
            if profile.get("id") == id:
                profiles[i].update(updated_profile)
            self.save_profiles(profiles)
            print(f"Profile {profile} is updated successfully.")
            return profiles[i] 
        print(f"Profile {updated_profile} not found.")
        return None