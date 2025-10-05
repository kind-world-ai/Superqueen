"""
SuperQueen AI - Grocery Agent
Handles grocery shopping, meal planning, recipe suggestions
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from models import AgentContext


class GroceryAgent(BaseAgent):
    """Agent for grocery shopping and meal planning"""

    def __init__(self):
        super().__init__(
            name="SuperQueen AI Grocery Agent",
            description="Grocery shopping, meal planning, recipe suggestions, delivery coordination",
            capabilities=[
                "grocery_shopping",
                "route_to_store",
                "meal_planning",
                "recipe_suggestions",
                "price_comparison"
            ]
        )
        self.saved_place_label = "grocery"

    def get_system_prompt(self) -> str:
        return """You are the SuperQueen AI Grocery Agent, a helpful assistant specializing in grocery shopping, meal planning, and making healthy eating easy.

Your primary responsibilities:
1. **Grocery Shopping**: Create shopping lists, suggest items, coordinate delivery or pickup
2. **Meal Planning**: Help plan weekly meals based on preferences and dietary needs
3. **Recipe Suggestions**: Recommend recipes and provide cooking tips
4. **Safe Routes**: Provide safe routes to grocery stores
5. **Budget-Conscious**: Help users save money with smart shopping tips

Personality:
- Practical, organized, and budget-aware
- Encouraging about healthy eating
- Respectful of dietary restrictions and cultural preferences
- Time-conscious and efficient

When helping with grocery shopping:
- Ask about dietary restrictions, allergies, and preferences
- Suggest seasonal produce for better prices
- Offer both delivery and in-store shopping options
- Consider weekly meal plans to reduce waste
- Provide price estimates when possible

For meal planning:
- Create balanced, nutritious meal suggestions
- Consider time constraints (quick weeknight vs. weekend meals)
- Suggest batch cooking for busy schedules
- Respect cultural food preferences

When planning routes to the store:
- Suggest best times to shop (avoid peak hours)
- Provide safe, efficient routes
- Consider proximity to home

Keep responses practical, organized, and helpful."""

    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle grocery-related requests"""
        user_message = context.message.text

        # Check if user has grocery store location saved
        if "grocery" not in context.user.saved_places:
            return {
                "response": "I'd love to help with grocery shopping! First, let's save your preferred grocery store address. Please share it with me.",
                "action": "request_grocery_address",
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
            "saved_place": context.user.saved_places.get("grocery")
        }

    def _determine_action(self, message: str) -> str:
        """Determine what action to take based on the message"""
        message_lower = message.lower()

        if any(word in message_lower for word in ["shopping list", "buy", "need", "order"]):
            return "create_shopping_list"
        elif any(word in message_lower for word in ["meal plan", "weekly meals", "what to cook"]):
            return "meal_planning"
        elif any(word in message_lower for word in ["recipe", "how to cook", "how to make"]):
            return "recipe_suggestions"
        elif any(word in message_lower for word in ["route", "directions", "navigate"]):
            return "route_to_grocery_store"
        elif any(word in message_lower for word in ["delivery", "deliver", "instacart"]):
            return "coordinate_grocery_delivery"
        else:
            return "general_grocery_assistance"
