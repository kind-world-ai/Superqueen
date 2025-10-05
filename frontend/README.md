# SuperQueen AI - Frontend

Beautiful, responsive web application for SuperQueen AI with agentic design.

## 🎨 Tech Stack

- **React 18** with TypeScript
- **Vite** for fast development
- **Shadcn/ui** + Radix UI for accessible components
- **TailwindCSS** for styling
- **React Router** for navigation
- **Axios** for API calls
- **Zustand** for state management (coming soon)
- **Mapbox GL** for maps (coming soon)

---

## 🚀 Quick Start

### Install Dependencies
```bash
npm install
```

### Set Up Environment
```bash
cp .env.example .env
```

Edit `.env` and add:
```bash
VITE_API_URL=http://localhost:8000  # Your FastAPI backend
VITE_MAPBOX_TOKEN=your_mapbox_token  # Optional for maps
```

### Run Development Server
```bash
npm run dev
```

Open [http://localhost:5173](http://localhost:5173)

---

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/                # Shadcn/ui components
│   │   │   ├── button.tsx
│   │   │   ├── card.tsx
│   │   │   └── input.tsx
│   │   ├── agents/            # Agent-specific components
│   │   │   └── AgentCard.tsx
│   │   └── emergency/         # Emergency features
│   │       └── SOSButton.tsx
│   ├── pages/
│   │   ├── LandingPage.tsx    # Marketing landing page
│   │   ├── Dashboard.tsx      # Agent hub
│   │   └── ChatPage.tsx       # Agent chat interface
│   ├── lib/
│   │   ├── api.ts             # API client
│   │   └── utils.ts           # Utilities
│   ├── types/
│   │   └── agent.ts           # Agent definitions
│   ├── App.tsx                # Main app with routing
│   └── main.tsx               # Entry point
├── public/                    # Static assets
├── .env.example               # Environment variables template
├── tailwind.config.js         # Tailwind configuration
├── vite.config.ts             # Vite configuration
└── package.json
```

---

## 🎨 Design System

### Agent Colors

| Agent | Color | Hex |
|-------|-------|-----|
| Home | Green | `#10B981` |
| Daycare | Amber | `#F59E0B` |
| Work | Blue | `#3B82F6` |
| Fitness | Red | `#EF4444` |
| Grocery | Purple | `#8B5CF6` |

### Agentic UI Principles

1. **Multi-Agent Awareness**: User always knows which agent they're talking to
2. **Visual Distinction**: Each agent has unique color, emoji, personality
3. **Context Persistence**: Conversation history per agent
4. **Safety First**: SOS button always visible

---

## 🧩 Key Components

### AgentCard
Displays agent information on the dashboard with hover effects.

```tsx
<AgentCard agent={AGENTS.home} />
```

### ChatPage
Full-featured chat interface with:
- Agent-specific header with color
- Message bubbles (user vs agent)
- Typing indicators
- Streaming responses (coming soon)

### SOSButton
Floating emergency button with:
- Pulse animation
- Fixed position (bottom-right)
- One-tap emergency dispatch dialog

---

## 📡 API Integration

### API Client (`src/lib/api.ts`)

```typescript
import { chatAPI, emergencyAPI, userAPI } from '@/lib/api';

// Send message to agent
const response = await chatAPI.sendMessage(userId, 'home', 'I need groceries');

// Dispatch 911
const result = await emergencyAPI.dispatch911(userId, 'work', 'Help!');

// Get user profile
const profile = await userAPI.getProfile(userId);
```

---

## 🎬 Pages

### Landing Page (`/`)
- Hero section with CTA
- Feature showcase
- How It Works
- Join Waitlist

### Dashboard (`/dashboard`)
- 5 Agent Cards
- Recent Activity
- Quick Stats
- SOS Button (always visible)

### Chat Page (`/chat/:agentName`)
- Agent-specific chat interface
- Color-coded by agent
- Message history
- Quick actions (coming soon)

---

## 🚧 Coming Soon

### Phase 2 Features
- [ ] Authentication (Register/Login)
- [ ] User Profile Management
- [ ] Saved Places Editor
- [ ] Emergency Contacts Management
- [ ] WebSocket for streaming responses
- [ ] Map View with routes
- [ ] Safe Route toggle with crime data overlays
- [ ] Mobile app (React Native)

---

## 🎥 Demo Mode

For Loom recording, we have:

1. **Landing Page** - Beautiful gradient hero
2. **Dashboard** - 5 colorful agent cards
3. **Chat Interface** - Working chat with each agent
4. **SOS Button** - Emergency dispatch dialog
5. **Responsive Design** - Works on mobile & desktop

### Demo Flow (60 seconds)

1. Landing page (5s)
2. Click "Get Started" → Dashboard (5s)
3. Click "Daycare Agent" → Chat opens (10s)
4. Type "I need directions to daycare" (10s)
5. Agent responds with helpful message (10s)
6. Click SOS button → Emergency dialog (10s)
7. Select "Work" → Dispatch confirmation (5s)
8. Back to dashboard → Show all 5 agents (5s)

---

## 🛠️ Development

### Build for Production
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

### Lint
```bash
npm run lint
```

---

## 🎨 Customization

### Adding New Shadcn/ui Components

```bash
# Example: Add dialog component
npx shadcn-ui@latest add dialog
```

### Modifying Agent Colors

Edit `tailwind.config.js`:

```js
colors: {
  agent: {
    home: "#10B981",      // Change here
    daycare: "#F59E0B",
    work: "#3B82F6",
    fitness: "#EF4444",
    grocery: "#8B5CF6",
  }
}
```

---

## 📱 Responsive Design

Mobile-first approach with breakpoints:

```css
sm: 640px   /* Mobile landscape */
md: 768px   /* Tablet */
lg: 1024px  /* Desktop */
xl: 1280px  /* Large desktop */
```

All components are fully responsive!

---

## 🔗 Backend Integration

Connect to the FastAPI backend:

```bash
# Backend should be running on http://localhost:8000
cd ../
python main.py
```

Then frontend will communicate via REST API:
- `/api/chat` - Send messages
- `/api/emergency/dispatch` - 911 dispatch
- `/api/user/:userId` - User profile
- `/api/saved-place` - Manage places

---

## 🎯 MVP Features (Completed)

- [x] Landing page
- [x] Dashboard with 5 agent cards
- [x] Chat interface per agent
- [x] SOS button with emergency dialog
- [x] Responsive design
- [x] Beautiful UI with Shadcn/ui
- [x] Agentic design (color-coded)
- [x] API client ready

---

## 📄 License

MIT License - Part of SuperQueen AI project

---

**Built with ❤️ using React + Shadcn/ui**

🎯 **Mission:** Empowering women with AI-powered safety and convenience.
