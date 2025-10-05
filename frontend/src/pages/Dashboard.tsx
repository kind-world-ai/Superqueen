import { AgentCard } from '@/components/agents/AgentCard';
import { SOSButton } from '@/components/emergency/SOSButton';
import { Button } from '@/components/ui/button';
import { AGENTS } from '@/types/agent';
import { useState } from 'react';

export function Dashboard() {
  const [showEmergencyDialog, setShowEmergencyDialog] = useState(false);

  const agents = Object.values(AGENTS);

  return (
    <div className="min-h-screen bg-gradient-to-br from-queen-cream via-muted to-white">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-border">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <img
                src="/SQ_final-1-removebg-preview.png.avif"
                alt="SuperQueen AI Logo"
                className="h-12 w-auto"
              />
              <div>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-queen-brown to-queen-brown-dark bg-clip-text text-transparent">
                  SuperQueen AI
                </h1>
                <p className="text-gray-600 mt-1">Smart. Safe. Superb.</p>
              </div>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600">Welcome back!</span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Quick Stats */}
        <div className="mb-8">
          <h2 className="text-2xl font-semibold mb-4">Your AI Agents</h2>
          <p className="text-gray-600">
            Choose an agent to get started with your daily tasks
          </p>
        </div>

        {/* Agent Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {agents.map((agent) => (
            <AgentCard key={agent.name} agent={agent} />
          ))}
        </div>

        {/* Recent Activity */}
        <div className="mt-12">
          <h3 className="text-xl font-semibold mb-4">Recent Activity</h3>
          <div className="bg-white rounded-lg shadow-sm border p-6">
            <p className="text-gray-500 text-center py-8">
              No recent conversations yet. Click an agent above to get started!
            </p>
          </div>
        </div>
      </main>

      {/* SOS Button */}
      <SOSButton onClick={() => setShowEmergencyDialog(true)} />

      {/* Emergency Dialog - TODO: Create dialog component */}
      {showEmergencyDialog && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-8 max-w-md w-full mx-4">
            <h2 className="text-2xl font-bold text-red-600 mb-4">
              🚨 Emergency Dispatch
            </h2>
            <p className="mb-6">Where are you right now?</p>
            <div className="grid grid-cols-2 gap-3">
              {Object.values(AGENTS).map((agent) => (
                <Button
                  key={agent.name}
                  className="h-16"
                  style={{ backgroundColor: agent.color }}
                  onClick={() => {
                    alert(`Dispatching 911 to: ${agent.displayName}`);
                    setShowEmergencyDialog(false);
                  }}
                >
                  <span className="mr-2">{agent.emoji}</span>
                  {agent.name.charAt(0).toUpperCase() + agent.name.slice(1)}
                </Button>
              ))}
            </div>
            <Button
              variant="outline"
              className="w-full mt-4"
              onClick={() => setShowEmergencyDialog(false)}
            >
              Cancel
            </Button>
          </div>
        </div>
      )}
    </div>
  );
}
