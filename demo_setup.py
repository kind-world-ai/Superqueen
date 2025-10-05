"""
SuperQueen AI - Demo Setup Script
Populates demo data for Loom video recording with Miami addresses
"""
import asyncio
from services.user_service import UserService
from models import SavedPlace, EmergencyContact

# Miami demo addresses
DEMO_ADDRESSES = {
    "home": {
        "label": "home",
        "name": "Brickell City Centre",
        "address": "701 S Miami Ave, Miami, FL 33131",
        "lat": 25.7657,
        "lng": -80.1918
    },
    "daycare": {
        "label": "daycare",
        "name": "Bright Minds International Academy",
        "address": "133 SW 17th Rd, Miami, FL 33129",
        "lat": 25.7584,
        "lng": -80.1963
    },
    "work": {
        "label": "work",
        "name": "WeWork Brickell City Centre",
        "address": "78 SW 7th St, Miami, FL 33130",
        "lat": 25.7663,
        "lng": -80.1932
    },
    "gym": {
        "label": "gym",
        "name": "Anatomy",
        "address": "1220 20th St, Miami Beach, FL 33139",
        "lat": 25.7907,
        "lng": -80.1300
    },
    "grocery": {
        "label": "grocery",
        "name": "Whole Foods Market",
        "address": "299 SE 3rd Ave, Miami, FL 33131",
        "lat": 25.7710,
        "lng": -80.1899
    }
}

DEMO_EMERGENCY_CONTACTS = [
    {
        "name": "Sarah Martinez",
        "phone": "+1-305-555-0101",
        "relation": "sister"
    },
    {
        "name": "Michael Chen",
        "phone": "+1-305-555-0102",
        "relation": "spouse"
    },
    {
        "name": "Dr. Emily Rodriguez",
        "phone": "+1-305-555-0103",
        "relation": "doctor"
    }
]


def setup_demo_user(user_id: str = "demo_user_miami"):
    """
    Set up a demo user with all Miami locations and emergency contacts
    """
    print("🎬 Setting up SuperQueen AI Demo User...")

    user_service = UserService()

    # Create demo user
    user = user_service.get_or_create_user(
        user_id=user_id,
        phone="+1-305-555-0100",
        name="Demo User Miami"
    )

    print(f"✅ Created user: {user.name} ({user.user_id})")

    # Add all saved places
    print("\n📍 Adding saved places:")
    for label, place_data in DEMO_ADDRESSES.items():
        success = user_service.add_saved_place(
            user_id=user_id,
            **place_data
        )
        if success:
            print(f"  ✓ {label.title()}: {place_data['name']}")

    # Add emergency contacts
    print("\n📞 Adding emergency contacts:")
    for contact in DEMO_EMERGENCY_CONTACTS:
        success = user_service.add_emergency_contact(
            user_id=user_id,
            **contact
        )
        if success:
            print(f"  ✓ {contact['name']} ({contact['relation']}): {contact['phone']}")

    # Display summary
    user = user_service.get_user(user_id)
    print("\n" + "="*60)
    print("✨ DEMO USER SETUP COMPLETE")
    print("="*60)
    print(f"\n👤 User: {user.name}")
    print(f"📱 Phone: {user.phone}")
    print(f"\n📍 Saved Places ({len(user.saved_places)}):")
    for label, place in user.saved_places.items():
        print(f"  • {label.title()}: {place.name}")
        print(f"    {place.address}")

    print(f"\n📞 Emergency Contacts ({len(user.emergency_contacts)}):")
    for contact in user.emergency_contacts:
        print(f"  • {contact.name} ({contact.relation}): {contact.phone}")

    print("\n" + "="*60)
    print("🎥 Ready for Loom recording!")
    print("="*60)

    return user


def print_demo_scenarios():
    """Print demo scenario examples for testing"""
    print("\n📋 DEMO SCENARIOS TO TEST:\n")

    scenarios = [
        {
            "title": "1️⃣  Morning Daycare Drop-off",
            "message": "I need directions to daycare",
            "expected": "Daycare Agent provides route from Home → Daycare"
        },
        {
            "title": "2️⃣  Commute to Work",
            "message": "How do I get to work?",
            "expected": "Work Agent provides route from Daycare → Work"
        },
        {
            "title": "3️⃣  Gym Trip",
            "message": "I want to go to the gym after work",
            "expected": "Fitness Agent provides route to gym, offers motivation"
        },
        {
            "title": "4️⃣  Grocery Shopping",
            "message": "I need to buy groceries for dinner",
            "expected": "Grocery Agent helps create shopping list"
        },
        {
            "title": "5️⃣  Emergency - 911 Dispatch",
            "message": "SOS! I'm at work and need help!",
            "expected": "Emergency dispatch to Work location with 911 alert"
        },
        {
            "title": "6️⃣  Safe Route Request",
            "message": "Show me the safest route to daycare",
            "expected": "Daycare Agent provides safe route with crime data"
        }
    ]

    for scenario in scenarios:
        print(f"{scenario['title']}")
        print(f"   Message: \"{scenario['message']}\"")
        print(f"   Expected: {scenario['expected']}\n")


if __name__ == "__main__":
    # Set up demo user
    setup_demo_user()

    # Print test scenarios
    print_demo_scenarios()

    print("\n💡 TIP: Use these messages when recording your Loom video!")
    print("📝 Remember: Toggle 'Safe Route ON' to show safety features\n")
