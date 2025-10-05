"""
SuperQueen AI - User Service
Handles user profile management and storage (Redis)
"""
import json
import redis
from typing import Optional, Dict, Any
from datetime import datetime
from config import Config
from models import UserProfile, SavedPlace, EmergencyContact


class UserService:
    """Manage user profiles and data storage"""

    def __init__(self):
        self.memory_storage = {}
        self.use_redis = False
        self.prefix = "superqueen:user:"

        try:
            self.redis_client = redis.from_url(Config.REDIS_URL, decode_responses=True, socket_connect_timeout=1)
            # Test the connection
            self.redis_client.ping()
            self.use_redis = True
            print("✅ Connected to Redis")
        except Exception as e:
            # Fallback to in-memory storage if Redis is not available
            self.use_redis = False
            print(f"⚠️  Redis not available - using in-memory storage (data will not persist)")

    def get_user(self, user_id: str) -> Optional[UserProfile]:
        """
        Get user profile from Redis or memory

        Args:
            user_id: User identifier (phone number or chat_id)

        Returns:
            UserProfile or None if not found
        """
        if self.use_redis:
            key = f"{self.prefix}{user_id}"
            data = self.redis_client.get(key)
            if data:
                user_dict = json.loads(data)
                return UserProfile(**user_dict)
        else:
            # Use in-memory storage
            if user_id in self.memory_storage:
                return self.memory_storage[user_id]

        return None

    def create_user(
        self,
        user_id: str,
        phone: str,
        name: Optional[str] = None
    ) -> UserProfile:
        """
        Create a new user profile

        Args:
            user_id: User identifier
            phone: User's phone number
            name: User's name (optional)

        Returns:
            Newly created UserProfile
        """
        user = UserProfile(
            user_id=user_id,
            phone=phone,
            name=name
        )

        self.save_user(user)
        return user

    def save_user(self, user: UserProfile) -> bool:
        """
        Save user profile to Redis or memory

        Args:
            user: UserProfile to save

        Returns:
            True if successful
        """
        user.updated_at = datetime.utcnow()

        if self.use_redis:
            key = f"{self.prefix}{user.user_id}"
            # Convert Pydantic model to dict
            user_dict = user.model_dump(mode='json')
            # Store in Redis
            self.redis_client.set(key, json.dumps(user_dict))
        else:
            # Store in memory
            self.memory_storage[user.user_id] = user

        return True

    def get_or_create_user(
        self,
        user_id: str,
        phone: str,
        name: Optional[str] = None
    ) -> UserProfile:
        """
        Get existing user or create new one

        Args:
            user_id: User identifier
            phone: User's phone number
            name: User's name (optional)

        Returns:
            UserProfile
        """
        user = self.get_user(user_id)

        if not user:
            user = self.create_user(user_id, phone, name)

        return user

    def add_saved_place(
        self,
        user_id: str,
        label: str,
        name: str,
        address: str,
        lat: float,
        lng: float
    ) -> bool:
        """
        Add or update a saved place for a user

        Args:
            user_id: User identifier
            label: Place label (home, work, daycare, gym, grocery)
            name: Place name
            address: Full address
            lat: Latitude
            lng: Longitude

        Returns:
            True if successful
        """
        user = self.get_user(user_id)
        if not user:
            return False

        saved_place = SavedPlace(
            label=label,
            name=name,
            address=address,
            lat=lat,
            lng=lng
        )

        user.saved_places[label] = saved_place
        self.save_user(user)
        return True

    def add_emergency_contact(
        self,
        user_id: str,
        name: str,
        phone: str,
        relation: str
    ) -> bool:
        """
        Add an emergency contact for a user

        Args:
            user_id: User identifier
            name: Contact name
            phone: Contact phone number
            relation: Relationship (e.g., "spouse", "parent", "friend")

        Returns:
            True if successful
        """
        user = self.get_user(user_id)
        if not user:
            return False

        contact = EmergencyContact(
            name=name,
            phone=phone,
            relation=relation
        )

        user.emergency_contacts.append(contact)
        self.save_user(user)
        return True

    def remove_emergency_contact(
        self,
        user_id: str,
        contact_phone: str
    ) -> bool:
        """Remove an emergency contact"""
        user = self.get_user(user_id)
        if not user:
            return False

        user.emergency_contacts = [
            c for c in user.emergency_contacts
            if c.phone != contact_phone
        ]

        self.save_user(user)
        return True

    def update_preferences(
        self,
        user_id: str,
        preferences: Dict[str, Any]
    ) -> bool:
        """Update user preferences"""
        user = self.get_user(user_id)
        if not user:
            return False

        user.preferences.update(preferences)
        self.save_user(user)
        return True

    def delete_user(self, user_id: str) -> bool:
        """Delete a user profile"""
        key = f"{self.prefix}{user_id}"
        return bool(self.redis_client.delete(key))
