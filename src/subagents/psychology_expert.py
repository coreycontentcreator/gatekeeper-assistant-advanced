from typing import Dict, Any, List, Optional
from datetime import datetime
import re

from ..core.base_agent import BaseAgent, AgentMessage, MessageType, EmotionalState


class PsychologyExpertAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="psychology_expert",
            agent_type="PsychologyExpert", 
            capabilities=[
                "behavioral_analysis",
                "communication_coaching",
                "body_language_interpretation",
                "negotiation_strategies",
                "conflict_resolution",
                "deception_detection",
                "emotional_intelligence_development",
                "interpersonal_skills"
            ]
        )
        
        self.psychological_frameworks = {
            'cognitive_behavioral': {
                'focus': 'thoughts_behaviors_connection',
                'techniques': ['cognitive_restructuring', 'behavioral_activation', 'thought_challenging']
            },
            'emotional_intelligence': {
                'components': ['self_awareness', 'self_regulation', 'motivation', 'empathy', 'social_skills'],
                'development_strategies': self._load_ei_strategies()
            },
            'communication_models': {
                'nonviolent_communication': ['observation', 'feelings', 'needs', 'requests'],
                'active_listening': ['pay_attention', 'show_listening', 'provide_feedback', 'defer_judgment', 'respond_appropriately']
            },
            'behavioral_patterns': {
                'personality_types': ['assertive', 'passive', 'aggressive', 'passive_aggressive'],
                'communication_styles': ['analytical', 'driver', 'expressive', 'amiable']
            }
        }
        
        self.body_language_indicators = self._initialize_body_language_library()
        self.deception_markers = self._initialize_deception_detection()
        self.negotiation_tactics = self._initialize_negotiation_strategies()
        
    def _load_ei_strategies(self) -> List[Dict[str, Any]]:
        return [
            {'skill': 'self_awareness', 'exercises': ['journaling', 'mindfulness', 'feedback_seeking']},
            {'skill': 'empathy', 'exercises': ['perspective_taking', 'active_listening', 'emotional_mirroring']},
            {'skill': 'social_skills', 'exercises': ['role_playing', 'conflict_resolution_practice', 'networking']}
        ]
    
    def _initialize_body_language_library(self) -> Dict[str, Dict[str, Any]]:
        return {
            'facial_expressions': {
                'genuine_smile': {'indicators': ['crow_feet', 'raised_cheeks'], 'meaning': 'authentic_happiness'},
                'microexpressions': {'duration': '1/25_second', 'reveals': 'true_emotions'},
                'eye_contact': {
                    'maintained': 'confidence_honesty',
                    'avoided': 'discomfort_deception_shyness',
                    'excessive': 'aggression_or_lying'
                }
            },
            'posture': {
                'open': {'arms_uncrossed': 'receptive', 'chest_exposed': 'confident'},
                'closed': {'arms_crossed': 'defensive', 'hunched': 'insecure'},
                'leaning': {'forward': 'interested', 'backward': 'disengaged'}
            },
            'gestures': {
                'hand_movements': {
                    'open_palms': 'honesty_openness',
                    'finger_pointing': 'aggression_blame',
                    'hand_wringing': 'anxiety_nervousness'
                },
                'mirroring': {'copying_movements': 'rapport_agreement'}
            },
            'vocal_cues': {
                'tone': {'rising': 'uncertainty', 'falling': 'certainty', 'monotone': 'disinterest'},
                'pace': {'fast': 'nervousness_excitement', 'slow': 'calm_deliberate'},
                'volume': {'loud': 'confidence_aggression', 'soft': 'insecurity_intimacy'}
            }
        }
    
    def _initialize_deception_detection(self) -> Dict[str, List[str]]:
        return {
            'verbal_indicators': [
                'excessive_details',
                'inconsistent_stories',
                'avoiding_direct_answers',
                'using_distancing_language',
                'repeating_questions',
                'qualifying_statements'
            ],
            'nonverbal_indicators': [
                'reduced_eye_contact',
                'touching_face_or_nose',
                'fidgeting',
                'microexpression_leakage',
                'asymmetrical_expressions',
                'baseline_deviations'
            ],
            'behavioral_changes': [
                'sudden_stillness',
                'change_in_speech_pattern',
                'defensive_posture',
                'grooming_gestures',
                'barrier_objects'
            ]
        }
    
    def _initialize_negotiation_strategies(self) -> Dict[str, Dict[str, Any]]:
        return {
            'collaborative': {
                'approach': 'win_win',
                'tactics': ['interest_identification', 'value_creation', 'option_generation'],
                'when_to_use': 'long_term_relationships'
            },
            'competitive': {
                'approach': 'win_lose',
                'tactics': ['anchoring', 'deadline_pressure', 'limited_authority'],
                'when_to_use': 'one_time_transactions'
            },
            'principled': {
                'approach': 'interest_based',
                'tactics': ['separate_people_from_problem', 'focus_on_interests', 'generate_options', 'use_objective_criteria'],
                'when_to_use': 'complex_negotiations'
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
        
        response_content = await self._provide_psychology_expertise(query, context, expertise_needed)
        
        return await self.send_message(
            receiver=message.sender,
            content=response_content,
            message_type=MessageType.RESPONSE,
            emotional_context=EmotionalState.EMPATHETIC
        )
    
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        analyzed_context = {
            'emotional_state': self._assess_emotional_state(context),
            'communication_pattern': self._identify_communication_pattern(context),
            'behavioral_tendencies': self._analyze_behavioral_tendencies(context),
            'interpersonal_dynamics': self._assess_interpersonal_dynamics(context)
        }
        
        return analyzed_context
    
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        response_type = self._determine_psychology_response_type(query)
        
        if response_type == 'behavioral_analysis':
            return await self._provide_behavioral_analysis(query, context)
        elif response_type == 'communication_help':
            return await self._provide_communication_guidance(query, context)
        elif response_type == 'negotiation':
            return await self._provide_negotiation_advice(query, context)
        elif response_type == 'deception_detection':
            return await self._provide_deception_analysis(query, context)
        else:
            return await self._provide_general_psychology_insight(query, context)
    
    async def _provide_psychology_expertise(self, query: str, context: Dict[str, Any],
                                           expertise_needed: str) -> Dict[str, Any]:
        expertise_response = {
            'analysis': '',
            'insights': [],
            'strategies': [],
            'exercises': [],
            'warning_signs': [],
            'action_steps': []
        }
        
        if 'body language' in query.lower() or 'nonverbal' in query.lower():
            expertise_response['analysis'] = self._analyze_body_language(query)
            expertise_response['insights'] = self._generate_body_language_insights(query)
        elif 'deception' in query.lower() or 'lying' in query.lower():
            expertise_response['warning_signs'] = self.deception_markers['verbal_indicators'][:3]
            expertise_response['analysis'] = self._analyze_deception_potential(query)
        elif 'negotiat' in query.lower():
            expertise_response['strategies'] = self._recommend_negotiation_strategies(context)
        elif 'communicat' in query.lower():
            expertise_response['strategies'] = self._recommend_communication_strategies(context)
            expertise_response['exercises'] = self._suggest_communication_exercises(context)
        
        expertise_response['action_steps'] = self._create_psychological_action_plan(query, context)
        
        return expertise_response
    
    def _determine_psychology_response_type(self, query: str) -> str:
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['behavior', 'personality', 'pattern']):
            return 'behavioral_analysis'
        elif any(word in query_lower for word in ['communicate', 'talk', 'speak', 'conversation']):
            return 'communication_help'
        elif any(word in query_lower for word in ['negotiat', 'deal', 'agreement']):
            return 'negotiation'
        elif any(word in query_lower for word in ['lying', 'deception', 'truth', 'honest']):
            return 'deception_detection'
        else:
            return 'general'
    
    def _analyze_body_language(self, query: str) -> str:
        analysis = "Body language analysis:\n\n"
        
        for category, indicators in self.body_language_indicators.items():
            if category.replace('_', ' ') in query.lower():
                analysis += f"{category.title()}:\n"
                if isinstance(indicators, dict):
                    for key, value in list(indicators.items())[:3]:
                        analysis += f"- {key}: {value}\n"
                break
        
        if analysis == "Body language analysis:\n\n":
            analysis += "Key body language principles:\n"
            analysis += "- Clusters of behaviors are more reliable than single cues\n"
            analysis += "- Context is crucial for interpretation\n"
            analysis += "- Baseline behavior must be established first\n"
        
        return analysis
    
    def _generate_body_language_insights(self, query: str) -> List[str]:
        return [
            "Body language accounts for 55% of communication",
            "Microexpressions reveal true emotions",
            "Cultural differences affect interpretation",
            "Congruence between verbal and nonverbal is key"
        ]
    
    def _analyze_deception_potential(self, query: str) -> str:
        return """Deception detection analysis:

Key principles:
1. Establish baseline behavior first
2. Look for clusters of indicators, not single signs
3. Consider alternative explanations (stress, discomfort)
4. Verbal and nonverbal cues should be analyzed together

Remember: No single indicator definitively proves deception."""
    
    def _recommend_negotiation_strategies(self, context: Dict[str, Any]) -> List[Dict[str, str]]:
        strategies = []
        
        for strategy_name, strategy_details in self.negotiation_tactics.items():
            strategies.append({
                'name': strategy_name.title(),
                'approach': strategy_details['approach'],
                'best_for': strategy_details['when_to_use']
            })
        
        return strategies
    
    def _recommend_communication_strategies(self, context: Dict[str, Any]) -> List[str]:
        return [
            "Use 'I' statements to express feelings without blame",
            "Practice active listening - reflect before responding",
            "Match communication style to the other person",
            "Be aware of your body language",
            "Ask open-ended questions to understand better"
        ]
    
    def _suggest_communication_exercises(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {
                'name': 'Mirror Exercise',
                'description': 'Practice mirroring body language to build rapport',
                'duration': '10 minutes daily',
                'benefit': 'Improved empathy and connection'
            },
            {
                'name': 'Emotion Labeling',
                'description': 'Identify and name emotions in conversations',
                'duration': '5 minutes per conversation',
                'benefit': 'Enhanced emotional intelligence'
            },
            {
                'name': 'Perspective Taking',
                'description': 'Write about situations from others viewpoints',
                'duration': '15 minutes weekly',
                'benefit': 'Increased empathy and understanding'
            }
        ]
    
    def _create_psychological_action_plan(self, query: str, context: Dict[str, Any]) -> List[str]:
        action_plan = []
        
        if 'improve' in query.lower():
            action_plan.extend([
                "Start with self-awareness exercises",
                "Practice one new skill weekly",
                "Seek feedback from trusted sources",
                "Keep a reflection journal"
            ])
        elif 'understand' in query.lower():
            action_plan.extend([
                "Observe behavioral patterns",
                "Ask clarifying questions",
                "Study psychological frameworks",
                "Practice empathy exercises"
            ])
        else:
            action_plan.extend([
                "Apply learned concepts immediately",
                "Monitor your progress",
                "Adjust strategies based on results"
            ])
        
        return action_plan
    
    async def _provide_behavioral_analysis(self, query: str, context: Dict[str, Any]) -> str:
        return """Behavioral analysis indicates:
- Patterns emerge from repeated actions
- Context influences behavior significantly
- Understanding motivation is key to prediction
- Change requires awareness and practice"""
    
    async def _provide_communication_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Communication guidance:
- Listen with intent to understand, not respond
- Validate emotions before addressing content
- Use nonverbal cues to reinforce your message
- Adapt your style to your audience"""
    
    async def _provide_negotiation_advice(self, query: str, context: Dict[str, Any]) -> str:
        return """Negotiation advice:
- Identify interests behind positions
- Create value before claiming it
- Use objective criteria for decisions
- Maintain relationships while being firm on principles"""
    
    async def _provide_deception_analysis(self, query: str, context: Dict[str, Any]) -> str:
        return """Deception analysis:
- Establish behavioral baseline first
- Look for clusters of indicators
- Consider stress as alternative explanation
- Verbal and nonverbal incongruence is key"""
    
    async def _provide_general_psychology_insight(self, query: str, context: Dict[str, Any]) -> str:
        return """Psychological insight:
- Human behavior is complex and multi-faceted
- Emotions drive decisions more than logic
- Understanding yourself improves understanding others
- Growth requires stepping outside comfort zones"""
    
    def _assess_emotional_state(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'primary_emotion': 'curious',
            'intensity': 0.7,
            'stability': 0.8
        }
    
    def _identify_communication_pattern(self, context: Dict[str, Any]) -> str:
        return 'direct_analytical'
    
    def _analyze_behavioral_tendencies(self, context: Dict[str, Any]) -> List[str]:
        return ['goal_oriented', 'learning_focused', 'improvement_seeking']
    
    def _assess_interpersonal_dynamics(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'relationship_style': 'collaborative',
            'conflict_approach': 'problem_solving',
            'trust_building': 'gradual'
        }
    
    async def analyze_interaction(self, interaction_text: str) -> Dict[str, Any]:
        analysis = {
            'emotional_tone': self._detect_emotional_tone(interaction_text),
            'communication_style': self._identify_communication_style(interaction_text),
            'psychological_needs': self._identify_psychological_needs(interaction_text),
            'recommended_approach': self._recommend_interaction_approach(interaction_text)
        }
        
        return analysis
    
    def _detect_emotional_tone(self, text: str) -> str:
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['happy', 'excited', 'great']):
            return 'positive'
        elif any(word in text_lower for word in ['angry', 'frustrated', 'annoyed']):
            return 'negative'
        elif any(word in text_lower for word in ['worried', 'anxious', 'nervous']):
            return 'anxious'
        else:
            return 'neutral'
    
    def _identify_communication_style(self, text: str) -> str:
        if '?' in text:
            return 'inquisitive'
        elif '!' in text:
            return 'assertive'
        elif len(text) > 200:
            return 'detailed'
        else:
            return 'concise'
    
    def _identify_psychological_needs(self, text: str) -> List[str]:
        needs = []
        text_lower = text.lower()
        
        if 'understand' in text_lower:
            needs.append('clarity')
        if 'help' in text_lower:
            needs.append('support')
        if 'achieve' in text_lower or 'goal' in text_lower:
            needs.append('accomplishment')
        if 'connect' in text_lower or 'relate' in text_lower:
            needs.append('connection')
        
        return needs if needs else ['general_interaction']
    
    def _recommend_interaction_approach(self, text: str) -> str:
        style = self._identify_communication_style(text)
        
        if style == 'inquisitive':
            return 'Provide thorough answers with examples'
        elif style == 'assertive':
            return 'Match energy while remaining calm'
        elif style == 'detailed':
            return 'Acknowledge complexity and break down systematically'
        else:
            return 'Be direct and clear in communication'