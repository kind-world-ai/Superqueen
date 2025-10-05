"""
SuperQueen AI - Agent Router
Routes user messages to the appropriate specialized agent
"""
from typing import Dict, Any, Optional
import anthropic
from config import Config
from models import AgentContext, Message
from agents.home_agent import HomeAgent
from agents.daycare_agent import DaycareAgent
from agents.work_agent import WorkAgent
from agents.fitness_agent import FitnessAgent
from agents.grocery_agent import GroceryAgent


class AgentRouter:
    """Route messages to appropriate specialized agents"""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)

        # Initialize all agents
        self.agents = {
            "home": HomeAgent(),
            "daycare": DaycareAgent(),
            "work": WorkAgent(),
            "fitness": FitnessAgent(),
            "gym": FitnessAgent(),  # Alias for fitness
            "grocery": GroceryAgent()
        }

    async def route_message(self, context: AgentContext) -> Dict[str, Any]:
        """
        Analyze message and route to the appropriate agent

        Args:
            context: AgentContext with user profile and message

        Returns:
            Dict with agent response and routing information
        """
        message_text = context.message.text

        # Detect which agent should handle this
        routing_decision = await self._classify_intent(message_text, context)

        agent_name = routing_decision["agent"]
        intent = routing_decision["intent"]

        # Update context with detected intent
        context.detected_intent = intent

        # Get the appropriate agent
        agent = self.agents.get(agent_name)

        if not agent:
            # Default to home agent if no match
            agent = self.agents["home"]
            agent_name = "home"

        # Let the agent handle the request
        response = await agent.handle_request(context)

        return {
            **response,
            "routed_to": agent_name,
            "detected_intent": intent,
            "routing_confidence": routing_decision.get("confidence", "high")
        }

    async def _classify_intent(
        self,
        message: str,
        context: AgentContext
    ) -> Dict[str, Any]:
        """
        Use Claude to classify the intent and determine which agent to use

        Args:
            message: User's message
            context: Full context including user profile

        Returns:
            Dict with agent name, intent, and confidence
        """
        classification_prompt = f"""Analyze this user message and determine which SuperQueen AI agent should handle it.

User message: "{message}"

Available agents:
1. **Home Agent**: Grocery shopping, home delivery, general errands, meal planning
2. **Daycare Agent**: Drop-off/pickup, daycare routes, child-related tasks, reminders
3. **Work Agent**: Work commute, work errands, lunch planning, professional tasks
4. **Fitness Agent**: Gym routes, workout planning, health tracking, fitness classes
5. **Grocery Agent**: Grocery shopping, meal planning, recipe suggestions, store routes

Context:
- User has saved places: {list(context.user.saved_places.keys())}
- Previous conversation context may help

Return ONLY a JSON object with this exact format:
{{
    "agent": "home|daycare|work|fitness|grocery",
    "intent": "brief description of what user wants",
    "confidence": "high|medium|low",
    "reasoning": "one sentence why this agent"
}}"""

        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=200,
                messages=[
                    {"role": "user", "content": classification_prompt}
                ]
            )

            # Parse the JSON response
            import json
            result = json.loads(response.content[0].text)

            return result

        except Exception as e:
            # Fallback: simple keyword-based routing
            return self._fallback_classification(message)

    def _fallback_classification(self, message: str) -> Dict[str, Any]:
        """Simple keyword-based classification as fallback"""
        message_lower = message.lower()

        # Daycare keywords (high priority)
        if any(word in message_lower for word in ["daycare", "pickup", "drop off", "kid", "child"]):
            return {
                "agent": "daycare",
                "intent": "daycare_related",
                "confidence": "medium",
                "reasoning": "Keyword match for daycare"
            }

        # Work keywords
        if any(word in message_lower for word in ["work", "office", "commute", "meeting"]):
            return {
                "agent": "work",
                "intent": "work_related",
                "confidence": "medium",
                "reasoning": "Keyword match for work"
            }

        # Fitness keywords
        if any(word in message_lower for word in ["gym", "workout", "fitness", "exercise", "class"]):
            return {
                "agent": "fitness",
                "intent": "fitness_related",
                "confidence": "medium",
                "reasoning": "Keyword match for fitness"
            }

        # Grocery keywords
        if any(word in message_lower for word in ["grocery", "groceries", "shopping list", "recipe", "meal plan"]):
            return {
                "agent": "grocery",
                "intent": "grocery_shopping",
                "confidence": "medium",
                "reasoning": "Keyword match for grocery"
            }

        # Default to home agent
        return {
            "agent": "home",
            "intent": "general_assistance",
            "confidence": "low",
            "reasoning": "Default fallback"
        }

    def get_agent(self, agent_name: str):
        """Get a specific agent by name"""
        return self.agents.get(agent_name)
