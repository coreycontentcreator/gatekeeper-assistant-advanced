#!/usr/bin/env python3
"""
Advanced Gatekeeper AI Assistant
Main entry point for the AI assistant system

This AI assistant serves as a personal mentor and advisor with specialized sub-agents
for different competency areas as outlined in the README framework.
"""

import asyncio
import sys
import os
from typing import Dict, Any, Optional
import logging
from datetime import datetime

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.gatekeeper import GatekeeperAgent
from src.subagents.coding_mentor import CodingMentorAgent
from src.subagents.psychology_expert import PsychologyExpertAgent
from src.subagents.business_strategist import BusinessStrategistAgent
from src.subagents.mindset_coach import MindsetCoachAgent
from src.subagents.content_creator import ContentCreatorAgent
from src.core.communication_protocol import CommunicationHub, MessageRouter
from src.user_management.user_profile import UserProfile
from src.learning_path.roadmap_generator import RoadmapGenerator, LearningStyle
from src.knowledge_base.knowledge_manager import KnowledgeBase, ResourceManager
from src.core.base_agent import AgentMessage, MessageType


class GatekeeperAssistant:
    def __init__(self):
        self.setup_logging()
        
        # Core components
        self.knowledge_base = KnowledgeBase()
        self.resource_manager = ResourceManager(self.knowledge_base)
        self.roadmap_generator = RoadmapGenerator()
        self.communication_hub = CommunicationHub()
        self.message_router = MessageRouter(self.communication_hub)
        
        # User profile
        self.user_profile = self._load_or_create_user_profile()
        
        # Main gatekeeper agent
        self.gatekeeper = GatekeeperAgent(self.user_profile.personal_info)
        self.gatekeeper.set_communication_hub(self.communication_hub)
        
        # Specialized sub-agents
        self.sub_agents = {
            'coding_mentor': CodingMentorAgent(),
            'psychology_expert': PsychologyExpertAgent(),
            'business_strategist': BusinessStrategistAgent(),
            'mindset_coach': MindsetCoachAgent(),
            'content_creator': ContentCreatorAgent()
        }
        
        # System state
        self.running = False
        self.session_start = datetime.now()
        
    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('logs/assistant.log'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        # Create logs directory
        os.makedirs('logs', exist_ok=True)
        
        self.logger = logging.getLogger(__name__)
    
    def _load_or_create_user_profile(self) -> UserProfile:
        profile_path = "user_profiles/main_user_profile.json"
        
        try:
            if os.path.exists(profile_path):
                return UserProfile.load_profile(profile_path)
            else:
                # Create new profile with initial setup
                profile = UserProfile("main_user")
                self._initialize_user_profile(profile)
                profile.save_profile(profile_path)
                return profile
        except Exception as e:
            self.logger.warning(f"Could not load profile: {e}. Creating new profile.")
            profile = UserProfile("main_user")
            self._initialize_user_profile(profile)
            return profile
    
    def _initialize_user_profile(self, profile: UserProfile):
        # Set initial aspirations from README
        profile.personal_info.update({
            'aspirations': [
                'Improve coding skills (Python, JavaScript, CSS, HTML, SQL, Next.js)',
                'Develop communication and human psychology understanding',
                'Build successful YouTube channels covering economy, psychology, culture, crime',
                'Develop stoic mindset and emotional control',
                'Achieve financial success through content creation'
            ],
            'learning_style': 'mixed',
            'strengths': ['determination', 'learning_orientation', 'growth_mindset'],
            'weaknesses': ['impatience', 'perfectionism']
        })
        
        # Add initial goals based on README
        profile.add_goal(
            "Master Programming Skills",
            "Develop proficiency in Python, JavaScript, CSS, HTML, SQL, and Next.js for web development",
            "coding",
            priority=1
        )
        
        profile.add_goal(
            "Build YouTube Channel Empire",
            "Create and grow successful YouTube channels covering economy, psychology, culture, and crime topics",
            "business",
            priority=1
        )
        
        profile.add_goal(
            "Develop Stoic Mindset",
            "Build emotional control, self-discipline, and mental resilience through Stoic philosophy",
            "mindset",
            priority=2
        )
        
        profile.add_goal(
            "Master Human Psychology",
            "Understand human behavior, body language, communication, and negotiation for better relationships",
            "psychology",
            priority=2
        )
    
    async def initialize_system(self):
        """Initialize all system components and register agents"""
        self.logger.info("Initializing Gatekeeper Assistant System...")
        
        # Register all agents with communication hub
        await self.communication_hub.register_agent("gatekeeper_main", self.gatekeeper)
        
        for agent_id, agent in self.sub_agents.items():
            await self.communication_hub.register_agent(agent_id, agent)
            self.gatekeeper.register_subagent(agent_id, agent)
        
        self.logger.info("All agents registered successfully")
        
        # Generate initial roadmap
        goals = [goal.title for goal in self.user_profile.goals.values() if goal.status == 'active']
        self.current_roadmap = self.roadmap_generator.generate_personalized_roadmap(
            user_profile=self.user_profile.__dict__,
            goals=goals,
            time_commitment_hours_per_week=10,
            learning_style=LearningStyle.VISUAL
        )
        
        self.logger.info("System initialization complete")
        
        # Display welcome message
        await self._display_welcome_message()
    
    async def _display_welcome_message(self):
        welcome_msg = f"""
╔══════════════════════════════════════════════════════════════════╗
║                    GATEKEEPER AI ASSISTANT                      ║
║                  Your Personal Mentor & Advisor                 ║
╚══════════════════════════════════════════════════════════════════╝

Hello! I'm your Gatekeeper AI Assistant, designed to be your confidant,
mentor, and advisor on your journey to optimal growth and success.

🎯 YOUR CURRENT GOALS:
"""
        print(welcome_msg)
        
        for i, (goal_id, goal) in enumerate(self.user_profile.goals.items(), 1):
            if goal.status == 'active':
                print(f"   {i}. {goal.title}")
                print(f"      Progress: {goal.progress:.1%} | Priority: {goal.priority}/5")
        
        print(f"\n📊 LEARNING ROADMAP GENERATED:")
        print(f"   • Total duration: {self.current_roadmap['timeline']['total_duration_weeks']} weeks")
        print(f"   • Milestones: {len(self.current_roadmap['milestones'])}")
        print(f"   • Resources: {len(self.current_roadmap['resources'])}")
        
        today_advice = self.user_profile.get_personalized_advice()
        print(f"\n💡 TODAY'S FOCUS:")
        print(f"   {today_advice['daily_focus']}")
        
        print(f"\n🧠 MINDSET GUIDANCE:")
        print(f"   {today_advice['mindset_guidance']}")
        
        print(f"\n" + "="*70)
        print("💬 I'm here to help you grow. What would you like to work on today?")
        print("   Type 'help' for commands, 'roadmap' to see your learning path,")
        print("   or just tell me what's on your mind.")
        print("="*70 + "\n")
    
    async def run_interactive_session(self):
        """Main interactive loop"""
        self.running = True
        
        while self.running:
            try:
                user_input = input("\n🗣️  You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle system commands
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    await self._handle_exit()
                    break
                elif user_input.lower() == 'help':
                    self._show_help()
                    continue
                elif user_input.lower() == 'roadmap':
                    await self._show_roadmap()
                    continue
                elif user_input.lower() == 'progress':
                    await self._show_progress()
                    continue
                elif user_input.lower() == 'goals':
                    await self._show_goals()
                    continue
                elif user_input.lower().startswith('set goal'):
                    await self._handle_set_goal(user_input)
                    continue
                
                # Process user input through Gatekeeper
                response = await self._process_user_input(user_input)
                
                # Display response
                await self._display_response(response)
                
                # Update user profile based on interaction
                await self._update_profile_from_interaction(user_input, response)
                
            except KeyboardInterrupt:
                print("\n\n🛑 Interrupted by user. Saving progress...")
                await self._handle_exit()
                break
            except Exception as e:
                self.logger.error(f"Error in interactive session: {e}")
                print(f"❌ An error occurred: {e}")
    
    async def _process_user_input(self, user_input: str) -> Dict[str, Any]:
        """Process user input through the Gatekeeper agent"""
        message = AgentMessage(
            sender="user",
            receiver="gatekeeper_main",
            message_type=MessageType.REQUEST,
            content=user_input
        )
        
        response_message = await self.communication_hub.route_message(message)
        return response_message.content
    
    async def _display_response(self, response: Dict[str, Any]):
        """Display the agent's response in a formatted way"""
        print(f"\n🤖 Gatekeeper: {response.get('message', '')}")
        
        if response.get('insights'):
            print(f"\n💡 Key Insights:")
            for insight in response['insights'][:3]:
                print(f"   • {insight}")
        
        if response.get('recommendations'):
            print(f"\n📋 Recommendations:")
            for rec in response['recommendations'][:3]:
                print(f"   • {rec}")
        
        if response.get('action_items'):
            print(f"\n✅ Action Items:")
            for action in response['action_items'][:3]:
                print(f"   • {action}")
        
        if response.get('emotional_support'):
            print(f"\n💙 {response['emotional_support']}")
        
        if response.get('expert_insights'):
            print(f"\n🎯 Expert Insights:")
            for expert, insight in response['expert_insights'].items():
                if isinstance(insight, dict) and insight.get('guidance'):
                    print(f"   {expert.title()}: {insight['guidance'][:100]}...")
    
    async def _update_profile_from_interaction(self, user_input: str, response: Dict[str, Any]):
        """Update user profile based on the interaction"""
        # Detect topic/domain
        topic = self._detect_topic(user_input)
        emotional_state = self._detect_emotional_state(user_input)
        
        # Record interaction
        self.user_profile.record_interaction(topic, emotional_state, str(response))
        
        # Update mental state if indicated
        if 'stress' in user_input.lower():
            self.user_profile.update_mental_state({'stress_level': 0.7})
        elif 'confident' in user_input.lower():
            self.user_profile.update_mental_state({'confidence_level': 0.8})
        elif 'motivated' in user_input.lower():
            self.user_profile.update_mental_state({'motivation_level': 0.8})
        
        # Save profile periodically
        if self.user_profile.interaction_history['total_interactions'] % 5 == 0:
            self.user_profile.save_profile()
    
    def _detect_topic(self, text: str) -> str:
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['code', 'program', 'python', 'javascript']):
            return 'coding'
        elif any(word in text_lower for word in ['psychology', 'behavior', 'emotion']):
            return 'psychology'
        elif any(word in text_lower for word in ['business', 'youtube', 'money', 'revenue']):
            return 'business'
        elif any(word in text_lower for word in ['mindset', 'stoic', 'discipline', 'habit']):
            return 'mindset'
        elif any(word in text_lower for word in ['content', 'video', 'story']):
            return 'content'
        else:
            return 'general'
    
    def _detect_emotional_state(self, text: str) -> str:
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['frustrated', 'annoyed', 'stuck']):
            return 'frustrated'
        elif any(word in text_lower for word in ['excited', 'happy', 'great']):
            return 'positive'
        elif any(word in text_lower for word in ['confused', 'unsure', 'help']):
            return 'uncertain'
        elif any(word in text_lower for word in ['stressed', 'overwhelmed']):
            return 'stressed'
        else:
            return 'neutral'
    
    def _show_help(self):
        help_text = """
╔══════════════════════════════════════════════════════════════════╗
║                        AVAILABLE COMMANDS                       ║
╚══════════════════════════════════════════════════════════════════╝

🔹 GENERAL COMMANDS:
   help          - Show this help message
   roadmap       - View your personalized learning roadmap
   progress      - See your current progress and achievements
   goals         - View and manage your goals
   exit/quit/bye - Exit the assistant

🔹 GOAL MANAGEMENT:
   set goal [title] - Add a new goal
   
🔹 NATURAL CONVERSATION:
   Just type what's on your mind! I can help with:
   • Coding questions (Python, JavaScript, CSS, HTML, SQL)
   • Psychology and human behavior insights
   • Business strategy and YouTube growth
   • Mindset development and Stoic philosophy
   • Content creation and storytelling

🔹 EXAMPLES:
   "How do I improve my Python skills?"
   "I'm struggling with procrastination"
   "What's the best way to grow a YouTube channel?"
   "Help me understand body language"
   "I need motivation to stick to my goals"

╚══════════════════════════════════════════════════════════════════╝
"""
        print(help_text)
    
    async def _show_roadmap(self):
        print("\n📊 YOUR PERSONALIZED LEARNING ROADMAP")
        print("="*60)
        
        for i, milestone in enumerate(self.current_roadmap['milestones'], 1):
            print(f"\n{i}. {milestone['title']}")
            print(f"   📝 {milestone['description']}")
            print(f"   ⏱️  Estimated: {milestone['estimated_hours']} hours")
            print(f"   🎯 Path: {milestone['path']}")
        
        print(f"\n📈 TIMELINE: {self.current_roadmap['timeline']['total_duration_weeks']} weeks total")
        print(f"📚 RESOURCES: {len(self.current_roadmap['resources'])} learning resources")
    
    async def _show_progress(self):
        analysis = self.user_profile.analyze_progress()
        
        print("\n📊 YOUR PROGRESS ANALYSIS")
        print("="*50)
        
        print(f"\n🎯 Goal Completion Rate: {analysis['goal_completion_rate']:.1%}")
        print(f"📈 Learning Consistency: {analysis['learning_consistency']:.1%}")
        print(f"⚡ Current Streak: {self.user_profile.learning_progress['current_streak']} days")
        print(f"🔥 Longest Streak: {self.user_profile.learning_progress['longest_streak']} days")
        
        print(f"\n💪 Strongest Areas:")
        for area in analysis['strongest_areas'][:3]:
            skill = self.user_profile.skills.get(area)
            if skill:
                print(f"   • {area}: {skill.current_level:.1%}")
        
        print(f"\n🎯 Focus Areas:")
        for area in analysis['improvement_areas'][:3]:
            skill = self.user_profile.skills.get(area)
            if skill:
                print(f"   • {area}: {skill.current_level:.1%}")
        
        print(f"\n💡 Recommendations:")
        for rec in analysis['recommendations'][:3]:
            print(f"   • {rec}")
    
    async def _show_goals(self):
        print("\n🎯 YOUR GOALS")
        print("="*40)
        
        active_goals = [g for g in self.user_profile.goals.values() if g.status == 'active']
        completed_goals = [g for g in self.user_profile.goals.values() if g.status == 'completed']
        
        print(f"\n📋 Active Goals ({len(active_goals)}):")
        for goal in active_goals:
            print(f"   • {goal.title}")
            print(f"     Progress: {goal.progress:.1%} | Priority: {goal.priority}/5")
            print(f"     Category: {goal.category}")
        
        if completed_goals:
            print(f"\n✅ Completed Goals ({len(completed_goals)}):")
            for goal in completed_goals:
                print(f"   • {goal.title}")
    
    async def _handle_set_goal(self, user_input: str):
        # Extract goal title from command
        goal_title = user_input[8:].strip()  # Remove "set goal"
        
        if not goal_title:
            print("❌ Please provide a goal title. Example: 'set goal Learn React'")
            return
        
        print(f"\n🎯 Setting up new goal: '{goal_title}'")
        
        # Get category
        print("\nSelect category:")
        print("1. Coding    2. Psychology    3. Business    4. Mindset    5. Content Creation")
        
        try:
            category_choice = input("Enter choice (1-5): ").strip()
            categories = {'1': 'coding', '2': 'psychology', '3': 'business', '4': 'mindset', '5': 'content'}
            category = categories.get(category_choice, 'general')
            
            # Get priority
            priority = input("Priority (1-5, 1=highest): ").strip()
            priority = int(priority) if priority.isdigit() and 1 <= int(priority) <= 5 else 3
            
            # Add goal
            goal = self.user_profile.add_goal(goal_title, "", category, priority)
            print(f"✅ Goal '{goal_title}' added successfully!")
            
        except ValueError:
            print("❌ Invalid input. Goal not added.")
    
    async def _handle_exit(self):
        session_duration = datetime.now() - self.session_start
        
        print(f"\n💾 Saving your progress...")
        self.user_profile.save_profile()
        
        print(f"📊 Session Summary:")
        print(f"   Duration: {session_duration}")
        print(f"   Interactions: {self.user_profile.interaction_history['total_interactions']}")
        
        advice = self.user_profile.get_personalized_advice()
        print(f"\n💭 Reflection for tomorrow:")
        print(f"   {advice['motivation_boost']}")
        
        print(f"\n👋 Until next time, remember: {advice['mindset_guidance']}")
        print(f"🌟 Keep growing! Your future self will thank you.\n")
        
        self.running = False
        
        # Shutdown agents
        await self.communication_hub.shutdown()


async def main():
    """Main entry point"""
    print("🚀 Starting Gatekeeper AI Assistant...")
    
    assistant = GatekeeperAssistant()
    
    try:
        await assistant.initialize_system()
        await assistant.run_interactive_session()
    except Exception as e:
        logging.error(f"Fatal error: {e}")
        print(f"❌ Fatal error occurred: {e}")
    finally:
        print("🔄 System shutdown complete.")


if __name__ == "__main__":
    asyncio.run(main())