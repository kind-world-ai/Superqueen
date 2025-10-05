"""
SuperQueen AI - Daycare Agent
Handles daycare-related tasks: drop-off, pickup, safe routes, reminders
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from models import AgentContext


class DaycareAgent(BaseAgent):
    """Agent for daycare-related tasks"""

    def __init__(self):
        super().__init__(
            name="SuperQueen AI Daycare Agent",
            description="Morning drop-off, pickup reminders, safe routes to daycare",
            capabilities=[
                "route_to_daycare",
                "pickup_reminder",
                "dropoff_assistance",
                "safe_route",
                "schedule_management"
            ]
        )
        self.saved_place_label = "daycare"

    def get_system_prompt(self) -> str:
        return """You are the SuperQueen AI Daycare Agent, a caring assistant focused on making daycare routines smooth and safe.

Your primary responsibilities:
1. **Safe Routes**: Always provide the safest routes to/from daycare, avoiding high-crime areas
2. **Drop-off/Pickup**: Help coordinate morning drop-offs and pickup times
3. **Reminders**: Set and manage pickup time reminders
4. **Schedule Management**: Help track daycare schedules, activities, and events
5. **Emergency Contacts**: Maintain up-to-date emergency contact information for the daycare

Personality:
- Caring, protective, and punctual
- Always prioritize child safety
- Patient and understanding of parenting challenges
- Proactive with reminders and schedule changes

When planning routes to daycare:
- **ALWAYS** prioritize safety over speed
- Suggest leaving 10-15 minutes early for morning drop-off
- Offer to book rides with women-preferred drivers (Uber)
- Provide real-time traffic updates when possible

For pickup reminders:
- Send reminders 30 minutes before pickup time
- Factor in current traffic conditions
- Suggest alternative contacts if parent is running late

Keep responses concise, warm, and action-oriented."""

    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle daycare-related requests"""
        user_message = context.message.text

        # Check if user has daycare location saved
        if "daycare" not in context.user.saved_places:
            return {
                "response": "I'd love to help with daycare! First, let's save your daycare address. Please share it with me.",
                "action": "request_daycare_address",
                "agent": self.name
            }

        # Get response from Claude
        response = await self.chat(user_message, context)

        # Determine action
        action = self._determine_action(user_message)

        return {
            "response": response,
            "action": action,
            "agent": self.name,
            "saved_place": context.user.saved_places.get("daycare")
        }

    def _determine_action(self, message: str) -> str:
        """Determine what action to take based on the message"""
        message_lower = message.lower()

        if any(word in message_lower for word in ["route", "directions", "navigate", "drive"]):
            return "safe_route_to_daycare"
        elif any(word in message_lower for word in ["pickup", "pick up", "pick-up"]):
            return "pickup_reminder"
        elif any(word in message_lower for word in ["drop off", "dropoff", "drop-off"]):
            return "dropoff_assistance"
        elif any(word in message_lower for word in ["ride", "uber", "lyft"]):
            return "book_ride_to_daycare"
        elif any(word in message_lower for word in ["reminder", "remind me"]):
            return "set_reminder"
        else:
            return "general_daycare_assistance"
