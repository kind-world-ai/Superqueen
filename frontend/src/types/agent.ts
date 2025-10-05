export type AgentName = 'home' | 'daycare' | 'work' | 'fitness' | 'grocery';

export interface Agent {
  name: AgentName;
  displayName: string;
  description: string;
  color: string;
  emoji: string;
  capabilities: string[];
}

export const AGENTS: Record<AgentName, Agent> = {
  home: {
    name: 'home',
    displayName: 'Home Agent',
    description: 'Grocery delivery, home services, errands',
    color: '#10B981',
    emoji: '🏠',
    capabilities: ['grocery_order', 'home_delivery', 'route_planning'],
  },
  daycare: {
    name: 'daycare',
    displayName: 'Daycare Agent',
    description: 'Drop-off, pickup, safe routes to daycare',
    color: '#F59E0B',
    emoji: '👶',
    capabilities: ['route_planning', 'reminders', 'safe_route'],
  },
  work: {
    name: 'work',
    displayName: 'Work Agent',
    description: 'Commute planning, work errands, productivity',
    color: '#3B82F6',
    emoji: '💼',
    capabilities: ['commute_planning', 'work_errands', 'lunch_planning'],
  },
  fitness: {
    name: 'fitness',
    displayName: 'Fitness Agent',
    description: 'Gym routes, workout planning, health tracking',
    color: '#EF4444',
    emoji: '💪',
    capabilities: ['route_to_gym', 'workout_planning', 'health_tracking'],
  },
  grocery: {
    name: 'grocery',
    displayName: 'Grocery Agent',
    description: 'Shopping lists, meal planning, recipes',
    color: '#8B5CF6',
    emoji: '🛒',
    capabilities: ['grocery_shopping', 'meal_planning', 'recipe_suggestions'],
  },
};
