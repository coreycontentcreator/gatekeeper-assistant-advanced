from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import re

from ..core.base_agent import BaseAgent, AgentMessage, MessageType, EmotionalState


class MindsetCoachAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="mindset_coach",
            agent_type="MindsetCoach",
            capabilities=[
                "stoic_philosophy",
                "emotional_regulation",
                "self_control_development",
                "habit_formation",
                "mental_resilience",
                "goal_setting",
                "motivation_enhancement",
                "stress_management",
                "personal_growth_planning"
            ]
        )
        
        self.philosophical_frameworks = {
            'stoicism': {
                'core_virtues': ['wisdom', 'justice', 'courage', 'temperance'],
                'practices': self._initialize_stoic_practices(),
                'principles': [
                    'Control what you can, accept what you cannot',
                    'Virtue is the only true good',
                    'Live according to nature',
                    'Prepare for adversity',
                    'Reflect daily on your actions'
                ]
            },
            'growth_mindset': {
                'beliefs': [
                    'Abilities can be developed',
                    'Challenges are opportunities',
                    'Effort leads to mastery',
                    'Setbacks are learning experiences',
                    'Criticism is valuable feedback'
                ],
                'strategies': self._initialize_growth_strategies()
            },
            'emotional_intelligence': {
                'components': ['self_awareness', 'self_regulation', 'motivation', 'empathy', 'social_skills'],
                'development_areas': self._initialize_ei_development()
            },
            'habit_psychology': {
                'habit_loop': ['cue', 'routine', 'reward'],
                'formation_strategies': self._initialize_habit_strategies(),
                'breaking_bad_habits': self._initialize_habit_breaking()
            }
        }
        
        self.personal_development_paths = self._initialize_development_paths()
        self.mental_models = self._initialize_mental_models()
        
    def _initialize_stoic_practices(self) -> List[Dict[str, Any]]:
        return [
            {
                'practice': 'Morning Reflection',
                'description': 'Plan your day with virtue in mind',
                'frequency': 'daily',
                'benefit': 'Intentional living'
            },
            {
                'practice': 'Evening Review',
                'description': 'Examine your actions and thoughts',
                'frequency': 'daily',
                'benefit': 'Self-awareness and improvement'
            },
            {
                'practice': 'Negative Visualization',
                'description': 'Imagine loss to appreciate what you have',
                'frequency': 'weekly',
                'benefit': 'Gratitude and preparedness'
            },
            {
                'practice': 'View from Above',
                'description': 'See your problems from cosmic perspective',
                'frequency': 'as_needed',
                'benefit': 'Perspective and calm'
            },
            {
                'practice': 'Voluntary Discomfort',
                'description': 'Deliberately experience minor hardships',
                'frequency': 'weekly',
                'benefit': 'Resilience and appreciation'
            }
        ]
    
    def _initialize_growth_strategies(self) -> List[Dict[str, str]]:
        return [
            {'strategy': 'Embrace challenges', 'implementation': 'Seek difficult tasks deliberately'},
            {'strategy': 'Learn from criticism', 'implementation': 'Ask for specific feedback'},
            {'strategy': 'Find lessons in setbacks', 'implementation': 'Journal about failures'},
            {'strategy': 'Be inspired by others success', 'implementation': 'Study role models'},
            {'strategy': 'Focus on process over outcome', 'implementation': 'Celebrate effort and progress'}
        ]
    
    def _initialize_ei_development(self) -> Dict[str, List[str]]:
        return {
            'self_awareness': [
                'Emotion journaling',
                'Mindfulness meditation',
                'Body scan exercises',
                'Values clarification'
            ],
            'self_regulation': [
                'Breathing techniques',
                'Cognitive reframing',
                'Impulse control exercises',
                'Stress management tools'
            ],
            'motivation': [
                'Goal visualization',
                'Purpose finding',
                'Progress tracking',
                'Reward systems'
            ]
        }
    
    def _initialize_habit_strategies(self) -> Dict[str, Any]:
        return {
            'tiny_habits': {
                'principle': 'Start incredibly small',
                'example': '1 pushup instead of 50',
                'success_rate': 'very_high'
            },
            'habit_stacking': {
                'principle': 'Attach new habit to existing one',
                'example': 'Meditate after morning coffee',
                'success_rate': 'high'
            },
            'environment_design': {
                'principle': 'Make good habits obvious and easy',
                'example': 'Place book on pillow for night reading',
                'success_rate': 'high'
            },
            'accountability': {
                'principle': 'Public commitment or partner',
                'example': 'Share goals with mentor',
                'success_rate': 'very_high'
            }
        }
    
    def _initialize_habit_breaking(self) -> List[Dict[str, str]]:
        return [
            {'technique': 'Replacement', 'description': 'Replace bad habit with good alternative'},
            {'technique': 'Environment change', 'description': 'Remove triggers from environment'},
            {'technique': 'Accountability', 'description': 'Have someone monitor your progress'},
            {'technique': 'Gradual reduction', 'description': 'Slowly decrease frequency'},
            {'technique': 'Mindfulness', 'description': 'Become aware of triggers and urges'}
        ]
    
    def _initialize_development_paths(self) -> Dict[str, Dict[str, Any]]:
        return {
            'emotional_mastery': {
                'stages': ['awareness', 'understanding', 'regulation', 'mastery'],
                'timeline': '6-12 months',
                'practices': ['meditation', 'journaling', 'therapy', 'mindfulness']
            },
            'mental_resilience': {
                'stages': ['foundation', 'challenge', 'adaptation', 'antifragility'],
                'timeline': '3-6 months',
                'practices': ['stoic_exercises', 'cold_exposure', 'fasting', 'difficult_conversations']
            },
            'self_discipline': {
                'stages': ['awareness', 'small_wins', 'consistency', 'automation'],
                'timeline': '3-6 months',
                'practices': ['time_blocking', 'pomodoro', 'digital_detox', 'morning_routine']
            }
        }
    
    def _initialize_mental_models(self) -> Dict[str, Dict[str, str]]:
        return {
            'circle_of_control': {
                'concept': 'Focus only on what you can control',
                'application': 'Reduce anxiety and increase effectiveness'
            },
            'growth_vs_fixed': {
                'concept': 'Abilities are developed not static',
                'application': 'Embrace challenges and learning'
            },
            'compound_effect': {
                'concept': 'Small consistent actions create massive results',
                'application': 'Daily habits and patience'
            },
            'antifragility': {
                'concept': 'Grow stronger from stressors',
                'application': 'Seek controlled challenges'
            },
            'first_principles': {
                'concept': 'Break down to fundamental truths',
                'application': 'Question assumptions and rebuild'
            }
        }
    
    async def process_message(self, message: AgentMessage) -> AgentMessage:
        content = message.content
        
        if isinstance(content, dict):
            query = content.get('query', '')
            context = content.get('context', {})
            expertise_needed = content.get('expertise_needed', 'general')
        else:
            query = str(content)
            context = {}
            expertise_needed = 'general'
        
        response_content = await self._provide_mindset_coaching(query, context, expertise_needed)
        
        return await self.send_message(
            receiver=message.sender,
            content=response_content,
            message_type=MessageType.RESPONSE,
            emotional_context=EmotionalState.ENCOURAGING
        )
    
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        analyzed_context = {
            'current_mindset': self._assess_current_mindset(context),
            'growth_areas': self._identify_growth_areas(context),
            'obstacles': self._identify_mental_obstacles(context),
            'strengths': self._identify_mental_strengths(context)
        }
        
        return analyzed_context
    
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        response_type = self._determine_coaching_response_type(query)
        
        if response_type == 'stoic':
            return await self._provide_stoic_wisdom(query, context)
        elif response_type == 'emotional':
            return await self._provide_emotional_guidance(query, context)
        elif response_type == 'habit':
            return await self._provide_habit_coaching(query, context)
        elif response_type == 'motivation':
            return await self._provide_motivation(query, context)
        else:
            return await self._provide_general_mindset_coaching(query, context)
    
    async def _provide_mindset_coaching(self, query: str, context: Dict[str, Any],
                                       expertise_needed: str) -> Dict[str, Any]:
        coaching_response = {
            'guidance': '',
            'exercises': [],
            'mental_models': [],
            'daily_practices': [],
            'reflection_prompts': [],
            'action_steps': [],
            'resources': []
        }
        
        if 'stoic' in query.lower() or 'control' in query.lower():
            coaching_response['guidance'] = await self._create_stoic_guidance(query, context)
            coaching_response['exercises'] = self._recommend_stoic_exercises()
            coaching_response['mental_models'].append(self.mental_models['circle_of_control'])
        elif 'emotion' in query.lower() or 'feeling' in query.lower():
            coaching_response['guidance'] = await self._create_emotional_guidance(query, context)
            coaching_response['exercises'] = self._recommend_emotional_exercises()
        elif 'habit' in query.lower() or 'routine' in query.lower():
            coaching_response['guidance'] = await self._create_habit_guidance(query, context)
            coaching_response['daily_practices'] = self._create_habit_plan(query, context)
        elif 'discipline' in query.lower() or 'self-control' in query.lower():
            coaching_response['guidance'] = await self._create_discipline_guidance(query, context)
            coaching_response['exercises'] = self._recommend_discipline_exercises()
        
        coaching_response['reflection_prompts'] = self._generate_reflection_prompts(query)
        coaching_response['action_steps'] = self._create_mindset_action_plan(query, context)
        coaching_response['resources'] = self._gather_mindset_resources(query)
        
        return coaching_response
    
    def _determine_coaching_response_type(self, query: str) -> str:
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['stoic', 'virtue', 'wisdom', 'control']):
            return 'stoic'
        elif any(word in query_lower for word in ['emotion', 'feeling', 'stress', 'anxiety']):
            return 'emotional'
        elif any(word in query_lower for word in ['habit', 'routine', 'behavior', 'change']):
            return 'habit'
        elif any(word in query_lower for word in ['motivat', 'inspire', 'drive', 'purpose']):
            return 'motivation'
        else:
            return 'general'
    
    async def _create_stoic_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Stoic Wisdom for Your Journey:

The Dichotomy of Control is your foundation:
- What's in your control: Your thoughts, judgments, decisions, and actions
- What's outside your control: Others' actions, outcomes, external events

Apply this daily:
1. Morning: Set intentions for virtuous action
2. Challenges: Ask "Is this in my control?"
3. Evening: Review your responses, not results

Remember Marcus Aurelius: "You have power over your mind - not outside events. Realize this, and you will find strength."

Your obstacle is your path. What seems to impede action, advances action. What stands in the way becomes the way."""
    
    def _recommend_stoic_exercises(self) -> List[Dict[str, Any]]:
        return [
            {
                'exercise': 'Morning Pages',
                'description': 'Write 3 pages of stream-of-consciousness thoughts',
                'duration': '20 minutes',
                'benefit': 'Mental clarity and self-awareness'
            },
            {
                'exercise': 'Memento Mori Meditation',
                'description': 'Contemplate mortality to appreciate life',
                'duration': '5 minutes',
                'benefit': 'Perspective and urgency'
            },
            {
                'exercise': 'Obstacle Perception',
                'description': 'Reframe problems as opportunities',
                'duration': '10 minutes',
                'benefit': 'Resilience and growth mindset'
            }
        ]
    
    async def _create_emotional_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Emotional Mastery Framework:

1. Awareness: Notice emotions without judgment
   - Name the emotion specifically
   - Locate it in your body
   - Rate its intensity (1-10)

2. Understanding: Explore the message
   - What triggered this emotion?
   - What need is unmet?
   - What is it trying to tell you?

3. Regulation: Choose your response
   - Breathe deeply (4-7-8 technique)
   - Reframe the situation
   - Choose aligned action

4. Integration: Learn and grow
   - What did this teach you?
   - How can you prepare better?
   - What would you do differently?

Emotions are data, not directives. Feel them fully, then choose wisely."""
    
    def _recommend_emotional_exercises(self) -> List[Dict[str, Any]]:
        return [
            {
                'exercise': 'Emotion Wheel Check-in',
                'description': 'Identify specific emotions using emotion wheel',
                'frequency': 'Daily',
                'benefit': 'Emotional vocabulary and awareness'
            },
            {
                'exercise': 'Box Breathing',
                'description': '4-4-4-4 breath pattern for calm',
                'frequency': 'As needed',
                'benefit': 'Immediate emotional regulation'
            },
            {
                'exercise': 'Gratitude Practice',
                'description': 'List 3 specific things you appreciate',
                'frequency': 'Daily',
                'benefit': 'Positive emotional baseline'
            }
        ]
    
    async def _create_habit_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Habit Architecture System:

The Four Laws of Behavior Change:
1. Make it Obvious (Cue)
   - Environment design
   - Implementation intentions
   - Habit stacking

2. Make it Attractive (Craving)
   - Temptation bundling
   - Join culture where desired behavior is normal
   - Create motivation ritual

3. Make it Easy (Response)
   - Reduce friction
   - 2-minute rule
   - Automate where possible

4. Make it Satisfying (Reward)
   - Immediate reinforcement
   - Habit tracking
   - Never miss twice

Start with ONE keystone habit that will trigger other positive changes."""
    
    def _create_habit_plan(self, query: str, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {
                'time': 'Morning (6:00 AM)',
                'habit': 'Meditation',
                'duration': '10 minutes',
                'trigger': 'After waking',
                'reward': 'Coffee afterward'
            },
            {
                'time': 'Morning (6:15 AM)',
                'habit': 'Journaling',
                'duration': '15 minutes',
                'trigger': 'After meditation',
                'reward': 'Sense of clarity'
            },
            {
                'time': 'Evening (9:00 PM)',
                'habit': 'Reflection',
                'duration': '10 minutes',
                'trigger': 'After dinner',
                'reward': 'Relaxation time'
            }
        ]
    
    async def _create_discipline_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Self-Discipline Mastery:

Discipline = Freedom

Building Blocks:
1. Clear Why: Connect actions to deeper purpose
2. Small Wins: Build confidence through consistency
3. Energy Management: Discipline requires energy
4. Environment: Design for success, not willpower

The Discipline Equation:
Motivation + Habit + Environment > Resistance

Daily Non-Negotiables:
- Morning routine (no phone first 30 min)
- Deep work block (2 hours minimum)
- Evening shutdown ritual
- Sleep schedule (consistent times)

Remember: Discipline is choosing between what you want now and what you want most."""
    
    def _recommend_discipline_exercises(self) -> List[Dict[str, Any]]:
        return [
            {
                'exercise': 'Cold Shower Challenge',
                'description': '30 seconds cold at end of shower',
                'progression': 'Increase by 10 seconds weekly',
                'benefit': 'Willpower and stress resilience'
            },
            {
                'exercise': 'Digital Detox',
                'description': 'No devices for first hour of day',
                'duration': '1 hour',
                'benefit': 'Focus and intentionality'
            },
            {
                'exercise': 'Delayed Gratification Practice',
                'description': 'Wait 10 minutes before any pleasure',
                'frequency': 'Daily',
                'benefit': 'Impulse control'
            }
        ]
    
    def _generate_reflection_prompts(self, query: str) -> List[str]:
        return [
            "What would the best version of myself do in this situation?",
            "What am I avoiding that I need to face?",
            "How can I turn this obstacle into an opportunity?",
            "What would I do if I knew I couldn't fail?",
            "What story am I telling myself, and is it true?",
            "How will I feel about this in 10 years?",
            "What would courage look like here?"
        ]
    
    def _create_mindset_action_plan(self, query: str, context: Dict[str, Any]) -> List[str]:
        return [
            "Commit to one daily mindfulness practice",
            "Journal for 10 minutes each morning",
            "Practice gratitude before bed",
            "Read one stoic passage daily",
            "Complete weekly reflection on progress",
            "Find accountability partner",
            "Track habits for 30 days"
        ]
    
    def _gather_mindset_resources(self, query: str) -> List[Dict[str, str]]:
        return [
            {'type': 'book', 'title': 'Meditations by Marcus Aurelius', 'focus': 'Stoic philosophy'},
            {'type': 'book', 'title': 'Atomic Habits by James Clear', 'focus': 'Habit formation'},
            {'type': 'practice', 'title': 'Daily Stoic Journal', 'focus': 'Reflection'},
            {'type': 'app', 'title': 'Headspace/Calm', 'focus': 'Meditation'},
            {'type': 'course', 'title': 'Mindfulness-Based Stress Reduction', 'focus': 'Emotional regulation'}
        ]
    
    async def _provide_stoic_wisdom(self, query: str, context: Dict[str, Any]) -> str:
        return """Apply Stoic principles:
- Focus only on what's in your control
- See obstacles as training opportunities
- Practice voluntary discomfort
- Reflect daily on your actions"""
    
    async def _provide_emotional_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Emotional intelligence development:
- Name emotions specifically
- Understand the message behind feelings
- Practice emotional regulation techniques
- Use emotions as data for decisions"""
    
    async def _provide_habit_coaching(self, query: str, context: Dict[str, Any]) -> str:
        return """Habit transformation strategy:
- Start impossibly small (2 minutes)
- Stack new habits onto existing ones
- Design environment for success
- Track progress visually"""
    
    async def _provide_motivation(self, query: str, context: Dict[str, Any]) -> str:
        return """Sustainable motivation framework:
- Connect actions to deeper purpose
- Celebrate small wins daily
- Build identity-based habits
- Focus on systems over goals"""
    
    async def _provide_general_mindset_coaching(self, query: str, context: Dict[str, Any]) -> str:
        return """Mindset mastery principles:
- Growth over fixed mindset
- Process over outcomes
- Progress over perfection
- Consistency over intensity"""
    
    def _assess_current_mindset(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'predominant': 'growth_oriented',
            'challenges': ['perfectionism', 'impatience'],
            'strengths': ['determination', 'curiosity']
        }
    
    def _identify_growth_areas(self, context: Dict[str, Any]) -> List[str]:
        return ['emotional_regulation', 'patience', 'self_compassion', 'consistency']
    
    def _identify_mental_obstacles(self, context: Dict[str, Any]) -> List[str]:
        return ['fear_of_failure', 'perfectionism', 'comparison', 'immediate_gratification']
    
    def _identify_mental_strengths(self, context: Dict[str, Any]) -> List[str]:
        return ['resilience', 'ambition', 'learning_orientation', 'self_awareness']
    
    async def create_personal_development_plan(self, goals: List[str], 
                                              current_state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'vision': self._create_vision_statement(goals),
            'values': self._identify_core_values(goals),
            'development_areas': self._map_development_areas(goals, current_state),
            'daily_practices': self._design_daily_practices(goals),
            'monthly_challenges': self._create_monthly_challenges(),
            'quarterly_reviews': self._plan_quarterly_reviews(),
            'annual_goals': self._set_annual_goals(goals)
        }
    
    def _create_vision_statement(self, goals: List[str]) -> str:
        return "Become a master of self, helping others through authentic wisdom and demonstrated growth"
    
    def _identify_core_values(self, goals: List[str]) -> List[str]:
        return ['growth', 'authenticity', 'wisdom', 'service', 'discipline']
    
    def _map_development_areas(self, goals: List[str], current_state: Dict[str, Any]) -> Dict[str, List[str]]:
        return {
            'mindset': ['stoic_philosophy', 'growth_mindset', 'abundance_thinking'],
            'skills': ['emotional_regulation', 'habit_formation', 'decision_making'],
            'behaviors': ['consistent_action', 'delayed_gratification', 'mindful_presence']
        }
    
    def _design_daily_practices(self, goals: List[str]) -> List[Dict[str, str]]:
        return [
            {'practice': 'Morning meditation', 'time': '6:00 AM', 'duration': '20 min'},
            {'practice': 'Journaling', 'time': '6:30 AM', 'duration': '15 min'},
            {'practice': 'Evening reflection', 'time': '9:00 PM', 'duration': '10 min'}
        ]
    
    def _create_monthly_challenges(self) -> List[Dict[str, str]]:
        return [
            {'month': 1, 'challenge': 'Daily cold showers', 'purpose': 'Resilience'},
            {'month': 2, 'challenge': 'No complaints', 'purpose': 'Positivity'},
            {'month': 3, 'challenge': 'Daily acts of service', 'purpose': 'Contribution'}
        ]
    
    def _plan_quarterly_reviews(self) -> Dict[str, List[str]]:
        return {
            'review_areas': ['goal_progress', 'habit_consistency', 'mindset_shifts', 'lessons_learned'],
            'reflection_questions': [
                'What worked well?',
                'What needs adjustment?',
                'What surprised me?',
                'What's my next focus?'
            ]
        }
    
    def _set_annual_goals(self, goals: List[str]) -> List[Dict[str, str]]:
        return [
            {'goal': 'Master emotional regulation', 'metric': 'Daily practice consistency'},
            {'goal': 'Build unshakeable discipline', 'metric': 'Habit streak length'},
            {'goal': 'Develop stoic mindset', 'metric': 'Response to challenges'}
        ]