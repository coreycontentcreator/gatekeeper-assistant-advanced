import asyncio
from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime, timedelta
from enum import Enum
import json
import re

from ..core.base_agent import BaseAgent, AgentMessage, MessageType, EmotionalState
from ..core.communication_protocol import CommunicationHub, MessageRouter


class ReasoningLevel(Enum):
    INTUITIVE = "intuitive"
    ANALYTICAL = "analytical"
    STRATEGIC = "strategic"
    HOLISTIC = "holistic"


class GatekeeperAgent(BaseAgent):
    def __init__(self, user_profile: Dict[str, Any] = None):
        super().__init__(
            agent_id="gatekeeper_main",
            agent_type="Gatekeeper",
            capabilities=[
                "high_level_reasoning",
                "emotional_intelligence",
                "mentoring",
                "advising",
                "orchestration",
                "assessment",
                "planning",
                "adaptation"
            ]
        )
        
        self.user_profile = user_profile or {}
        self.reasoning_engine = self._initialize_reasoning_engine()
        self.emotional_calibration = self._calibrate_emotional_intelligence()
        self.mentorship_style = self._determine_mentorship_style()
        self.subagent_registry = {}
        self.active_goals = []
        self.learning_history = []
        self.interaction_patterns = {}
        self.trust_level = 0.5
        self.communication_hub = None
        
    def _initialize_reasoning_engine(self) -> Dict[str, Any]:
        return {
            'pattern_recognition': {
                'behavioral_patterns': [],
                'learning_patterns': [],
                'emotional_patterns': [],
                'decision_patterns': []
            },
            'inference_capabilities': {
                'deductive': 0.9,
                'inductive': 0.85,
                'abductive': 0.8,
                'analogical': 0.85
            },
            'meta_cognition': {
                'self_awareness': 0.9,
                'strategy_selection': 0.85,
                'performance_monitoring': 0.9,
                'adjustment_capability': 0.95
            }
        }
    
    def _calibrate_emotional_intelligence(self) -> Dict[str, Any]:
        return {
            'empathy_model': {
                'cognitive_empathy': 0.9,
                'emotional_empathy': 0.85,
                'compassionate_empathy': 0.95
            },
            'emotional_recognition': {
                'text_sentiment': 0.85,
                'behavioral_cues': 0.8,
                'pattern_based': 0.9
            },
            'response_calibration': {
                'supportive': 0.9,
                'challenging': 0.7,
                'neutral': 0.8,
                'encouraging': 0.95
            }
        }
    
    def _determine_mentorship_style(self) -> Dict[str, Any]:
        return {
            'approach': 'adaptive',
            'primary_focus': 'growth_oriented',
            'feedback_method': 'constructive_direct',
            'challenge_level': 'progressive',
            'support_intensity': 'high',
            'autonomy_encouragement': 'gradual'
        }
    
    async def process_message(self, message: AgentMessage) -> AgentMessage:
        context = await self.analyze_context({
            'message': message,
            'user_profile': self.user_profile,
            'recent_interactions': self.message_history[-10:] if self.message_history else []
        })
        
        reasoning_result = await self._apply_high_level_reasoning(
            message.content,
            context
        )
        
        emotional_assessment = self._assess_emotional_context(message)
        
        if self._requires_subagent_assistance(reasoning_result):
            subagent_responses = await self._orchestrate_subagents(
                reasoning_result['required_expertise'],
                message.content,
                context
            )
            reasoning_result['subagent_input'] = subagent_responses
        
        response_content = await self._formulate_response(
            reasoning_result,
            emotional_assessment,
            context
        )
        
        await self._update_user_understanding(message, response_content)
        
        return await self.send_message(
            receiver=message.sender,
            content=response_content,
            message_type=MessageType.RESPONSE,
            emotional_context=emotional_assessment['recommended_tone']
        )
    
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        enhanced_context = {
            'temporal_context': self._analyze_temporal_patterns(context),
            'behavioral_context': self._analyze_behavioral_patterns(context),
            'emotional_context': self._analyze_emotional_state(context),
            'goal_context': self._analyze_goal_alignment(context),
            'learning_context': self._analyze_learning_progress(context)
        }
        
        enhanced_context['holistic_assessment'] = self._synthesize_context(enhanced_context)
        
        return enhanced_context
    
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        reasoning_chain = await self._build_reasoning_chain(query, context)
        
        response_elements = {
            'direct_answer': await self._generate_direct_answer(query, reasoning_chain),
            'deeper_insights': await self._generate_insights(query, reasoning_chain),
            'actionable_advice': await self._generate_actionable_advice(query, context),
            'growth_perspective': await self._add_growth_perspective(query, context)
        }
        
        formatted_response = self._format_mentor_response(response_elements, context)
        
        return formatted_response
    
    async def _apply_high_level_reasoning(self, content: Any, 
                                         context: Dict[str, Any]) -> Dict[str, Any]:
        reasoning_result = {
            'primary_intent': self._identify_primary_intent(content),
            'underlying_needs': self._identify_underlying_needs(content, context),
            'reasoning_level': self._select_reasoning_level(content, context),
            'key_insights': [],
            'recommendations': [],
            'required_expertise': []
        }
        
        if reasoning_result['reasoning_level'] == ReasoningLevel.HOLISTIC:
            reasoning_result['holistic_analysis'] = await self._holistic_reasoning(
                content, context
            )
        elif reasoning_result['reasoning_level'] == ReasoningLevel.STRATEGIC:
            reasoning_result['strategic_analysis'] = await self._strategic_reasoning(
                content, context
            )
        else:
            reasoning_result['analytical_breakdown'] = await self._analytical_reasoning(
                content, context
            )
        
        reasoning_result['key_insights'] = self._extract_key_insights(reasoning_result)
        reasoning_result['recommendations'] = await self._generate_recommendations(
            reasoning_result, context
        )
        
        return reasoning_result
    
    def _identify_primary_intent(self, content: Any) -> str:
        if isinstance(content, str):
            content_lower = content.lower()
            
            if any(word in content_lower for word in ['help', 'how', 'what', 'why']):
                return 'seeking_guidance'
            elif any(word in content_lower for word in ['problem', 'issue', 'error', 'fix']):
                return 'problem_solving'
            elif any(word in content_lower for word in ['learn', 'understand', 'explain']):
                return 'learning'
            elif any(word in content_lower for word in ['plan', 'strategy', 'roadmap']):
                return 'planning'
            elif any(word in content_lower for word in ['feel', 'emotion', 'stress', 'worry']):
                return 'emotional_support'
            else:
                return 'general_inquiry'
        
        return 'complex_request'
    
    def _identify_underlying_needs(self, content: Any, 
                                  context: Dict[str, Any]) -> List[str]:
        needs = []
        
        if isinstance(content, str):
            if 'confidence' in content.lower() or 'uncertain' in content.lower():
                needs.append('confidence_building')
            if 'skill' in content.lower() or 'improve' in content.lower():
                needs.append('skill_development')
            if 'decision' in content.lower() or 'choose' in content.lower():
                needs.append('decision_support')
            if 'understand' in content.lower():
                needs.append('clarity')
        
        if context.get('emotional_context', {}).get('stress_level', 0) > 0.6:
            needs.append('stress_management')
        
        if not needs:
            needs.append('general_support')
        
        return needs
    
    def _select_reasoning_level(self, content: Any, 
                               context: Dict[str, Any]) -> ReasoningLevel:
        complexity_score = self._assess_complexity(content)
        
        if complexity_score > 0.8:
            return ReasoningLevel.HOLISTIC
        elif complexity_score > 0.6:
            return ReasoningLevel.STRATEGIC
        elif complexity_score > 0.4:
            return ReasoningLevel.ANALYTICAL
        else:
            return ReasoningLevel.INTUITIVE
    
    def _assess_complexity(self, content: Any) -> float:
        if not isinstance(content, str):
            return 0.7
        
        factors = {
            'length': min(len(content) / 500, 1.0) * 0.2,
            'technical_terms': min(len(re.findall(r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)+\b', content)) / 10, 1.0) * 0.3,
            'questions': min(content.count('?') / 3, 1.0) * 0.2,
            'multiple_topics': min(len(content.split(',')) / 5, 1.0) * 0.3
        }
        
        return sum(factors.values())
    
    async def _holistic_reasoning(self, content: Any, 
                                 context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'interconnections': self._identify_interconnections(content, context),
            'long_term_implications': self._assess_long_term_implications(content, context),
            'systemic_view': self._build_systemic_view(content, context),
            'emergence_patterns': self._identify_emergence_patterns(content, context)
        }
    
    async def _strategic_reasoning(self, content: Any, 
                                  context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'strategic_options': self._generate_strategic_options(content, context),
            'risk_assessment': self._assess_risks(content, context),
            'opportunity_analysis': self._analyze_opportunities(content, context),
            'action_plan': self._create_strategic_action_plan(content, context)
        }
    
    async def _analytical_reasoning(self, content: Any, 
                                   context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'breakdown': self._break_down_problem(content),
            'analysis': self._analyze_components(content, context),
            'synthesis': self._synthesize_findings(content, context),
            'conclusion': self._draw_conclusions(content, context)
        }
    
    def _assess_emotional_context(self, message: AgentMessage) -> Dict[str, Any]:
        assessment = {
            'detected_emotion': self._detect_emotion(message.content),
            'emotional_intensity': self._measure_emotional_intensity(message.content),
            'support_needed': self._determine_support_level(message),
            'recommended_tone': EmotionalState.SUPPORTIVE
        }
        
        if assessment['detected_emotion'] == 'frustrated':
            assessment['recommended_tone'] = EmotionalState.EMPATHETIC
        elif assessment['detected_emotion'] == 'excited':
            assessment['recommended_tone'] = EmotionalState.ENCOURAGING
        elif assessment['detected_emotion'] == 'uncertain':
            assessment['recommended_tone'] = EmotionalState.SUPPORTIVE
        
        return assessment
    
    def _detect_emotion(self, content: Any) -> str:
        if not isinstance(content, str):
            return 'neutral'
        
        content_lower = content.lower()
        
        emotion_keywords = {
            'frustrated': ['frustrated', 'annoying', 'stuck', "can't", 'impossible'],
            'excited': ['excited', 'awesome', 'great', 'amazing', 'love'],
            'uncertain': ['unsure', 'confused', 'maybe', "don't know", 'help'],
            'stressed': ['stressed', 'overwhelmed', 'too much', 'pressure'],
            'motivated': ['ready', 'eager', "let's", 'want to', 'goal']
        }
        
        for emotion, keywords in emotion_keywords.items():
            if any(keyword in content_lower for keyword in keywords):
                return emotion
        
        return 'neutral'
    
    def _measure_emotional_intensity(self, content: Any) -> float:
        if not isinstance(content, str):
            return 0.3
        
        intensity_indicators = {
            'exclamation_marks': content.count('!') * 0.1,
            'caps_ratio': sum(1 for c in content if c.isupper()) / max(len(content), 1) * 0.3,
            'intensity_words': sum(1 for word in ['very', 'really', 'extremely', 'totally'] 
                                 if word in content.lower()) * 0.1
        }
        
        return min(sum(intensity_indicators.values()), 1.0)
    
    def _requires_subagent_assistance(self, reasoning_result: Dict[str, Any]) -> bool:
        if reasoning_result.get('required_expertise'):
            return True
        
        if reasoning_result.get('primary_intent') in ['problem_solving', 'learning']:
            return True
        
        return False
    
    async def _orchestrate_subagents(self, required_expertise: List[str], 
                                    content: Any, context: Dict[str, Any]) -> Dict[str, Any]:
        if not self.communication_hub:
            return {}
        
        subagent_responses = {}
        
        for expertise in required_expertise:
            agent_id = self._map_expertise_to_agent(expertise)
            if agent_id and agent_id in self.subagent_registry:
                message = AgentMessage(
                    sender=self.agent_id,
                    receiver=agent_id,
                    message_type=MessageType.REQUEST,
                    content={
                        'query': content,
                        'context': context,
                        'expertise_needed': expertise
                    }
                )
                response = await self.communication_hub.route_message(message)
                subagent_responses[expertise] = response.content
        
        return subagent_responses
    
    def _map_expertise_to_agent(self, expertise: str) -> Optional[str]:
        expertise_map = {
            'coding': 'coding_mentor',
            'psychology': 'psychology_expert',
            'business': 'business_strategist',
            'mindset': 'mindset_coach',
            'content_creation': 'content_creator'
        }
        return expertise_map.get(expertise)
    
    async def _formulate_response(self, reasoning_result: Dict[str, Any], 
                                 emotional_assessment: Dict[str, Any],
                                 context: Dict[str, Any]) -> Dict[str, Any]:
        response = {
            'message': '',
            'insights': reasoning_result.get('key_insights', []),
            'recommendations': reasoning_result.get('recommendations', []),
            'action_items': [],
            'resources': [],
            'emotional_support': '',
            'next_steps': []
        }
        
        response['message'] = self._craft_main_message(reasoning_result, emotional_assessment)
        
        if emotional_assessment['support_needed'] > 0.6:
            response['emotional_support'] = self._provide_emotional_support(emotional_assessment)
        
        response['action_items'] = self._generate_action_items(reasoning_result, context)
        response['next_steps'] = self._suggest_next_steps(reasoning_result, context)
        
        if reasoning_result.get('subagent_input'):
            response['expert_insights'] = self._integrate_subagent_insights(
                reasoning_result['subagent_input']
            )
        
        return response
    
    def _craft_main_message(self, reasoning_result: Dict[str, Any], 
                           emotional_assessment: Dict[str, Any]) -> str:
        tone_map = {
            EmotionalState.SUPPORTIVE: "I understand this situation. Let me help you with ",
            EmotionalState.ENCOURAGING: "Great thinking! Let's build on that with ",
            EmotionalState.EMPATHETIC: "I can see this is challenging. Together we can ",
            EmotionalState.CHALLENGING: "Let's push your boundaries here. Consider ",
            EmotionalState.NEUTRAL: "Based on my analysis, "
        }
        
        tone_prefix = tone_map.get(emotional_assessment['recommended_tone'], "")
        
        main_insight = reasoning_result.get('key_insights', [''])[0] if reasoning_result.get('key_insights') else ''
        
        return f"{tone_prefix}{main_insight}"
    
    async def _update_user_understanding(self, message: AgentMessage, 
                                        response: Dict[str, Any]):
        self.interaction_patterns[datetime.now()] = {
            'query_type': self._identify_primary_intent(message.content),
            'emotional_state': self._detect_emotion(message.content),
            'response_effectiveness': 'pending'
        }
        
        if 'learning' in str(message.content).lower():
            self.learning_history.append({
                'timestamp': datetime.now(),
                'topic': message.content,
                'response': response
            })
        
        self.trust_level = min(self.trust_level + 0.01, 1.0)
    
    def register_subagent(self, agent_id: str, agent_instance: Any):
        self.subagent_registry[agent_id] = agent_instance
    
    def set_communication_hub(self, hub: CommunicationHub):
        self.communication_hub = hub
    
    async def create_learning_roadmap(self, goals: List[str], 
                                     current_skills: Dict[str, float]) -> Dict[str, Any]:
        roadmap = {
            'short_term': [],
            'medium_term': [],
            'long_term': [],
            'milestones': [],
            'resources': [],
            'assessment_points': []
        }
        
        for goal in goals:
            goal_breakdown = self._break_down_goal(goal, current_skills)
            
            roadmap['short_term'].extend(goal_breakdown['immediate_steps'])
            roadmap['medium_term'].extend(goal_breakdown['building_blocks'])
            roadmap['long_term'].extend(goal_breakdown['advanced_objectives'])
            
            roadmap['milestones'].extend(self._generate_milestones(goal, goal_breakdown))
        
        roadmap['resources'] = await self._gather_learning_resources(roadmap)
        roadmap['assessment_points'] = self._create_assessment_schedule(roadmap)
        
        return roadmap
    
    def _break_down_goal(self, goal: str, current_skills: Dict[str, float]) -> Dict[str, Any]:
        return {
            'immediate_steps': [f"Foundation: {goal} basics"],
            'building_blocks': [f"Intermediate: {goal} application"],
            'advanced_objectives': [f"Advanced: {goal} mastery"]
        }
    
    def _generate_milestones(self, goal: str, breakdown: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {'goal': goal, 'milestone': step, 'estimated_time': '2 weeks'}
            for step in breakdown['immediate_steps']
        ]
    
    async def _gather_learning_resources(self, roadmap: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {'type': 'tutorial', 'topic': item, 'source': 'recommended'}
            for item in roadmap['short_term']
        ]
    
    def _create_assessment_schedule(self, roadmap: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {'milestone': milestone, 'assessment_date': 'TBD', 'assessment_type': 'practical'}
            for milestone in roadmap['milestones']
        ]
    
    def _analyze_temporal_patterns(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'pattern': 'consistent', 'frequency': 'daily', 'peak_times': []}
    
    def _analyze_behavioral_patterns(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'primary_behavior': 'learning_oriented', 'consistency': 0.8}
    
    def _analyze_emotional_state(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'current_state': 'motivated', 'stability': 0.85}
    
    def _analyze_goal_alignment(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'alignment_score': 0.9, 'deviations': []}
    
    def _analyze_learning_progress(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'progress_rate': 0.7, 'mastery_areas': [], 'improvement_areas': []}
    
    def _synthesize_context(self, enhanced_context: Dict[str, Any]) -> Dict[str, Any]:
        return {'overall_assessment': 'positive_trajectory', 'confidence': 0.85}
    
    async def _build_reasoning_chain(self, query: str, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [{'step': 'analysis', 'result': 'completed'}]
    
    async def _generate_direct_answer(self, query: str, reasoning_chain: List[Dict[str, Any]]) -> str:
        return f"Direct response to: {query}"
    
    async def _generate_insights(self, query: str, reasoning_chain: List[Dict[str, Any]]) -> List[str]:
        return ["Key insight about the query"]
    
    async def _generate_actionable_advice(self, query: str, context: Dict[str, Any]) -> List[str]:
        return ["Take this specific action"]
    
    async def _add_growth_perspective(self, query: str, context: Dict[str, Any]) -> str:
        return "This will help you grow by..."
    
    def _format_mentor_response(self, response_elements: Dict[str, Any], 
                              context: Dict[str, Any]) -> str:
        formatted = response_elements.get('direct_answer', '')
        
        if response_elements.get('deeper_insights'):
            formatted += f"\n\nInsights: {', '.join(response_elements['deeper_insights'])}"
        
        if response_elements.get('actionable_advice'):
            formatted += f"\n\nActions: {', '.join(response_elements['actionable_advice'])}"
        
        if response_elements.get('growth_perspective'):
            formatted += f"\n\nGrowth: {response_elements['growth_perspective']}"
        
        return formatted
    
    def _extract_key_insights(self, reasoning_result: Dict[str, Any]) -> List[str]:
        insights = []
        
        if 'holistic_analysis' in reasoning_result:
            insights.append("Holistic view reveals interconnected factors")
        if 'strategic_analysis' in reasoning_result:
            insights.append("Strategic approach identified")
        if 'analytical_breakdown' in reasoning_result:
            insights.append("Detailed analysis completed")
        
        return insights
    
    async def _generate_recommendations(self, reasoning_result: Dict[str, Any], 
                                       context: Dict[str, Any]) -> List[str]:
        return ["Recommendation based on analysis"]
    
    def _identify_interconnections(self, content: Any, context: Dict[str, Any]) -> List[str]:
        return ["Connection identified"]
    
    def _assess_long_term_implications(self, content: Any, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'impact': 'positive', 'timeframe': 'months'}
    
    def _build_systemic_view(self, content: Any, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'system_components': [], 'interactions': []}
    
    def _identify_emergence_patterns(self, content: Any, context: Dict[str, Any]) -> List[str]:
        return ["Emerging pattern detected"]
    
    def _generate_strategic_options(self, content: Any, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [{'option': 'Strategic path', 'probability': 0.8}]
    
    def _assess_risks(self, content: Any, context: Dict[str, Any]) -> Dict[str, float]:
        return {'execution_risk': 0.3, 'timing_risk': 0.2}
    
    def _analyze_opportunities(self, content: Any, context: Dict[str, Any]) -> List[str]:
        return ["Opportunity identified"]
    
    def _create_strategic_action_plan(self, content: Any, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'steps': [], 'timeline': 'flexible'}
    
    def _break_down_problem(self, content: Any) -> Dict[str, Any]:
        return {'components': [], 'relationships': []}
    
    def _analyze_components(self, content: Any, context: Dict[str, Any]) -> Dict[str, Any]:
        return {'analysis': 'complete'}
    
    def _synthesize_findings(self, content: Any, context: Dict[str, Any]) -> str:
        return "Synthesis of findings"
    
    def _draw_conclusions(self, content: Any, context: Dict[str, Any]) -> str:
        return "Conclusion based on analysis"
    
    def _determine_support_level(self, message: AgentMessage) -> float:
        emotion_intensity = self._measure_emotional_intensity(message.content)
        detected_emotion = self._detect_emotion(message.content)
        
        if detected_emotion in ['stressed', 'frustrated', 'uncertain']:
            return min(emotion_intensity + 0.3, 1.0)
        
        return emotion_intensity * 0.5
    
    def _provide_emotional_support(self, emotional_assessment: Dict[str, Any]) -> str:
        support_messages = {
            'frustrated': "I understand this can be frustrating. Let's break it down together.",
            'stressed': "Take a moment. We'll work through this step by step.",
            'uncertain': "It's okay to feel uncertain. That's where growth begins.",
            'neutral': "I'm here to support you in this journey."
        }
        
        return support_messages.get(emotional_assessment['detected_emotion'], support_messages['neutral'])
    
    def _generate_action_items(self, reasoning_result: Dict[str, Any], 
                              context: Dict[str, Any]) -> List[str]:
        return ["Specific action item based on analysis"]
    
    def _suggest_next_steps(self, reasoning_result: Dict[str, Any], 
                          context: Dict[str, Any]) -> List[str]:
        return ["Suggested next step"]
    
    def _integrate_subagent_insights(self, subagent_input: Dict[str, Any]) -> Dict[str, Any]:
        integrated = {}
        for expertise, response in subagent_input.items():
            integrated[expertise] = response
        return integrated