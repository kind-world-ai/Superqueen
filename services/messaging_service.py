"""
SuperQueen AI - Messaging Service
Handles WhatsApp and Telegram message sending/receiving
"""
from typing import Dict, Any, Optional
from twilio.rest import Client as TwilioClient
from telegram import Bot
from telegram.error import TelegramError
from config import Config


class MessagingService:
    """Handle messaging across WhatsApp and Telegram"""

    def __init__(self):
        # Twilio for WhatsApp
        self.twilio_client = TwilioClient(
            Config.TWILIO_ACCOUNT_SID,
            Config.TWILIO_AUTH_TOKEN
        )
        self.whatsapp_number = Config.TWILIO_PHONE_NUMBER

        # Telegram Bot
        if Config.TELEGRAM_BOT_TOKEN:
            self.telegram_bot = Bot(token=Config.TELEGRAM_BOT_TOKEN)
        else:
            self.telegram_bot = None

    async def send_message(
        self,
        platform: str,
        recipient: str,
        message: str,
        image_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send a message via WhatsApp or Telegram

        Args:
            platform: "whatsapp" or "telegram"
            recipient: Phone number (WhatsApp) or chat_id (Telegram)
            message: Message text to send
            image_url: Optional image URL to send with message

        Returns:
            Dict with success status and message ID
        """
        if platform == "whatsapp":
            return await self._send_whatsapp(recipient, message, image_url)
        elif platform == "telegram":
            return await self._send_telegram(recipient, message, image_url)
        else:
            return {
                "success": False,
                "error": f"Unsupported platform: {platform}"
            }

    async def _send_whatsapp(
        self,
        phone: str,
        message: str,
        image_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """Send message via WhatsApp using Twilio"""
        try:
            # Format phone number for WhatsApp
            if not phone.startswith("whatsapp:"):
                phone = f"whatsapp:{phone}"

            if not self.whatsapp_number.startswith("whatsapp:"):
                from_number = f"whatsapp:{self.whatsapp_number}"
            else:
                from_number = self.whatsapp_number

            # Send message
            if image_url:
                # Send message with media
                result = self.twilio_client.messages.create(
                    body=message,
                    from_=from_number,
                    to=phone,
                    media_url=[image_url]
                )
            else:
                # Text only
                result = self.twilio_client.messages.create(
                    body=message,
                    from_=from_number,
                    to=phone
                )

            return {
                "success": True,
                "platform": "whatsapp",
                "message_id": result.sid,
                "status": result.status
            }

        except Exception as e:
            return {
                "success": False,
                "platform": "whatsapp",
                "error": str(e)
            }

    async def _send_telegram(
        self,
        chat_id: str,
        message: str,
        image_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """Send message via Telegram"""
        if not self.telegram_bot:
            return {
                "success": False,
                "platform": "telegram",
                "error": "Telegram bot not configured"
            }

        try:
            if image_url:
                # Send photo with caption
                result = await self.telegram_bot.send_photo(
                    chat_id=chat_id,
                    photo=image_url,
                    caption=message,
                    parse_mode="Markdown"
                )
            else:
                # Text only
                result = await self.telegram_bot.send_message(
                    chat_id=chat_id,
                    text=message,
                    parse_mode="Markdown"
                )

            return {
                "success": True,
                "platform": "telegram",
                "message_id": result.message_id
            }

        except TelegramError as e:
            return {
                "success": False,
                "platform": "telegram",
                "error": str(e)
            }

    def parse_incoming_whatsapp(self, request_data: Dict) -> Dict[str, Any]:
        """
        Parse incoming WhatsApp webhook from Twilio

        Args:
            request_data: Raw webhook data from Twilio

        Returns:
            Parsed message data
        """
        return {
            "platform": "whatsapp",
            "user_id": request_data.get("From", "").replace("whatsapp:", ""),
            "message": request_data.get("Body", ""),
            "media_url": request_data.get("MediaUrl0"),
            "profile_name": request_data.get("ProfileName"),
            "timestamp": request_data.get("Timestamp")
        }

    def parse_incoming_telegram(self, update_data: Dict) -> Dict[str, Any]:
        """
        Parse incoming Telegram webhook

        Args:
            update_data: Raw webhook data from Telegram

        Returns:
            Parsed message data
        """
        message = update_data.get("message", {})

        return {
            "platform": "telegram",
            "user_id": str(message.get("from", {}).get("id")),
            "chat_id": str(message.get("chat", {}).get("id")),
            "message": message.get("text", ""),
            "first_name": message.get("from", {}).get("first_name"),
            "username": message.get("from", {}).get("username"),
            "timestamp": message.get("date")
        }

    async def send_typing_indicator(self, platform: str, recipient: str):
        """Send typing indicator to show agent is thinking"""
        if platform == "telegram" and self.telegram_bot:
            try:
                await self.telegram_bot.send_chat_action(
                    chat_id=recipient,
                    action="typing"
                )
            except Exception:
                pass  # Ignore errors for typing indicator
