import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '../ui/card';
import type { Agent } from '@/types/agent';
import { useNavigate } from 'react-router-dom';

interface AgentCardProps {
  agent: Agent;
}

export function AgentCard({ agent }: AgentCardProps) {
  const navigate = useNavigate();

  return (
    <Card
      className="group hover:shadow-xl transition-all duration-300 cursor-pointer transform hover:scale-105"
      onClick={() => navigate(`/chat/${agent.name}`)}
    >
      <CardHeader
        className="text-white"
        style={{
          background: `linear-gradient(135deg, ${agent.color} 0%, ${agent.color}dd 100%)`,
        }}
      >
        <div className="flex items-center gap-4">
          <div className="text-5xl">{agent.emoji}</div>
          <div>
            <CardTitle className="text-white text-xl">
              SuperQueen AI {agent.displayName}
            </CardTitle>
            <CardDescription className="text-white/90 mt-1">
              {agent.description}
            </CardDescription>
          </div>
        </div>
      </CardHeader>
      <CardContent className="pt-6">
        <div className="flex flex-wrap gap-2">
          {agent.capabilities.map((cap) => (
            <span
              key={cap}
              className="text-xs px-3 py-1 rounded-full bg-muted"
              style={{ borderLeft: `3px solid ${agent.color}` }}
            >
              {cap.replace(/_/g, ' ')}
            </span>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
