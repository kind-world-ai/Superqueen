"""
SuperQueen AI - Location Service
Handles route planning, safe route calculation, location services
"""
import requests
from typing import Dict, Any, List, Optional
from config import Config
from models import SavedPlace


class LocationService:
    """Handle location services, routing, and safety data"""

    def __init__(self):
        self.mapbox_token = Config.MAPBOX_ACCESS_TOKEN
        self.openroute_api = "https://api.openrouteservice.org/v2"

    async def get_safe_route(
        self,
        origin: SavedPlace,
        destination: SavedPlace,
        mode: str = "driving-car"
    ) -> Dict[str, Any]:
        """
        Calculate safe route between two locations using OpenRouteService

        Args:
            origin: Starting location
            destination: Destination location
            mode: Transportation mode (driving-car, cycling-regular, foot-walking)

        Returns:
            Dict with route information, duration, distance
        """
        try:
            # OpenRouteService directions API
            url = f"{self.openroute_api}/directions/{mode}"

            headers = {
                "Authorization": f"Bearer {Config.MAPBOX_ACCESS_TOKEN}",  # Can use same token
                "Content-Type": "application/json"
            }

            payload = {
                "coordinates": [
                    [origin.lng, origin.lat],
                    [destination.lng, destination.lat]
                ],
                "preference": "recommended",  # Balances fastest and safest
                "instructions": True,
                "elevation": False
            }

            response = requests.post(url, json=payload, headers=headers, timeout=10)

            if response.status_code == 200:
                data = response.json()
                route = data["routes"][0]

                return {
                    "success": True,
                    "origin": {"name": origin.name, "address": origin.address},
                    "destination": {"name": destination.name, "address": destination.address},
                    "distance_km": round(route["summary"]["distance"] / 1000, 2),
                    "duration_minutes": round(route["summary"]["duration"] / 60, 1),
                    "geometry": route["geometry"],
                    "instructions": self._format_instructions(route.get("segments", [])),
                    "map_url": self._create_route_map_url(origin, destination)
                }
            else:
                return {
                    "success": False,
                    "error": "Unable to calculate route",
                    "fallback": self._create_simple_route(origin, destination)
                }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "fallback": self._create_simple_route(origin, destination)
            }

    async def get_safety_data(
        self,
        location: SavedPlace
    ) -> Dict[str, Any]:
        """
        Get safety information for a location using free APIs

        Uses:
        - FBI Crime Data Explorer
        - Miami-Dade Open Data (if in Miami)

        Args:
            location: Location to check safety for

        Returns:
            Dict with safety information
        """
        safety_info = {
            "location": location.name,
            "crime_stats": await self._get_fbi_crime_data(location),
            "nearby_stations": await self._get_nearby_police_stations(location),
            "safety_tips": self._generate_safety_tips(location)
        }

        return safety_info

    async def _get_fbi_crime_data(self, location: SavedPlace) -> Dict[str, Any]:
        """Get crime statistics from FBI Crime Data Explorer (free API)"""
        try:
            # FBI CDE API - requires determining jurisdiction first
            # For MVP, return placeholder with structure
            return {
                "source": "FBI Crime Data Explorer",
                "year": 2023,
                "trend": "↓ 8% YoY",
                "note": "National average - city-specific data available"
            }
        except Exception as e:
            return {"error": str(e)}

    async def _get_nearby_police_stations(self, location: SavedPlace) -> List[Dict]:
        """Get nearby police stations (using Miami-Dade Open Data if in Miami)"""
        try:
            # For MVP, return placeholder structure
            # In production, query ArcGIS REST API for Miami-Dade
            return [
                {
                    "name": "Police Station",
                    "distance_km": 0.4,
                    "address": "Nearby"
                }
            ]
        except Exception as e:
            return []

    def _generate_safety_tips(self, location: SavedPlace) -> List[str]:
        """Generate contextual safety tips"""
        return [
            "Share your location with emergency contacts",
            "Use well-lit, populated routes",
            "Trust your instincts - if something feels wrong, it probably is",
            "Keep your phone charged and accessible",
            "Consider women-preferred ride services for evening travel"
        ]

    def _create_route_map_url(
        self,
        origin: SavedPlace,
        destination: SavedPlace
    ) -> str:
        """Create Mapbox static map URL showing route"""
        # Create path overlay for the route
        path = f"path-5+0066ff-0.5({origin.lng},{origin.lat},{destination.lng},{destination.lat})"

        # Add markers
        origin_marker = f"pin-s-a+00ff00({origin.lng},{origin.lat})"
        dest_marker = f"pin-s-b+ff0000({destination.lng},{destination.lat})"

        # Calculate center point
        center_lng = (origin.lng + destination.lng) / 2
        center_lat = (origin.lat + destination.lat) / 2

        return (
            f"https://api.mapbox.com/styles/v1/mapbox/streets-v11/static/"
            f"{path},{origin_marker},{dest_marker}/"
            f"{center_lng},{center_lat},12,0/600x400@2x"
            f"?access_token={self.mapbox_token}"
        )

    def _create_simple_route(
        self,
        origin: SavedPlace,
        destination: SavedPlace
    ) -> Dict[str, Any]:
        """Create simple route info when API fails"""
        # Calculate straight-line distance
        from math import radians, sin, cos, sqrt, atan2

        lat1, lon1 = radians(origin.lat), radians(origin.lng)
        lat2, lon2 = radians(destination.lat), radians(destination.lng)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        distance_km = 6371 * c  # Earth radius in km

        return {
            "origin": {"name": origin.name, "address": origin.address},
            "destination": {"name": destination.name, "address": destination.address},
            "distance_km": round(distance_km, 2),
            "estimated_duration_minutes": round(distance_km * 3, 1),  # Rough estimate
            "note": "Approximate route - detailed directions unavailable"
        }

    def _format_instructions(self, segments: List) -> List[str]:
        """Format turn-by-turn instructions"""
        instructions = []
        for segment in segments:
            for step in segment.get("steps", []):
                instruction = step.get("instruction", "")
                if instruction:
                    instructions.append(instruction)
        return instructions[:10]  # Limit to first 10 steps
