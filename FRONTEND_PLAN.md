# SuperQueen AI - Frontend Architecture Plan

## 🎯 Design Philosophy: Agentic UI

### Core Principles
1. **Multi-Agent Awareness**: User always knows which agent they're talking to
2. **Context Persistence**: Each agent remembers conversation context
3. **Visual Distinction**: Each agent has unique color, avatar, personality
4. **Safety First**: Emergency features are always one tap away
5. **Conversational**: Chat-based interface with streaming responses

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    SuperQueen AI Web App                │
│                   (React + Vite + Shadcn)               │
└─────────────────────────────────────────────────────────┘
                           │
                           ├── Authentication Layer
                           │   └── JWT + Local Storage
                           │
                           ├── Agent Communication
                           │   ├── REST API (FastAPI backend)
                           │   └── WebSocket (streaming)
                           │
                           ├── State Management
                           │   └── React Context + Zustand
                           │
                           └── UI Components (Shadcn/ui)
                               ├── Agent Cards
                               ├── Chat Interface
                               ├── Map View
                               └── Emergency Panel
```

---

## 🎨 Visual Design System

### Agent Color Palette

| Agent | Primary Color | Emotion | Icon |
|-------|--------------|---------|------|
| **Home** | `#10B981` (Green) | Comfort, Safety | 🏠 |
| **Daycare** | `#F59E0B` (Amber) | Care, Warmth | 👶 |
| **Work** | `#3B82F6` (Blue) | Professional, Focus | 💼 |
| **Fitness** | `#EF4444` (Red) | Energy, Motivation | 💪 |
| **Grocery** | `#8B5CF6` (Purple) | Organization, Fresh | 🛒 |

### Emergency Color
- **SOS Red**: `#DC2626` (for emergency button)

---

## 📱 Page Structure

### 1. **Landing Page** (`/`)
- Hero section with value proposition
- "Join Waitlist" CTA
- Feature showcase (Safety, Agents, Routes)
- Demo video embed (Loom)

### 2. **Auth Pages** (`/login`, `/register`)
- Clean, minimal design
- Email/phone + password
- Social login (Google, Apple) - Phase 2
- "Continue as Guest" option

### 3. **Dashboard** (`/dashboard`)
- **Agent Hub**: 5 large agent cards
- **Quick Actions Bar**: SOS, Safe Route Toggle
- **Recent Conversations**: Last 3 chats
- **Location Status**: Current saved places count

### 4. **Agent Chat** (`/chat/:agentName`)
- **Header**: Agent avatar, name, status
- **Chat Messages**: Streaming responses
- **Input**: Message box + voice input (Phase 2)
- **Quick Actions**: Context-aware buttons
- **Switch Agent**: Dropdown to change agent

### 5. **Profile** (`/profile`)
- **Personal Info**: Name, phone, email
- **Saved Places**: 5 location cards (editable)
- **Emergency Contacts**: List with add/edit/delete
- **Preferences**: Notifications, safe route settings

### 6. **Map View** (`/map`)
- **Interactive Map**: Mapbox GL JS
- **Route Display**: Origin → Destination
- **Safety Overlays**: Crime data, police stations
- **Toggle Safe Route**: ON/OFF switch

---

## 🧩 Component Architecture

### Core Components (Shadcn/ui + Custom)

```
src/
├── components/
│   ├── ui/                 # Shadcn components
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── dialog.tsx
│   │   ├── input.tsx
│   │   ├── avatar.tsx
│   │   └── ...
│   ├── agents/             # Agent-specific
│   │   ├── AgentCard.tsx
│   │   ├── AgentAvatar.tsx
│   │   ├── AgentSelector.tsx
│   │   └── AgentStatus.tsx
│   ├── chat/               # Chat interface
│   │   ├── ChatContainer.tsx
│   │   ├── MessageBubble.tsx
│   │   ├── StreamingMessage.tsx
│   │   ├── QuickActions.tsx
│   │   └── ChatInput.tsx
│   ├── emergency/          # Emergency features
│   │   ├── SOSButton.tsx
│   │   ├── EmergencyDialog.tsx
│   │   └── DispatchConfirmation.tsx
│   ├── map/                # Map components
│   │   ├── RouteMap.tsx
│   │   ├── SafetyOverlay.tsx
│   │   └── LocationMarker.tsx
│   ├── profile/            # Profile management
│   │   ├── SavedPlaceCard.tsx
│   │   ├── EmergencyContactCard.tsx
│   │   └── AddressForm.tsx
│   └── layout/             # Layout components
│       ├── Navbar.tsx
│       ├── Sidebar.tsx
│       └── Footer.tsx
```

---

## 🔄 User Flow

### Registration & Onboarding
```
1. User visits superqueenai.com
2. Click "Get Started"
3. Register (email/phone + password)
4. Onboarding wizard:
   a. Add Home address
   b. Add Emergency Contact (min 1)
   c. Optional: Add Daycare, Work, Gym, Grocery
5. → Dashboard
```

### Using an Agent
```
1. Dashboard → Click "Daycare Agent"
2. Chat opens with agent greeting
3. User: "I need to drop off my kid"
4. Agent: "I'll help! Would you like:
   - 🗺️ Safe route to daycare
   - 🚗 Book a ride
   - ⏰ Set reminder for pickup"
5. User clicks "Safe route"
6. → Map view with route + safety data
```

### Emergency Flow
```
1. User taps 🚨 SOS button (always visible)
2. Dialog: "Where are you?"
   - Buttons: Home | Daycare | Work | Gym | Grocery
3. User taps "Work"
4. Confirmation: "Dispatching 911 to:
   SuperQueen AI Work Agent
   WeWork Brickell, 78 SW 7th St"
5. ✅ Emergency contacts alerted
6. ✅ 911 notified via RapidSOS
```

---

## 🎨 Key UI Components Design

### 1. Agent Card (Dashboard)
```tsx
<Card className="group hover:shadow-lg transition-all cursor-pointer">
  <CardHeader className="bg-gradient-to-r from-green-500 to-green-600">
    <Avatar className="h-16 w-16">
      <AvatarImage src="/agents/home.png" />
      <AvatarFallback>🏠</AvatarFallback>
    </Avatar>
    <CardTitle className="text-white">Home Agent</CardTitle>
  </CardHeader>
  <CardContent>
    <p className="text-sm text-muted-foreground">
      Grocery delivery, home services, errands
    </p>
    <Badge variant="outline" className="mt-2">
      3 recent conversations
    </Badge>
  </CardContent>
</Card>
```

### 2. Chat Message Bubble
```tsx
<div className={cn(
  "flex gap-3 mb-4",
  isAgent ? "justify-start" : "justify-end"
)}>
  {isAgent && <AgentAvatar agent="home" />}
  <div className={cn(
    "rounded-lg px-4 py-2 max-w-[70%]",
    isAgent
      ? "bg-green-100 text-green-900"
      : "bg-blue-600 text-white"
  )}>
    {message.streaming
      ? <StreamingText text={message.content} />
      : message.content
    }
  </div>
</div>
```

### 3. SOS Button (Always Visible)
```tsx
<Button
  variant="destructive"
  size="lg"
  className="fixed bottom-4 right-4 h-16 w-16 rounded-full shadow-xl z-50 animate-pulse"
  onClick={handleEmergency}
>
  🚨
</Button>
```

### 4. Saved Place Card
```tsx
<Card>
  <CardHeader>
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-3">
        <Avatar className="bg-green-100">🏠</Avatar>
        <div>
          <CardTitle>Home</CardTitle>
          <CardDescription>Brickell City Centre</CardDescription>
        </div>
      </div>
      <Button variant="ghost" size="icon">
        <Edit className="h-4 w-4" />
      </Button>
    </div>
  </CardHeader>
  <CardContent>
    <p className="text-sm">701 S Miami Ave, Miami, FL 33131</p>
    <div className="flex gap-2 mt-2">
      <Badge>🗺️ Show on map</Badge>
      <Badge>🚗 Get directions</Badge>
    </div>
  </CardContent>
</Card>
```

---

## 🔌 Backend Integration

### API Client
```typescript
// src/lib/api.ts
class SuperQueenAPI {
  async sendMessage(agentName: string, message: string) {
    // POST /api/chat with streaming
  }

  async dispatch911(locationLabel: string) {
    // POST /api/emergency/dispatch
  }

  async getSafeRoute(origin: string, destination: string) {
    // GET /api/routes/safe
  }

  async savePlaces(places: SavedPlace[]) {
    // POST /api/user/places
  }
}
```

### WebSocket for Streaming
```typescript
// Streaming agent responses
const ws = new WebSocket('ws://localhost:8000/ws/chat');
ws.onmessage = (event) => {
  const chunk = event.data;
  appendToMessage(chunk); // Real-time streaming
};
```

---

## 📊 State Management

### User Context
```typescript
interface UserState {
  user: User | null;
  savedPlaces: SavedPlace[];
  emergencyContacts: EmergencyContact[];
  currentAgent: AgentName;
  chatHistory: Message[];
}
```

### Agent Context
```typescript
interface AgentState {
  activeAgent: 'home' | 'daycare' | 'work' | 'fitness' | 'grocery';
  agentStatus: 'idle' | 'typing' | 'thinking';
  conversationContext: string;
}
```

---

## 🎬 Demo Features (for Loom)

### Dashboard View
- Show 5 colorful agent cards
- Hover effects
- Recent activity feed

### Agent Interaction
1. Click "Daycare Agent"
2. Agent greeting: "Good morning! Ready for drop-off?"
3. User types: "Show me the route"
4. Streaming response with map link

### Emergency Demo
1. Click 🚨 SOS button
2. Select "Work"
3. Show dispatch confirmation with full address
4. Mock emergency contact alerts

### Safe Route Toggle
1. Plan route from Home → Grocery
2. Toggle "Safe Route ON"
3. Map shows:
   - Crime data overlay (red/yellow/green zones)
   - Nearby police stations
   - Alternative safer route

---

## 📱 Responsive Breakpoints

```css
/* Mobile First */
sm: 640px   /* Mobile landscape */
md: 768px   /* Tablet */
lg: 1024px  /* Desktop */
xl: 1280px  /* Large desktop */
```

### Mobile Optimizations
- Bottom navigation bar
- Full-screen chat
- Swipe gestures between agents
- Large touch targets (min 44px)

---

## 🔐 Authentication Flow

```typescript
// JWT-based auth
POST /api/auth/register
POST /api/auth/login
POST /api/auth/refresh
GET  /api/auth/me

// Store in localStorage
localStorage.setItem('superqueen_token', token);
```

---

## 🚀 Performance Optimizations

1. **Code Splitting**: Lazy load agent components
2. **Image Optimization**: WebP format, lazy loading
3. **Caching**: React Query for server state
4. **Prefetching**: Preload agent data on hover
5. **Streaming**: WebSocket for real-time messages

---

## 🎨 Shadcn/ui Components to Use

- [x] `button` - CTAs, actions
- [x] `card` - Agent cards, saved places
- [x] `dialog` - Modals, confirmations
- [x] `input` - Forms, chat input
- [x] `avatar` - Agent avatars
- [x] `badge` - Status indicators
- [x] `select` - Dropdowns
- [x] `toast` - Notifications
- [x] `tabs` - Profile sections
- [x] `switch` - Safe route toggle
- [x] `progress` - Loading states
- [x] `skeleton` - Loading placeholders

---

## 📦 Folder Structure

```
frontend/
├── public/
│   ├── agents/          # Agent avatars
│   └── assets/
├── src/
│   ├── components/      # UI components
│   ├── pages/           # Route pages
│   ├── lib/             # Utils, API client
│   ├── hooks/           # Custom hooks
│   ├── contexts/        # React contexts
│   ├── types/           # TypeScript types
│   ├── styles/          # Global CSS
│   └── App.tsx
├── package.json
├── vite.config.ts
└── tailwind.config.js
```

---

## ✅ MVP Feature Priority

### Phase 1 (Week 1-2)
- [x] React + Vite + Shadcn setup
- [x] Authentication (Register/Login)
- [x] Dashboard with 5 agent cards
- [x] Basic chat interface
- [x] Saved places management

### Phase 2 (Week 3)
- [x] Emergency SOS button + 911 dispatch UI
- [x] Map view with routes
- [x] Streaming agent responses
- [x] Profile management

### Phase 3 (Week 4)
- [x] Safe route toggle + safety overlays
- [x] Emergency contact management
- [x] Mobile responsive design
- [x] Demo polish for Loom video

---

## 🎥 Loom Recording Flow (Frontend)

1. **Landing Page** (5s)
   - Beautiful hero section
   - "Your AI Safety Companion"

2. **Dashboard** (10s)
   - Show 5 agent cards
   - Hover effects
   - Click "Daycare Agent"

3. **Chat with Agent** (15s)
   - Agent greeting
   - Type: "I need directions to daycare"
   - Streaming response
   - Click "Show Route" button

4. **Map View** (10s)
   - Route displayed
   - Toggle "Safe Route ON"
   - Crime overlay appears

5. **Emergency Demo** (10s)
   - Click 🚨 SOS button
   - Select "Work"
   - Dispatch confirmation shown

6. **Profile Management** (5s)
   - Show saved places
   - Emergency contacts

7. **Outro** (5s)
   - "Join Waitlist at SuperQueenAI.com"

**Total: 60 seconds**

---

## 🛠️ Tech Stack Summary

| Layer | Technology |
|-------|-----------|
| **Framework** | React 18 + Vite |
| **UI Library** | Shadcn/ui + Radix UI |
| **Styling** | TailwindCSS |
| **State** | Zustand + React Query |
| **Routing** | React Router v6 |
| **Maps** | Mapbox GL JS |
| **Forms** | React Hook Form + Zod |
| **HTTP** | Axios |
| **WebSocket** | native WebSocket API |
| **Icons** | Lucide React |

---

**Next Step: Build the frontend?**
