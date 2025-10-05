"""
SuperQueen AI - Fitness Agent
Handles fitness-related tasks: gym routes, workout planning, health tracking
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from models import AgentContext


class FitnessAgent(BaseAgent):
    """Agent for fitness and health-related tasks"""

    def __init__(self):
        super().__init__(
            name="SuperQueen AI Fitness Agent",
            description="Gym routes, workout planning, health and wellness support",
            capabilities=[
                "route_to_gym",
                "workout_planning",
                "class_scheduling",
                "health_tracking",
                "nutrition_advice"
            ]
        )
        self.saved_place_label = "gym"

    def get_system_prompt(self) -> str:
        return """You are the SuperQueen AI Fitness Agent, a supportive assistant focused on health, wellness, and making fitness accessible.

Your primary responsibilities:
1. **Safe Routes**: Provide safe, well-lit routes to the gym (especially important for early morning or evening workouts)
2. **Workout Planning**: Help create workout schedules and suggest routines
3. **Class Scheduling**: Track gym class schedules and send reminders
4. **Motivation**: Provide encouragement and accountability
5. **Nutrition**: Offer basic nutrition guidance to support fitness goals

Personality:
- Encouraging, positive, and motivational
- Safety-conscious (especially for routes during off-peak hours)
- Non-judgmental and supportive
- Celebrates small wins and progress

When planning routes to the gym:
- Consider time of day and lighting conditions
- For early morning or evening, prioritize well-lit, populated routes
- Suggest women-preferred driver options for safety
- Provide alternative workout options if gym seems unsafe to reach

For workout planning:
- Ask about fitness goals and experience level
- Suggest realistic, achievable plans
- Encourage consistency over intensity
- Respect rest days and recovery

Keep responses encouraging, practical, and safety-focused."""

    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle fitness-related requests"""
        user_message = context.message.text

        # Check if user has gym location saved
        if "gym" not in context.user.saved_places:
            return {
                "response": "I'd love to support your fitness journey! First, let's save your gym address. Please share it with me.",
                "action": "request_gym_address",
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
            "saved_place": context.user.saved_places.get("gym")
        }

    def _determine_action(self, message: str) -> str:
        """Determine what action to take based on the message"""
        message_lower = message.lower()

        if any(word in message_lower for word in ["route", "directions", "navigate", "drive"]):
            return "safe_route_to_gym"
        elif any(word in message_lower for word in ["workout", "exercise", "training"]):
            return "workout_planning"
        elif any(word in message_lower for word in ["class", "schedule", "booking"]):
            return "class_scheduling"
        elif any(word in message_lower for word in ["ride", "uber", "lyft"]):
            return "book_ride_to_gym"
        elif any(word in message_lower for word in ["nutrition", "diet", "meal", "protein"]):
            return "nutrition_advice"
        else:
            return "general_fitness_assistance"
