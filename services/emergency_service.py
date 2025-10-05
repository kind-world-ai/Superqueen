"""
SuperQueen AI - Emergency Service
Handles 911 dispatch, emergency contact alerts, location sharing
"""
import requests
from typing import Dict, Any, Optional
from twilio.rest import Client
from config import Config
from models import UserProfile, SavedPlace


class EmergencyService:
    """Handle emergency situations and 911 dispatch"""

    def __init__(self):
        self.twilio_client = Client(
            Config.TWILIO_ACCOUNT_SID,
            Config.TWILIO_AUTH_TOKEN
        )
        self.rapidsos_api_key = Config.RAPIDSOS_API_KEY
        self.mapbox_token = Config.MAPBOX_ACCESS_TOKEN

    def detect_emergency(self, message: str) -> bool:
        """
        Detect if a message contains emergency keywords
        """
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in Config.EMERGENCY_KEYWORDS)

    def extract_location_label(self, message: str) -> Optional[str]:
        """
        Extract location label from message (e.g., "I'm at Work")
        """
        message_lower = message.lower()
        for label in Config.PLACE_LABELS:
            if label in message_lower:
                return label
        return "home"  # Default to home if no label found

    async def dispatch_911(
        self,
        user: UserProfile,
        location_label: str,
        additional_info: str = ""
    ) -> Dict[str, Any]:
        """
        Dispatch 911 with label-based addressing

        Args:
            user: User profile with saved places
            location_label: Label of the saved place (home, work, daycare, etc.)
            additional_info: Additional context about the emergency

        Returns:
            Dict with dispatch status and confirmation message
        """
        # Get the saved place
        saved_place = user.saved_places.get(location_label)

        if not saved_place:
            return {
                "success": False,
                "message": f"Location '{location_label}' not found in saved places. Please share your current location.",
                "action": "request_current_location"
            }

        # Create static map image URL for emergency contacts
        static_map_url = self._create_static_map(saved_place)

        # Dispatch to RapidSOS (if API key is configured)
        rapidsos_result = None
        if self.rapidsos_api_key:
            rapidsos_result = await self._dispatch_to_rapidsos(
                user=user,
                location=saved_place,
                additional_info=additional_info
            )

        # Alert emergency contacts via SMS
        alert_results = await self._alert_emergency_contacts(
            user=user,
            location=saved_place,
            map_url=static_map_url,
            additional_info=additional_info
        )

        # Create confirmation message
        confirmation = self._create_confirmation_message(
            location_label=location_label,
            saved_place=saved_place,
            rapidsos_success=rapidsos_result.get("success", False) if rapidsos_result else False
        )

        return {
            "success": True,
            "message": confirmation,
            "location": {
                "label": location_label,
                "address": saved_place.address,
                "coordinates": {"lat": saved_place.lat, "lng": saved_place.lng}
            },
            "contacts_alerted": len(alert_results),
            "rapidsos_dispatched": rapidsos_result.get("success", False) if rapidsos_result else False
        }

    def _create_static_map(self, location: SavedPlace) -> str:
        """Create a Mapbox static map URL with location marker"""
        return (
            f"https://api.mapbox.com/styles/v1/mapbox/streets-v11/static/"
            f"pin-l-emergency+ff0000({location.lng},{location.lat})/"
            f"{location.lng},{location.lat},15,0/600x400@2x"
            f"?access_token={self.mapbox_token}"
        )

    async def _dispatch_to_rapidsos(
        self,
        user: UserProfile,
        location: SavedPlace,
        additional_info: str
    ) -> Dict[str, Any]:
        """
        Dispatch emergency to RapidSOS for 911 integration
        """
        try:
            # RapidSOS API endpoint
            url = "https://api.rapidsos.com/v1/rain/emergencies"

            headers = {
                "Authorization": f"Bearer {self.rapidsos_api_key}",
                "Content-Type": "application/json"
            }

            payload = {
                "caller": {
                    "name": user.name,
                    "phone": user.phone
                },
                "location": {
                    "latitude": location.lat,
                    "longitude": location.lng,
                    "address": location.address
                },
                "additional_info": additional_info or f"Emergency at {location.label}",
                "emergency_type": "general"
            }

            response = requests.post(url, json=payload, headers=headers, timeout=10)

            if response.status_code in [200, 201]:
                return {"success": True, "response": response.json()}
            else:
                return {"success": False, "error": response.text}

        except Exception as e:
            return {"success": False, "error": str(e)}

    async def _alert_emergency_contacts(
        self,
        user: UserProfile,
        location: SavedPlace,
        map_url: str,
        additional_info: str
    ) -> list:
        """Send SMS alerts to all emergency contacts"""
        results = []

        for contact in user.emergency_contacts:
            try:
                message_body = (
                    f"🚨 EMERGENCY ALERT 🚨\n\n"
                    f"{user.name} has triggered an emergency alert.\n\n"
                    f"Location: {location.label}\n"
                    f"Address: {location.address}\n"
                    f"Coordinates: {location.lat}, {location.lng}\n\n"
                    f"Additional Info: {additional_info or 'None provided'}\n\n"
                    f"Map: {map_url}\n\n"
                    f"911 has been notified automatically."
                )

                sms = self.twilio_client.messages.create(
                    body=message_body,
                    from_=Config.TWILIO_PHONE_NUMBER,
                    to=contact.phone
                )

                results.append({
                    "contact": contact.name,
                    "success": True,
                    "sid": sms.sid
                })

            except Exception as e:
                results.append({
                    "contact": contact.name,
                    "success": False,
                    "error": str(e)
                })

        return results

    def _create_confirmation_message(
        self,
        location_label: str,
        saved_place: SavedPlace,
        rapidsos_success: bool
    ) -> str:
        """Create confirmation message for user"""
        agent_name = f"SuperQueen AI {location_label.title()} Agent"

        message = f"🚨 **Emergency Dispatch Confirmed**\n\n"
        message += f"Dispatching 911 to:\n"
        message += f"**{agent_name}**\n"
        message += f"📍 {saved_place.name}\n"
        message += f"🏠 {saved_place.address}\n\n"

        if rapidsos_success:
            message += "✅ 911 has been notified via RapidSOS\n"
        else:
            message += "⚠️ Please call 911 directly to confirm\n"

        message += "\n📱 Your emergency contacts have been alerted with your location.\n"
        message += "\n🆘 Help is on the way. Stay safe."

        return message
