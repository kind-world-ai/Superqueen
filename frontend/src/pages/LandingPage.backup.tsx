import { Button } from '@/components/ui/button';
import { useNavigate } from 'react-router-dom';
import { Shield, MessageCircle, MapPin, Heart } from 'lucide-react';

export function LandingPage() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-blue-500">
      {/* Navbar */}
      <nav className="fixed top-0 w-full bg-white/10 backdrop-blur-md border-b border-white/20 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-20">
            <div className="flex items-center gap-3">
              <img
                src="/SQ_final-1-removebg-preview.png.avif"
                alt="SuperQueen AI Logo"
                className="h-12 w-auto"
              />
              <span className="text-2xl font-bold text-white">
                SuperQueen AI
              </span>
            </div>
            <Button
              onClick={() => navigate('/dashboard')}
              className="bg-white text-purple-600 hover:bg-gray-100"
            >
              Get Started
            </Button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="min-h-screen flex items-center justify-center px-4 pt-20">
        <div className="max-w-4xl mx-auto text-center text-white">
          <div className="mb-8">
            <img
              src="/SQ_final-1-removebg-preview.png.avif"
              alt="SuperQueen AI"
              className="h-32 w-auto mx-auto mb-6"
            />
          </div>
          <h1 className="text-6xl md:text-7xl font-bold mb-6 drop-shadow-lg">
            SuperQueen AI
          </h1>
          <p className="text-3xl md:text-4xl font-semibold mb-4">
            Smart. Safe. Superb.
          </p>
          <p className="text-xl md:text-2xl mb-12 text-white/90">
            Your personal AI assistant for safety, lifestyle, and daily tasks
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
            <Button
              size="lg"
              className="bg-white text-purple-600 hover:bg-gray-100 text-lg px-8 py-6"
              onClick={() => navigate('/dashboard')}
            >
              Get Started
            </Button>
            <Button
              size="lg"
              variant="outline"
              className="border-white text-white hover:bg-white/20 text-lg px-8 py-6"
            >
              Join Waitlist
            </Button>
          </div>

          {/* Features */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-20">
            <FeatureCard
              icon={<Shield className="h-8 w-8" />}
              title="Safety First"
              description="911 emergency dispatch with location-based alerts"
            />
            <FeatureCard
              icon={<MessageCircle className="h-8 w-8" />}
              title="5 AI Agents"
              description="Specialized agents for Home, Work, Daycare, Fitness, Grocery"
            />
            <FeatureCard
              icon={<MapPin className="h-8 w-8" />}
              title="Safe Routes"
              description="Crime data overlays and police station locations"
            />
            <FeatureCard
              icon={<Heart className="h-8 w-8" />}
              title="Always There"
              description="WhatsApp, Telegram, or web - we're here for you"
            />
          </div>
        </div>
      </div>

      {/* Demo Section */}
      <div className="bg-white py-20">
        <div className="max-w-6xl mx-auto px-4">
          <h2 className="text-4xl font-bold text-center mb-12">
            How It Works
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <StepCard
              number="1"
              title="Choose Your Agent"
              description="Select from Home, Daycare, Work, Fitness, or Grocery agents"
            />
            <StepCard
              number="2"
              title="Chat Naturally"
              description="Ask questions, get directions, plan your day"
            />
            <StepCard
              number="3"
              title="Stay Safe"
              description="One-tap 911 dispatch with your saved locations"
            />
          </div>
        </div>
      </div>

      {/* CTA Section */}
      <div className="bg-gradient-to-r from-purple-600 to-pink-600 py-20 text-white">
        <div className="max-w-4xl mx-auto text-center px-4">
          <h2 className="text-4xl font-bold mb-6">
            Ready to Feel Safer Every Day?
          </h2>
          <p className="text-xl mb-8">
            Join thousands of women who trust SuperQueen AI
          </p>
          <Button
            size="lg"
            className="bg-white text-purple-600 hover:bg-gray-100 text-lg px-8 py-6"
            onClick={() => navigate('/dashboard')}
          >
            Start Your Free Trial
          </Button>
        </div>
      </div>
    </div>
  );
}

function FeatureCard({
  icon,
  title,
  description,
}: {
  icon: React.ReactNode;
  title: string;
  description: string;
}) {
  return (
    <div className="bg-white/10 backdrop-blur-lg rounded-lg p-6 border border-white/20">
      <div className="mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-white/80">{description}</p>
    </div>
  );
}

function StepCard({
  number,
  title,
  description,
}: {
  number: string;
  title: string;
  description: string;
}) {
  return (
    <div className="text-center">
      <div className="bg-gradient-to-r from-purple-600 to-pink-600 text-white w-16 h-16 rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-4">
        {number}
      </div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}
