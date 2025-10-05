# SuperQueen AI - Quick Start Guide 🚀

Complete setup guide for the SuperQueen AI multi-agent system with Claude SDK.

---

## 📁 Project Structure

```
Superqueen/
├── backend (Python + Claude SDK)
│   ├── agents/              # 5 AI agents
│   ├── services/            # Core services
│   ├── main.py              # FastAPI server
│   └── requirements.txt
│
└── frontend (React + Shadcn/ui)
    ├── src/
    │   ├── components/      # UI components
    │   ├── pages/           # Routes
    │   └── lib/             # API client
    └── package.json
```

---

## ⚡ Quick Setup (5 Minutes)

### 1. **Backend Setup** (Python + Claude SDK)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env

# Edit .env and add your API keys
nano .env
```

**Required API Keys:**
```bash
ANTHROPIC_API_KEY=your_claude_api_key_here
```

**Start Redis:**
```bash
# Using Docker
docker run -d -p 6379:6379 redis:alpine

# Or locally
redis-server
```

**Run the backend:**
```bash
python main.py
```

Backend runs on `http://localhost:8000`

---

### 2. **Frontend Setup** (React + Vite)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Set up environment
cp .env.example .env

# Edit .env
nano .env
```

**Frontend .env:**
```bash
VITE_API_URL=http://localhost:8000
```

**Run the frontend:**
```bash
npm run dev
```

Frontend runs on `http://localhost:5173`

---

## 🎬 Demo Setup (For Loom Video)

### Populate Demo Data (Miami Addresses)

```bash
# From root directory
python demo_setup.py
```

This creates a demo user with:
- ✅ 5 saved places (Home, Daycare, Work, Gym, Grocery) in Miami
- ✅ 3 emergency contacts
- ✅ Ready-to-use test scenarios

---

## 🎯 Testing the System

### 1. **Test Backend Agents**

Visit: `http://localhost:8000`

You should see:
```json
{
  "service": "SuperQueen AI",
  "status": "active",
  "version": "1.0.0"
}
```

### 2. **Test Frontend**

Visit: `http://localhost:5173`

You should see:
- Beautiful landing page
- "Get Started" button

### 3. **Test Agent Flow**

1. Click "Get Started" → Dashboard
2. See 5 colorful agent cards
3. Click "Daycare Agent"
4. Chat interface opens
5. Type: "I need directions to daycare"
6. Agent responds!

### 4. **Test Emergency Flow**

1. Click 🚨 SOS button (bottom-right)
2. Select "Work"
3. See dispatch confirmation with full address

---

## 🧪 Demo Scenarios

### Scenario 1: Morning Daycare Drop-off
```
User: "I need directions to daycare"
Agent: Daycare Agent provides safe route from Home → Daycare
```

### Scenario 2: Emergency at Work
```
User: Clicks SOS → Selects "Work"
System: "Dispatching 911 to: SuperQueen AI Work Agent — WeWork Brickell, 78 SW 7th St, Miami, FL 33130"
```

### Scenario 3: Grocery Shopping
```
User: "I need to buy groceries for dinner"
Agent: Grocery Agent creates shopping list
```

---

## 🏗️ Architecture Overview

### Backend (Claude SDK Multi-Agent System)

```
FastAPI Server (Port 8000)
    ↓
Agent Router (Intent Classification)
    ↓
┌─────────┬─────────┬──────┬─────────┬─────────┐
│  Home   │ Daycare │ Work │ Fitness │ Grocery │
│  Agent  │  Agent  │Agent │  Agent  │  Agent  │
└─────────┴─────────┴──────┴─────────┴─────────┘
    ↓
Services Layer
    ├─ Emergency Service (911 Dispatch)
    ├─ Location Service (Routes + Safety)
    ├─ Messaging Service (WhatsApp/Telegram)
    └─ User Service (Redis Storage)
```

### Frontend (Agentic UI)

```
React App (Port 5173)
    ├─ Landing Page (/)
    ├─ Dashboard (/dashboard)
    ├─ Chat Pages (/chat/:agentName)
    └─ SOS Button (always visible)
```

---

## 🎨 Key Features

### ✅ Backend (Completed)
- [x] 5 specialized Claude agents (Home, Daycare, Work, Fitness, Grocery)
- [x] Emergency 911 dispatch with label-based addressing
- [x] Agent routing with intent classification
- [x] User profile management (Redis)
- [x] Location services (Mapbox + OpenRouteService)
- [x] Emergency contact alerts (Twilio SMS)
- [x] Safe route planning with crime data

### ✅ Frontend (Completed)
- [x] Beautiful landing page
- [x] Dashboard with 5 agent cards
- [x] Chat interface per agent (color-coded)
- [x] SOS emergency button + dialog
- [x] Responsive design (mobile-first)
- [x] Shadcn/ui components
- [x] API client integration

---

## 📱 Using the System

### Via Web (Frontend)
1. Go to `http://localhost:5173`
2. Click "Get Started"
3. Choose an agent
4. Start chatting!

### Via API (Direct)

**Send Message:**
```bash
curl -X POST http://localhost:8000/webhook/whatsapp \
  -H "Content-Type: application/json" \
  -d '{
    "From": "whatsapp:+1234567890",
    "Body": "I need directions to work",
    "ProfileName": "Demo User"
  }'
```

**911 Dispatch:**
```bash
curl -X POST http://localhost:8000/api/emergency/dispatch \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "demo_user_miami",
    "location_label": "work",
    "additional_info": "Emergency!"
  }'
```

---

## 🔧 API Endpoints

### Backend API

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/webhook/whatsapp` | POST | WhatsApp messages |
| `/webhook/telegram` | POST | Telegram messages |
| `/api/user/{user_id}` | GET | Get user profile |
| `/api/saved-place` | POST | Add saved place |
| `/api/emergency-contact` | POST | Add emergency contact |
| `/api/emergency/dispatch` | POST | 911 dispatch |

---

## 💰 Cost Breakdown (MVP)

| Service | Monthly Cost |
|---------|--------------|
| Claude API | $20-50 |
| Redis (local) | $0 |
| Mapbox (free tier) | $0 |
| OpenRouteService (free) | $0 |
| Twilio SMS | $5-10 |
| RapidSOS | $0.50/incident |
| **Total** | **~$25-60** |

---

## 🎥 Loom Recording Guide

### Recording Flow (60 seconds):

1. **Landing Page** (5s)
   - Show hero section
   - "Smart. Safe. Superb."

2. **Dashboard** (5s)
   - Click "Get Started"
   - Show 5 agent cards

3. **Daycare Agent** (15s)
   - Click "Daycare Agent"
   - Type: "I need directions to daycare"
   - Show agent response

4. **SOS Button** (15s)
   - Click 🚨 SOS
   - Select "Work"
   - Show dispatch confirmation

5. **Other Agents** (10s)
   - Quick tour of other agents

6. **Outro** (5s)
   - "Join the Waitlist at SuperQueenAI.com"

---

## 🚧 Troubleshooting

### Backend Issues

**"Redis connection failed"**
```bash
# Start Redis
docker run -d -p 6379:6379 redis:alpine
```

**"Anthropic API key invalid"**
```bash
# Check .env file
cat .env
# Make sure ANTHROPIC_API_KEY is set
```

### Frontend Issues

**"Module not found: @/..."**
```bash
# Restart dev server
npm run dev
```

**"API request failed"**
```bash
# Check backend is running
curl http://localhost:8000
```

---

## 📚 Documentation

- **Backend README**: [README.md](README.md)
- **Frontend README**: [frontend/README.md](frontend/README.md)
- **Frontend Plan**: [FRONTEND_PLAN.md](FRONTEND_PLAN.md)
- **Demo Setup**: Run `python demo_setup.py`

---

## 🚀 Next Steps

### Phase 2 (Coming Soon)
- [ ] Authentication (JWT)
- [ ] WhatsApp/Telegram integration
- [ ] Map view with safety overlays
- [ ] Stripe payment integration
- [ ] Uber ride booking
- [ ] Instacart grocery delivery

---

## 🤝 Support

Questions? Issues?
- Check the documentation above
- Review code comments
- Test with demo data (`python demo_setup.py`)

---

**🎯 Mission:** Empowering women with AI-powered safety and convenience.

**Built with ❤️ using Claude SDK + React**
