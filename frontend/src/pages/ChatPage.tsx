import { useState, useRef, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { AGENTS, type AgentName } from '@/types/agent';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { ArrowLeft, Send } from 'lucide-react';
import { chatAPI } from '@/lib/api';

interface Message {
  role: 'user' | 'agent';
  content: string;
  timestamp: Date;
}

export function ChatPage() {
  const { agentName } = useParams<{ agentName: AgentName }>();
  const navigate = useNavigate();
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const agent = agentName ? AGENTS[agentName] : null;

  useEffect(() => {
    if (!agent) {
      navigate('/dashboard');
      return;
    }

    // Send welcome message
    setMessages([
      {
        role: 'agent',
        content: `Hello! I'm your ${agent.displayName}. How can I help you today?`,
        timestamp: new Date(),
      },
    ]);
  }, [agent, navigate]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || !agent) return;

    const userMessage: Message = {
      role: 'user',
      content: input,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // TODO: Replace with actual user ID from auth context
      const response = await chatAPI.sendMessage('demo_user', agent.name, input);

      const agentMessage: Message = {
        role: 'agent',
        content: response.response || 'I received your message!',
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, agentMessage]);
    } catch (error) {
      console.error('Chat error:', error);
      const errorMessage: Message = {
        role: 'agent',
        content: 'Sorry, I encountered an error. Please try again.',
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  if (!agent) return null;

  return (
    <div className="flex flex-col h-screen bg-queen-cream">
      {/* Header */}
      <header
        className="text-white shadow-lg"
        style={{ backgroundColor: agent.color }}
      >
        <div className="max-w-4xl mx-auto px-4 py-4 flex items-center gap-4">
          <Button
            variant="ghost"
            size="icon"
            className="text-white hover:bg-white/20"
            onClick={() => navigate('/dashboard')}
          >
            <ArrowLeft className="h-5 w-5" />
          </Button>
          <div className="flex items-center gap-3">
            <div className="text-4xl">{agent.emoji}</div>
            <div>
              <h1 className="text-xl font-semibold">
                SuperQueen AI {agent.displayName}
              </h1>
              <p className="text-sm text-white/90">{agent.description}</p>
            </div>
          </div>
        </div>
      </header>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto">
        <div className="max-w-4xl mx-auto px-4 py-6 space-y-4">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex ${
                message.role === 'user' ? 'justify-end' : 'justify-start'
              }`}
            >
              {message.role === 'agent' && (
                <div
                  className="w-10 h-10 rounded-full flex items-center justify-center text-xl mr-3 flex-shrink-0"
                  style={{ backgroundColor: agent.color + '20' }}
                >
                  {agent.emoji}
                </div>
              )}
              <div
                className={`max-w-[70%] rounded-2xl px-4 py-3 ${
                  message.role === 'user'
                    ? 'bg-primary text-white'
                    : 'bg-white border border-border shadow-sm'
                }`}
                style={
                  message.role === 'agent'
                    ? { borderLeftColor: agent.color, borderLeftWidth: '3px' }
                    : {}
                }
              >
                <p className="text-sm">{message.content}</p>
                <p
                  className={`text-xs mt-1 ${
                    message.role === 'user' ? 'text-white/80' : 'text-gray-400'
                  }`}
                >
                  {message.timestamp.toLocaleTimeString([], {
                    hour: '2-digit',
                    minute: '2-digit',
                  })}
                </p>
              </div>
            </div>
          ))}
          {isLoading && (
            <div className="flex justify-start">
              <div
                className="w-10 h-10 rounded-full flex items-center justify-center text-xl mr-3"
                style={{ backgroundColor: agent.color + '20' }}
              >
                {agent.emoji}
              </div>
              <div className="bg-white border border-border rounded-2xl px-4 py-3">
                <div className="flex gap-1">
                  <div className="w-2 h-2 bg-primary rounded-full animate-bounce" />
                  <div
                    className="w-2 h-2 bg-primary rounded-full animate-bounce"
                    style={{ animationDelay: '0.1s' }}
                  />
                  <div
                    className="w-2 h-2 bg-primary rounded-full animate-bounce"
                    style={{ animationDelay: '0.2s' }}
                  />
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input */}
      <div className="border-t border-border bg-white">
        <div className="max-w-4xl mx-auto px-4 py-4">
          <div className="flex gap-2">
            <Input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Type your message..."
              className="flex-1"
              disabled={isLoading}
            />
            <Button
              onClick={handleSend}
              disabled={!input.trim() || isLoading}
              className="bg-primary hover:bg-queen-brown-dark"
              style={{ backgroundColor: agent.color }}
            >
              <Send className="h-4 w-4" />
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
