# SuperQueen AI 👑

**Smart. Safe. Superb.** - Your personal AI assistant for safety, lifestyle, and daily tasks.

Built with the Claude Agent SDK in Python, SuperQueen AI is a multi-agent system that routes requests to specialized agents for different aspects of your life.

---

## 🌟 Features

### 🚨 Safety First
- **911 Emergency Dispatch** with label-based addressing ("I'm at Work" → auto-resolves address)
- **Emergency Contact Alerts** via SMS with location sharing
- **Safe Route Planning** with FBI crime data and police station overlays
- **Real-time Location Sharing** using Mapbox

### 🤖 5 Specialized AI Agents

1. **Home Agent** - Grocery delivery, home services, errands
2. **Daycare Agent** - Drop-off/pickup, safe routes, child care
3. **Work Agent** - Commute planning, work errands, lunch
4. **Fitness Agent** - Gym routes, workout planning, health tracking
5. **Grocery Agent** - Shopping lists, meal planning, recipes

### 💬 Multi-Platform Support
- WhatsApp Business Cloud API
- Telegram Bot
- Unified messaging interface

---

## 🏗️ Architecture

```
SuperQueen AI
├── agents/              # Specialized AI agents
│   ├── base_agent.py    # Base agent class
│   ├── home_agent.py
│   ├── daycare_agent.py
│   ├── work_agent.py
│   ├── fitness_agent.py
│   └── grocery_agent.py
├── services/            # Core services
│   ├── agent_router.py  # Routes messages to agents
│   ├── emergency_service.py
│   ├── location_service.py
│   ├── messaging_service.py
│   └── user_service.py
├── models.py            # Data models
├── config.py            # Configuration
├── main.py              # FastAPI server
└── demo_setup.py        # Demo data setup
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Redis (for user data storage)
- Anthropic API key (Claude)

### Installation

```bash
# Clone the repository
cd Superqueen

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Edit .env with your API keys
nano .env
```

### Required API Keys

Add these to your `.env` file:

```bash
# Claude API (Required)
ANTHROPIC_API_KEY=your_anthropic_api_key

# Messaging (Choose one or both)
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=your_whatsapp_number
TELEGRAM_BOT_TOKEN=your_telegram_token

# Location Services (Free tier available)
MAPBOX_ACCESS_TOKEN=your_mapbox_token

# Optional Services
RAPIDSOS_API_KEY=your_rapidsos_key  # For 911 integration
UBER_CLIENT_ID=your_uber_id
INSTACART_API_KEY=your_instacart_key
```

### Start Redis

```bash
# Using Docker
docker run -d -p 6379:6379 redis:alpine

# Or install locally
brew install redis  # macOS
redis-server
```

### Run the Server

```bash
python main.py
```

Server runs on `http://localhost:8000`

---

## 🎬 Demo Setup (For Loom Video)

Set up demo data with Miami addresses:

```bash
python demo_setup.py
```

This creates a demo user with:
- 5 saved places (Home, Daycare, Work, Gym, Grocery) in Miami
- 3 emergency contacts
- Ready-to-use test scenarios

### Demo Scenarios

1. **Morning Daycare Drop-off**
   - Message: "I need directions to daycare"
   - Expected: Route from Home → Daycare

2. **Commute to Work**
   - Message: "How do I get to work?"
   - Expected: Route from Daycare → Work

3. **Gym Trip**
   - Message: "I want to go to the gym"
   - Expected: Route to gym with motivation

4. **Grocery Shopping**
   - Message: "I need to buy groceries for dinner"
   - Expected: Shopping list creation

5. **🚨 Emergency - 911 Dispatch**
   - Message: "SOS! I'm at work and need help!"
   - Expected: "Dispatching 911 to: SuperQueen AI Work Agent — WeWork Brickell, 78 SW 7th St"

---

## 📡 Webhook Setup

### WhatsApp (Twilio)

1. Go to Twilio Console → WhatsApp Sandbox
2. Set webhook URL: `https://your-domain.com/webhook/whatsapp`
3. Method: `POST`

### Telegram

1. Set webhook:
```bash
curl -X POST https://api.telegram.org/bot<YOUR_BOT_TOKEN>/setWebhook \
  -d url=https://your-domain.com/webhook/telegram
```

---

## 🔧 API Endpoints

### Health Check
```
GET /
```

### Webhooks
```
POST /webhook/whatsapp  # WhatsApp messages
POST /webhook/telegram  # Telegram messages
```

### User Management
```
GET  /api/user/{user_id}              # Get user profile
POST /api/saved-place                 # Add saved place
POST /api/emergency-contact           # Add emergency contact
```

### Example: Add Saved Place
```bash
curl -X POST http://localhost:8000/api/saved-place \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "demo_user",
    "label": "home",
    "name": "My Home",
    "address": "123 Main St, Miami, FL",
    "lat": 25.7617,
    "lng": -80.1918
  }'
```

---

## 🧪 Testing Emergency Flow

```python
# Test emergency detection
from services.emergency_service import EmergencyService

emergency = EmergencyService()

# Detect emergency
is_emergency = emergency.detect_emergency("SOS! I'm at work!")  # True

# Extract location label
label = emergency.extract_location_label("Help! I'm at daycare")  # "daycare"
```

---

## 💰 Cost Estimate (MVP)

| Service | Cost/Month |
|---------|-----------|
| Claude API | ~$20-50 |
| Redis (local/cloud) | $0-10 |
| WhatsApp (Twilio) | Free (1K msgs) |
| Telegram | Free |
| Mapbox | Free (50K requests) |
| Twilio SMS | ~$5-10 |
| RapidSOS | $0.50/incident |
| **Total** | **~$25-70** |

---

## 🛡️ Free Safety APIs

1. **FBI Crime Data Explorer**
   - Endpoint: `https://api.usa.gov/crime/fbi/cde`
   - Free crime statistics by city

2. **Miami-Dade Open Data**
   - ArcGIS layers for police stations
   - Free, no API key required

3. **OpenRouteService**
   - 2,500 free route requests/day
   - Perfect for MVP

---

## 📋 Project Structure

```
Superqueen/
├── agents/                  # AI agent implementations
│   ├── base_agent.py
│   ├── home_agent.py
│   ├── daycare_agent.py
│   ├── work_agent.py
│   ├── fitness_agent.py
│   └── grocery_agent.py
├── services/                # Core business logic
│   ├── agent_router.py      # Intent classification & routing
│   ├── emergency_service.py # 911 dispatch & alerts
│   ├── location_service.py  # Routes & safety data
│   ├── messaging_service.py # WhatsApp/Telegram
│   └── user_service.py      # User profile management
├── models.py                # Pydantic data models
├── config.py                # Configuration
├── main.py                  # FastAPI application
├── demo_setup.py            # Demo data script
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
└── README.md                # This file
```

---

## 🎥 Loom Video Recording Checklist

- [ ] Run `python demo_setup.py` to populate Miami addresses
- [ ] Start server: `python main.py`
- [ ] Show Home screen with 5 agent buttons
- [ ] Tap Daycare Agent → show Home → Daycare route
- [ ] Tap Work Agent → show Daycare → Work route
- [ ] Tap Fitness Agent → show route to gym
- [ ] Tap Grocery Agent → show route to Whole Foods
- [ ] Tap "🚨 911 Help" → show dispatch pop-up with Work address
- [ ] Toggle "Safe Route ON" → show "Safety data coming soon"
- [ ] End card: "Join the Waitlist at SuperQueenAI.com"

**Duration:** 40-60 seconds
**Style:** User-view only (no backend screens)

---

## 🚧 Future Enhancements

### Phase 2
- [ ] Instacart grocery delivery integration
- [ ] Uber ride booking with women-preferred drivers
- [ ] Stripe payment processing
- [ ] Sovrn (VigLink) affiliate monetization

### Phase 3
- [ ] Live crime incident feeds
- [ ] AI-powered route optimization with safety scoring
- [ ] Group safety features (share location with friends)
- [ ] Voice message support

---

## 🤝 Contributing

This is a demo project for SuperQueen AI MVP. For production deployment:

1. Set up proper authentication
2. Add rate limiting
3. Implement logging and monitoring
4. Use production Redis (not local)
5. Add SSL/TLS for webhooks
6. Implement proper error handling

---

## 📄 License

MIT License - feel free to use for your own projects!

---

## 📞 Support

For questions or demo requests:
- Email: support@superqueenai.com
- Website: https://superqueenai.com

---

**Built with ❤️ using Claude Agent SDK**

🎯 **Mission:** Make every woman feel safer, smarter, and more empowered in their daily life.
