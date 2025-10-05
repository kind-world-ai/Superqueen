"""
SuperQueen AI - Main Application
FastAPI server with webhook endpoints for WhatsApp and Telegram
"""
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from datetime import datetime

from config import Config
from models import Message, AgentContext
from services.user_service import UserService
from services.messaging_service import MessagingService
from services.emergency_service import EmergencyService
from services.agent_router import AgentRouter
from services.location_service import LocationService

# Initialize FastAPI app
app = FastAPI(
    title="SuperQueen AI",
    description="Your personal AI assistant for safety, lifestyle, and daily tasks",
    version="1.0.0"
)

# Add CORS middleware to allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
user_service = UserService()
messaging_service = MessagingService()
emergency_service = EmergencyService()
agent_router = AgentRouter()
location_service = LocationService()


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "SuperQueen AI",
        "status": "active",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    """
    Handle incoming WhatsApp messages from Twilio
    """
    try:
        # Parse form data from Twilio
        form_data = await request.form()
        data = dict(form_data)

        # Parse incoming message
        parsed = messaging_service.parse_incoming_whatsapp(data)

        # Process the message
        response = await process_message(
            platform="whatsapp",
            user_id=parsed["user_id"],
            phone=parsed["user_id"],
            name=parsed.get("profile_name"),
            message_text=parsed["message"]
        )

        # Send response via WhatsApp
        await messaging_service.send_message(
            platform="whatsapp",
            recipient=parsed["user_id"],
            message=response["message"],
            image_url=response.get("image_url")
        )

        return JSONResponse({"status": "success"})

    except Exception as e:
        print(f"WhatsApp webhook error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/webhook/telegram")
async def telegram_webhook(request: Request):
    """
    Handle incoming Telegram messages
    """
    try:
        # Parse JSON data from Telegram
        data = await request.json()

        # Parse incoming message
        parsed = messaging_service.parse_incoming_telegram(data)

        # Show typing indicator
        await messaging_service.send_typing_indicator(
            platform="telegram",
            recipient=parsed["chat_id"]
        )

        # Process the message
        response = await process_message(
            platform="telegram",
            user_id=parsed["user_id"],
            phone=parsed["user_id"],  # Use user_id as phone for Telegram
            name=parsed.get("first_name"),
            message_text=parsed["message"],
            chat_id=parsed["chat_id"]
        )

        # Send response via Telegram
        await messaging_service.send_message(
            platform="telegram",
            recipient=parsed["chat_id"],
            message=response["message"],
            image_url=response.get("image_url")
        )

        return JSONResponse({"status": "success"})

    except Exception as e:
        print(f"Telegram webhook error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


async def process_message(
    platform: str,
    user_id: str,
    phone: str,
    message_text: str,
    name: str = None,
    chat_id: str = None
) -> dict:
    """
    Core message processing logic

    Args:
        platform: "whatsapp" or "telegram"
        user_id: User identifier
        phone: User's phone number
        message_text: Message content
        name: User's name (optional)
        chat_id: Telegram chat ID (optional)

    Returns:
        Dict with response message and optional image_url
    """
    # Get or create user profile
    user = user_service.get_or_create_user(
        user_id=user_id,
        phone=phone,
        name=name
    )

    # Create message object
    message = Message(
        user_id=user_id,
        platform=platform,
        text=message_text
    )

    # Check for emergency
    is_emergency = emergency_service.detect_emergency(message_text)

    if is_emergency:
        # Handle emergency
        location_label = emergency_service.extract_location_label(message_text)

        result = await emergency_service.dispatch_911(
            user=user,
            location_label=location_label,
            additional_info=message_text
        )

        return {
            "message": result["message"],
            "image_url": None
        }

    # Create agent context
    context = AgentContext(
        user=user,
        message=message,
        is_emergency=False
    )

    # Route to appropriate agent
    agent_response = await agent_router.route_message(context)

    # Format response message
    response_text = agent_response["response"]

    # Add routing info for debugging (optional)
    if Config.ANTHROPIC_API_KEY:  # Only in dev mode
        agent_name = agent_response.get("routed_to", "unknown")
        response_text += f"\n\n_[Handled by {agent_name.title()} Agent]_"

    return {
        "message": response_text,
        "image_url": None,
        "agent": agent_response.get("routed_to"),
        "action": agent_response.get("action")
    }


@app.post("/api/saved-place")
async def add_saved_place(request: Request):
    """
    API endpoint to manually add a saved place
    """
    data = await request.json()

    success = user_service.add_saved_place(
        user_id=data["user_id"],
        label=data["label"],
        name=data["name"],
        address=data["address"],
        lat=data["lat"],
        lng=data["lng"]
    )

    if success:
        return {"status": "success", "message": f"Saved place '{data['label']}' added"}
    else:
        raise HTTPException(status_code=404, detail="User not found")


@app.post("/api/emergency-contact")
async def add_emergency_contact(request: Request):
    """
    API endpoint to manually add an emergency contact
    """
    data = await request.json()

    success = user_service.add_emergency_contact(
        user_id=data["user_id"],
        name=data["name"],
        phone=data["phone"],
        relation=data["relation"]
    )

    if success:
        return {"status": "success", "message": f"Emergency contact '{data['name']}' added"}
    else:
        raise HTTPException(status_code=404, detail="User not found")


@app.get("/api/user/{user_id}")
async def get_user_profile(user_id: str):
    """
    Get user profile
    """
    user = user_service.get_user(user_id)

    if user:
        return user.model_dump(mode='json')
    else:
        raise HTTPException(status_code=404, detail="User not found")


@app.post("/api/chat")
async def chat_endpoint(request: Request):
    """
    Web chat endpoint - connects frontend to agent system

    Request body:
    {
        "user_id": "demo_user",
        "agent": "home|daycare|work|fitness|grocery",
        "message": "user message text"
    }
    """
    try:
        data = await request.json()
        user_id = data.get("user_id", "demo_user")
        agent_name = data.get("agent", "home")
        message_text = data.get("message", "")

        if not message_text:
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        # Process the message through the agent system
        response = await process_message(
            platform="web",
            user_id=user_id,
            phone=user_id,  # Use user_id as phone for web users
            message_text=message_text,
            name=data.get("name")
        )

        return {
            "status": "success",
            "response": response["message"],
            "agent": response.get("agent"),
            "action": response.get("action")
        }

    except HTTPException:
        raise
    except Exception as e:
        print(f"Chat endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    print("🚀 Starting SuperQueen AI server...")
    print(f"📍 Listening on port {Config.PORT}")
    print(f"🔗 Webhook URL: {Config.WEBHOOK_URL}")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=Config.PORT,
        reload=True
    )
