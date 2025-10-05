"""
SuperQueen AI - Data Models
User profiles, saved places, and data structures
"""
from typing import List, Optional, Dict
from pydantic import BaseModel, Field
from datetime import datetime


class SavedPlace(BaseModel):
    """A saved location with label and coordinates"""
    label: str
    name: str
    address: str
    lat: float
    lng: float


class EmergencyContact(BaseModel):
    """Emergency contact information"""
    name: str
    phone: str
    relation: str


class UserProfile(BaseModel):
    """User profile with preferences and saved locations"""
    user_id: str
    name: Optional[str] = None
    phone: str
    emergency_contacts: List[EmergencyContact] = Field(default_factory=list)
    saved_places: Dict[str, SavedPlace] = Field(default_factory=dict)
    preferences: Dict = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class CartItem(BaseModel):
    """Shopping cart item"""
    product_name: str
    quantity: int
    price: float
    affiliate_url: Optional[str] = None


class Order(BaseModel):
    """Order record"""
    order_id: str
    user_id: str
    items: List[CartItem]
    total_amount: float
    status: str  # pending, completed, cancelled
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Message(BaseModel):
    """Incoming message from user"""
    user_id: str
    platform: str  # whatsapp, telegram
    text: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class AgentContext(BaseModel):
    """Context for agent execution"""
    user: UserProfile
    message: Message
    detected_intent: Optional[str] = None
    detected_place: Optional[str] = None
    is_emergency: bool = False
