import { Button } from '@/components/ui/button';
import { useNavigate } from 'react-router-dom';
import { Shield, Zap, Users, Crown, ArrowRight, CheckCircle, Star, TrendingUp, Sparkles } from 'lucide-react';

export function LandingPage() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-white">
      {/* Navbar */}
      <nav className="fixed top-0 w-full bg-queen-cream/95 backdrop-blur-md border-b border-border z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-20">
            <div className="flex items-center gap-3">
              <img
                src="/SQ_final-1-removebg-preview.png.avif"
                alt="SuperQueen AI Logo"
                className="h-12 w-auto"
              />
              <span className="text-2xl font-bold bg-gradient-to-r from-queen-brown to-queen-brown-dark bg-clip-text text-transparent">
                SuperQueen AI
              </span>
            </div>
            <div className="hidden md:flex items-center gap-8">
              <a href="#features" className="text-gray-700 hover:text-primary font-medium">Features</a>
              <a href="#how-it-works" className="text-gray-700 hover:text-primary font-medium">How It Works</a>
              <Button onClick={() => navigate('/dashboard')} className="bg-primary hover:bg-queen-brown-dark text-white">
                Get Started Free
              </Button>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="pt-32 pb-20 px-4 sm:px-6 lg:px-8 bg-gradient-to-br from-queen-cream via-muted to-white">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <div className="inline-flex items-center gap-2 bg-secondary/50 text-queen-brown-dark px-4 py-2 rounded-full text-sm font-medium mb-6">
                <Zap className="h-4 w-4" />
                AI-Powered Safety Assistant
              </div>
              <h1 className="text-5xl md:text-6xl font-bold mb-6 leading-tight">
                Your Personal AI
                <br />
                <span className="bg-gradient-to-r from-queen-brown via-queen-tan to-queen-brown-dark bg-clip-text text-transparent">
                  Safety Companion
                </span>
              </h1>
              <p className="text-xl text-gray-600 mb-8">
                Smart. Safe. Superb. SuperQueen AI combines cutting-edge AI with emergency services
                to keep you safe while managing your daily life.
              </p>
              <div className="flex flex-col sm:flex-row gap-4">
                <Button
                  size="lg"
                  onClick={() => navigate('/dashboard')}
                  className="bg-primary hover:bg-queen-brown-dark text-white text-lg px-8 py-6 h-auto"
                >
                  Get Started Free
                  <ArrowRight className="ml-2 h-5 w-5" />
                </Button>
                <Button
                  size="lg"
                  variant="outline"
                  className="text-lg px-8 py-6 h-auto border-2 border-primary text-queen-brown-dark hover:bg-queen-cream"
                >
                  Watch Demo
                </Button>
              </div>

              <div className="flex items-center gap-6 mt-8 text-sm text-gray-600">
                <div className="flex items-center gap-1">
                  <Star className="h-4 w-4 text-queen-gold fill-queen-gold" />
                  <Star className="h-4 w-4 text-queen-gold fill-queen-gold" />
                  <Star className="h-4 w-4 text-queen-gold fill-queen-gold" />
                  <Star className="h-4 w-4 text-queen-gold fill-queen-gold" />
                  <Star className="h-4 w-4 text-queen-gold fill-queen-gold" />
                </div>
                <span>Trusted by 10,000+ women</span>
              </div>
            </div>

            <div className="relative">
              <div className="bg-gradient-to-br rounded-3xl p-8 shadow-2xl">
                <img
                  src="/SQ_final-1-removebg-preview.png.avif"
                  alt="SuperQueen AI"
                  className="w-full h-auto"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white border-y border-border">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
            <div>
              <div className="text-4xl font-bold text-primary">5</div>
              <div className="text-gray-600 mt-2">AI Agents</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-primary">24/7</div>
              <div className="text-gray-600 mt-2">Protection</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-primary">1-Tap</div>
              <div className="text-gray-600 mt-2">Emergency</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-primary">10K+</div>
              <div className="text-gray-600 mt-2">Users</div>
            </div>
          </div>
        </div>
      </section>

      {/* Built for Queens Section */}
      <section className="py-20 bg-gradient-to-b from-white to-queen-cream">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-5xl font-bold mb-4">
              Built for Queens,
              <br />
              <span className="bg-gradient-to-r from-queen-brown to-queen-brown-dark bg-clip-text text-transparent">
                By Queens
              </span>
            </h2>
            <p className="text-lg text-gray-600 max-w-3xl mx-auto">
              Every feature is designed with your unique needs in mind, because we understand the
              challenges modern women face.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
            <QueenFeatureCard
              icon={<Shield className="h-7 w-7 text-white" />}
              title="Protect"
              description="Instant alerts, discreet escape tools, and wearable tech that keeps you safe in any situation."
            />
            <QueenFeatureCard
              icon={<TrendingUp className="h-7 w-7 text-white" />}
              title="Elevate"
              description="Automate your day. Get back time. Prioritize you — with built-in wellness, calendar, and life balance tools."
            />
            <QueenFeatureCard
              icon={<Sparkles className="h-7 w-7 text-white" />}
              title="Empower"
              description="Learn, grow, and lead with AI that opens doors to increase and impact."
            />
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-20 bg-queen-cream">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold mb-4">Powered by AI, Built for Safety</h2>
            <p className="text-xl text-gray-600">Everything you need to stay safe and organized</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <FeatureCard
              icon={<Shield className="h-10 w-10 text-queen-brown" />}
              title="911 Emergency Dispatch"
              description="One-tap emergency dispatch with automatic location sharing to 911 and your emergency contacts."
            />
            <FeatureCard
              icon={<Users className="h-10 w-10 text-queen-tan" />}
              title="5 Specialized AI Agents"
              description="Home, Daycare, Work, Fitness, and Grocery agents tailored to your daily routine."
            />
            <FeatureCard
              icon={<Shield className="h-10 w-10 text-queen-brown-dark" />}
              title="Safe Route Planning"
              description="Real-time crime data and police station locations to plan the safest routes."
            />
            <FeatureCard
              icon={<Zap className="h-10 w-10 text-queen-brown" />}
              title="Smart Automation"
              description="AI learns your patterns and proactively suggests actions for your safety and convenience."
            />
            <FeatureCard
              icon={<Crown className="h-10 w-10 text-queen-tan" />}
              title="Multi-Platform"
              description="Works on WhatsApp, Telegram, and Web. Your AI assistant wherever you are."
            />
            <FeatureCard
              icon={<CheckCircle className="h-10 w-10 text-queen-brown-dark" />}
              title="Privacy First"
              description="End-to-end encryption. Your data stays private and secure, always."
            />
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-queen-brown to-queen-brown-dark text-white">
        <div className="max-w-4xl mx-auto text-center px-4">
          <h2 className="text-4xl md:text-5xl font-bold mb-6">
            Ready to Feel Safer Every Day?
          </h2>
          <p className="text-xl mb-8 opacity-90">
            Join thousands of women who trust SuperQueen AI for safety and convenience.
          </p>
          <Button
            size="lg"
            onClick={() => navigate('/dashboard')}
            className="bg-white text-queen-brown-dark hover:bg-queen-cream text-lg px-8 py-6 h-auto"
          >
            Start Your Free Trial
            <ArrowRight className="ml-2 h-5 w-5" />
          </Button>
          <p className="mt-4 text-sm opacity-75">No credit card required • Free forever plan available</p>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-400 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center gap-2 mb-4">
                <img
                  src="/SQ_final-1-removebg-preview.png.avif"
                  alt="SuperQueen AI"
                  className="h-8 w-auto brightness-0 invert"
                />
                <span className="text-white font-bold">SuperQueen AI</span>
              </div>
              <p className="text-sm">Your personal AI safety companion.</p>
            </div>
            <div>
              <h3 className="text-white font-semibold mb-4">Product</h3>
              <ul className="space-y-2 text-sm">
                <li><a href="#features" className="hover:text-white">Features</a></li>
                <li><a href="#" className="hover:text-white">Security</a></li>
              </ul>
            </div>
            <div>
              <h3 className="text-white font-semibold mb-4">Company</h3>
              <ul className="space-y-2 text-sm">
                <li><a href="#" className="hover:text-white">About</a></li>
                <li><a href="#" className="hover:text-white">Blog</a></li>
              </ul>
            </div>
            <div>
              <h3 className="text-white font-semibold mb-4">Legal</h3>
              <ul className="space-y-2 text-sm">
                <li><a href="#" className="hover:text-white">Privacy</a></li>
                <li><a href="#" className="hover:text-white">Terms</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-8 pt-8 text-center text-sm">
            <p>&copy; 2024 SuperQueen AI. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

function FeatureCard({ icon, title, description }: { icon: React.ReactNode; title: string; description: string }) {
  return (
    <div className="bg-white p-6 rounded-xl border border-border hover:shadow-lg transition-shadow hover:border-primary">
      <div className="mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}

function QueenFeatureCard({ icon, title, description }: { icon: React.ReactNode; title: string; description: string }) {
  return (
    <div className="bg-white p-8 rounded-2xl shadow-lg hover:shadow-xl transition-all duration-300 hover:-translate-y-1 border border-secondary">
      <div className="flex flex-col items-center text-center">
        <div className="w-16 h-16 rounded-full bg-gradient-to-br from-queen-brown to-queen-brown-dark flex items-center justify-center mb-6 shadow-lg">
          {icon}
        </div>
        <h3 className="text-2xl font-bold mb-4 text-gray-900">{title}</h3>
        <p className="text-gray-600 leading-relaxed">{description}</p>
      </div>
    </div>
  );
}
