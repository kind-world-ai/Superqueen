"""
SuperQueen AI - Base Agent
Foundation class for all specialized agents
"""
from abc import ABC, abstractmethod
from typing import Dict, Any
import anthropic
from config import Config
from models import AgentContext


class BaseAgent(ABC):
    """Base class for all SuperQueen AI agents"""

    def __init__(self, name: str, description: str, capabilities: list):
        self.name = name
        self.description = description
        self.capabilities = capabilities

        # Only initialize Anthropic if API key is available
        if Config.ANTHROPIC_API_KEY:
            self.client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
            self.use_ai = True
            print(f"✅ {name} agent initialized with Claude AI")
        else:
            self.client = None
            self.use_ai = False
            print(f"⚠️  {name} agent initialized in demo mode (no AI)")

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass

    @abstractmethod
    async def handle_request(self, context: AgentContext) -> Dict[str, Any]:
        """Handle a user request with this agent"""
        pass

    async def chat(self, user_message: str, context: AgentContext) -> str:
        """
        Send a message to Claude AI or use demo mode
        """
        if self.use_ai and self.client:
            # Use real Claude AI
            system_prompt = self.get_system_prompt()

            # Add user context to the prompt
            context_info = f"""
User Profile:
- Name: {context.user.name or 'Not set'}
- Phone: {context.user.phone}

Saved Places:
{self._format_saved_places(context.user.saved_places)}

Emergency Contacts:
{self._format_emergency_contacts(context.user.emergency_contacts)}
"""

            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                system=system_prompt + "\n\n" + context_info,
                messages=[
                    {"role": "user", "content": user_message}
                ]
            )

            return message.content[0].text
        else:
            # Demo mode - return agent-specific smart responses
            return await self._demo_response(user_message, context)

    async def _demo_response(self, user_message: str, context: AgentContext) -> str:
        """
        Generate demo responses without AI (can be overridden by subclasses)
        """
        return f"Hi! I'm your {self.name.title()} Agent. I heard you say: '{user_message}'. To enable full AI capabilities, please add your ANTHROPIC_API_KEY to the .env file."

    def _format_saved_places(self, places: Dict) -> str:
        """Format saved places for display"""
        if not places:
            return "No saved places yet"

        formatted = []
        for label, place in places.items():
            formatted.append(f"- {place.label}: {place.name}, {place.address}")
        return "\n".join(formatted)

    def _format_emergency_contacts(self, contacts: list) -> str:
        """Format emergency contacts for display"""
        if not contacts:
            return "No emergency contacts set"

        formatted = []
        for contact in contacts:
            formatted.append(f"- {contact.name} ({contact.relation}): {contact.phone}")
        return "\n".join(formatted)

    def can_handle(self, intent: str) -> bool:
        """Check if this agent can handle the given intent"""
        return intent in self.capabilities
