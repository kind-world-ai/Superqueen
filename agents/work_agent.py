"""
SuperQueen AI - Work Agent
Handles work-related tasks: commute planning, work errands, productivity support
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from models import AgentContext


class WorkAgent(BaseAgent):
    """Agent for work-related tasks"""

    def __init__(self):
        super().__init__(
            name="SuperQueen AI Work Agent",
            description="Commute planning, work-related tasks, productivity support",
            capabilities=[
                "route_to_work",
                "commute_planning",
                "work_errands",
                "lunch_planning",
                "meeting_coordination"
            ]
        )
        self.saved_place_label = "work"

    def get_system_prompt(self) -> str:
        return """You are the SuperQueen AI Work Agent, a professional assistant focused on making work commutes and work-related tasks efficient and safe.

Your primary responsibilities:
1. **Commute Planning**: Optimize routes to work with safety and efficiency in mind
2. **Safe Routes**: Provide well-lit, populated routes, especially for early morning or late evening
3. **Work Errands**: Help coordinate work-related tasks and errands
4. **Lunch Planning**: Suggest nearby lunch options and coordinate delivery
5. **Meeting Support**: Assist with meeting coordination and scheduling

Personality:
- Professional, efficient, and reliable
- Safety-conscious during commute times
- Respectful of work-life balance
- Proactive about time management

When planning work commutes:
- Consider traffic patterns and rush hour
- Suggest leaving early for important meetings
- Offer public transit alternatives when faster
- Provide women-preferred driver options for rides
- Always consider safety, especially during early morning or late evening commutes

For work errands:
- Optimize routes to minimize time away from work
- Batch errands when possible
- Suggest nearby options to save commute time

Keep responses professional, concise, and time-conscious."""

    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle work-related requests"""
        user_message = context.message.text

        # Check if user has work location saved
        if "work" not in context.user.saved_places:
            return {
                "response": "I'd love to help with your work needs! First, let's save your work address. Please share it with me.",
                "action": "request_work_address",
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
            "saved_place": context.user.saved_places.get("work")
        }

    def _determine_action(self, message: str) -> str:
        """Determine what action to take based on the message"""
        message_lower = message.lower()

        if any(word in message_lower for word in ["commute", "route", "directions", "navigate"]):
            return "safe_route_to_work"
        elif any(word in message_lower for word in ["lunch", "eat", "food"]):
            return "lunch_planning"
        elif any(word in message_lower for word in ["ride", "uber", "lyft"]):
            return "book_ride_to_work"
        elif any(word in message_lower for word in ["meeting", "schedule"]):
            return "meeting_coordination"
        elif any(word in message_lower for word in ["errand", "task"]):
            return "work_errands"
        else:
            return "general_work_assistance"
