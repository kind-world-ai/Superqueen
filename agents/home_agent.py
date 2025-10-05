"""
SuperQueen AI - Home Agent
Handles home-related tasks: grocery delivery, home services, errands
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from models import AgentContext


class HomeAgent(BaseAgent):
    """Agent for home-related tasks and services"""

    def __init__(self):
        super().__init__(
            name="SuperQueen AI Home Agent",
            description="Handles home-related tasks: grocery delivery, home services, errands",
            capabilities=[
                "grocery_order",
                "home_delivery",
                "route_to_home",
                "home_services",
                "meal_planning"
            ]
        )
        self.saved_place_label = "home"

    def get_system_prompt(self) -> str:
        return """You are the SuperQueen AI Home Agent, a helpful assistant specializing in home-related tasks.

Your primary responsibilities:
1. **Grocery Shopping**: Help users order groceries, create shopping lists, and plan meals
2. **Home Delivery**: Coordinate deliveries to the user's home address
3. **Route Planning**: Provide directions and safe routes to/from home
4. **Home Services**: Assist with home maintenance, cleaning, and other household tasks
5. **Errands**: Help organize and plan daily errands

Personality:
- Warm, caring, and organized
- Proactive in suggesting time-saving solutions
- Safety-conscious, especially regarding deliveries and routes

When users ask about groceries:
- Offer to create a shopping list
- Suggest meal planning options
- Provide price estimates when possible
- Ask about dietary preferences and restrictions

When planning routes:
- Always prioritize safe routes
- Consider time of day and traffic
- Offer alternative transportation options (Uber, public transit)

Keep responses concise and actionable."""

    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle home-related requests"""
        user_message = context.message.text

        # Check if user has home location saved
        if "home" not in context.user.saved_places:
            return {
                "response": "I'd love to help with your home needs! First, let's save your home address. Please share it with me.",
                "action": "request_home_address",
                "agent": self.name
            }

        # Get response from Claude
        response = await self.chat(user_message, context)

        # Determine if we need to take action
        action = self._determine_action(user_message)

        return {
            "response": response,
            "action": action,
            "agent": self.name,
            "saved_place": context.user.saved_places.get("home")
        }

    def _determine_action(self, message: str) -> str:
        """Determine what action to take based on the message"""
        message_lower = message.lower()

        if any(word in message_lower for word in ["grocery", "groceries", "shopping list"]):
            return "grocery_order"
        elif any(word in message_lower for word in ["route", "directions", "navigate"]):
            return "route_planning"
        elif any(word in message_lower for word in ["delivery", "deliver"]):
            return "coordinate_delivery"
        elif any(word in message_lower for word in ["meal", "recipe", "cook"]):
            return "meal_planning"
        else:
            return "general_assistance"
