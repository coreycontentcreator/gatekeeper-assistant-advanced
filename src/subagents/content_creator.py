from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import re

from ..core.base_agent import BaseAgent, AgentMessage, MessageType, EmotionalState


class ContentCreatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="content_creator",
            agent_type="ContentCreator",
            capabilities=[
                "content_strategy",
                "youtube_optimization",
                "storytelling",
                "script_writing",
                "thumbnail_design_guidance",
                "audience_engagement",
                "viral_content_analysis",
                "documentary_production"
            ]
        )
        
        self.content_frameworks = {
            'documentary_structure': {
                'opening': ['hook', 'question', 'preview'],
                'act_1': ['background', 'context', 'stakes'],
                'act_2': ['investigation', 'revelations', 'complications'],
                'act_3': ['climax', 'resolution', 'implications'],
                'closing': ['summary', 'call_to_action', 'next_episode']
            },
            'youtube_optimization': {
                'title_formulas': self._initialize_title_formulas(),
                'thumbnail_principles': self._initialize_thumbnail_principles(),
                'retention_tactics': self._initialize_retention_tactics(),
                'engagement_triggers': self._initialize_engagement_triggers()
            },
            'storytelling_elements': {
                'narrative_arcs': ['heros_journey', 'three_act', 'kishōtenketsu', 'in_medias_res'],
                'emotional_hooks': ['curiosity', 'fear', 'hope', 'surprise', 'empathy'],
                'pacing_techniques': ['tension_release', 'cliffhangers', 'reveals', 'parallels']
            },
            'content_types': {
                'truth_revealing_documentary': self._initialize_documentary_format(),
                'analytical_breakdown': self._initialize_analysis_format(),
                'investigative_expose': self._initialize_investigation_format(),
                'educational_deep_dive': self._initialize_education_format()
            }
        }
        
        self.audience_psychology = self._initialize_audience_psychology()
        self.viral_patterns = self._initialize_viral_patterns()
        
    def _initialize_title_formulas(self) -> List[Dict[str, str]]:
        return [
            {
                'formula': 'The [Shocking/Hidden] Truth About [Topic]',
                'psychology': 'Curiosity gap + revelation promise',
                'example': 'The Hidden Truth About Modern Banking'
            },
            {
                'formula': 'How [Entity] [Secretly/Actually] [Action]',
                'psychology': 'Behind-the-scenes revelation',
                'example': 'How Big Tech Actually Controls Your Mind'
            },
            {
                'formula': '[Number] [Adjective] [Things] They Don\'t Want You to Know',
                'psychology': 'Forbidden knowledge + listicle',
                'example': '7 Financial Secrets They Don\'t Want You to Know'
            },
            {
                'formula': 'Why [Common Belief] is [Completely Wrong/A Lie]',
                'psychology': 'Contrarian view + belief challenge',
                'example': 'Why Everything You Know About Success is Wrong'
            },
            {
                'formula': 'The [Time Period] That Changed Everything',
                'psychology': 'Historical significance + transformation',
                'example': 'The 48 Hours That Changed the Economy Forever'
            }
        ]
    
    def _initialize_thumbnail_principles(self) -> Dict[str, List[str]]:
        return {
            'visual_elements': [
                'High contrast colors',
                'Clear focal point',
                'Emotional facial expressions',
                'Intriguing visual mystery',
                'Bold, readable text overlay'
            ],
            'psychological_triggers': [
                'Pattern interruption',
                'Faces showing strong emotion',
                'Before/after contrast',
                'Visual contradiction',
                'Implied story'
            ],
            'technical_requirements': [
                '1280x720 resolution minimum',
                'Works at small size',
                'Consistent branding elements',
                'A/B test variations',
                'Mobile-first design'
            ]
        }
    
    def _initialize_retention_tactics(self) -> List[Dict[str, Any]]:
        return [
            {
                'tactic': 'Hook Stacking',
                'description': 'Multiple hooks in first 30 seconds',
                'implementation': 'Question > Preview > Promise > Tease',
                'retention_impact': 'Very High'
            },
            {
                'tactic': 'Pattern Interruption',
                'description': 'Break expectations every 30-60 seconds',
                'implementation': 'Visual changes, music shifts, pace variation',
                'retention_impact': 'High'
            },
            {
                'tactic': 'Open Loops',
                'description': 'Start stories without finishing immediately',
                'implementation': 'Tease resolution, delay payoff strategically',
                'retention_impact': 'Very High'
            },
            {
                'tactic': 'Progressive Disclosure',
                'description': 'Reveal information in layers',
                'implementation': 'Build complexity gradually',
                'retention_impact': 'High'
            }
        ]
    
    def _initialize_engagement_triggers(self) -> List[Dict[str, str]]:
        return [
            {
                'trigger': 'Controversial Statement',
                'purpose': 'Spark discussion',
                'example': 'This might be unpopular, but...'
            },
            {
                'trigger': 'Direct Question',
                'purpose': 'Encourage comments',
                'example': 'What would you do in this situation?'
            },
            {
                'trigger': 'Poll/Choice',
                'purpose': 'Easy engagement',
                'example': 'Team A or Team B? Let me know below'
            },
            {
                'trigger': 'Personal Story Request',
                'purpose': 'Build community',
                'example': 'Share your experience with this...'
            }
        ]
    
    def _initialize_documentary_format(self) -> Dict[str, Any]:
        return {
            'structure': {
                'duration': '15-25 minutes',
                'segments': ['cold_open', 'introduction', 'investigation', 'revelations', 'implications', 'conclusion'],
                'pacing': 'deliberate_with_acceleration'
            },
            'production_elements': {
                'visuals': ['archival_footage', 'custom_graphics', 'data_visualization', 'dramatic_recreations'],
                'audio': ['narration', 'music_score', 'sound_effects', 'interview_clips'],
                'editing': ['j_cuts', 'l_cuts', 'montage', 'parallel_editing']
            },
            'narrative_techniques': {
                'perspective': 'investigative_journalist',
                'tone': 'serious_but_accessible',
                'evidence_presentation': 'layered_revelation'
            }
        }
    
    def _initialize_analysis_format(self) -> Dict[str, Any]:
        return {
            'structure': {
                'duration': '10-15 minutes',
                'segments': ['thesis', 'evidence', 'counter_arguments', 'synthesis', 'conclusion'],
                'pacing': 'methodical'
            },
            'presentation_style': {
                'visuals': 'data_heavy',
                'narration': 'authoritative',
                'evidence': 'citation_heavy'
            }
        }
    
    def _initialize_investigation_format(self) -> Dict[str, Any]:
        return {
            'structure': {
                'duration': '20-30 minutes',
                'segments': ['mystery_setup', 'investigation_process', 'discoveries', 'confrontation', 'resolution'],
                'pacing': 'building_tension'
            },
            'techniques': {
                'research_display': 'show_the_process',
                'evidence_reveal': 'dramatic_timing',
                'credibility': 'multiple_sources'
            }
        }
    
    def _initialize_education_format(self) -> Dict[str, Any]:
        return {
            'structure': {
                'duration': '8-12 minutes',
                'segments': ['problem_statement', 'explanation', 'examples', 'application', 'summary'],
                'pacing': 'steady'
            },
            'teaching_methods': {
                'explanation_style': 'eli5_to_advanced',
                'visual_aids': 'animations_and_diagrams',
                'engagement': 'interactive_elements'
            }
        }
    
    def _initialize_audience_psychology(self) -> Dict[str, Any]:
        return {
            'truth_seekers': {
                'motivations': ['understanding', 'validation', 'knowledge'],
                'content_preferences': ['deep_dives', 'evidence_based', 'contrarian'],
                'engagement_style': 'thoughtful_discussion'
            },
            'self_improvers': {
                'motivations': ['growth', 'success', 'transformation'],
                'content_preferences': ['actionable', 'inspiring', 'practical'],
                'engagement_style': 'implementation_focused'
            },
            'critical_thinkers': {
                'motivations': ['analysis', 'debate', 'understanding'],
                'content_preferences': ['nuanced', 'multi_perspective', 'challenging'],
                'engagement_style': 'intellectual_discourse'
            }
        }
    
    def _initialize_viral_patterns(self) -> Dict[str, List[str]]:
        return {
            'viral_elements': [
                'Emotional_intensity',
                'Unexpected_revelation',
                'Identity_validation',
                'Practical_value',
                'Social_currency'
            ],
            'sharing_triggers': [
                'Makes_sharer_look_smart',
                'Confirms_beliefs',
                'Surprises_expectations',
                'Provides_conversation_starter',
                'Offers_unique_perspective'
            ]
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
        
        response_content = await self._provide_content_creation_expertise(query, context, expertise_needed)
        
        return await self.send_message(
            receiver=message.sender,
            content=response_content,
            message_type=MessageType.RESPONSE,
            emotional_context=EmotionalState.ENCOURAGING
        )
    
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        analyzed_context = {
            'content_goals': self._identify_content_goals(context),
            'target_audience': self._analyze_target_audience(context),
            'channel_stage': self._assess_channel_stage(context),
            'content_opportunities': self._identify_content_opportunities(context)
        }
        
        return analyzed_context
    
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        response_type = self._determine_content_response_type(query)
        
        if response_type == 'script':
            return await self._provide_script_guidance(query, context)
        elif response_type == 'strategy':
            return await self._provide_content_strategy(query, context)
        elif response_type == 'optimization':
            return await self._provide_optimization_advice(query, context)
        elif response_type == 'storytelling':
            return await self._provide_storytelling_guidance(query, context)
        else:
            return await self._provide_general_content_advice(query, context)
    
    async def _provide_content_creation_expertise(self, query: str, context: Dict[str, Any],
                                                 expertise_needed: str) -> Dict[str, Any]:
        creation_response = {
            'strategy': '',
            'content_ideas': [],
            'optimization_tips': [],
            'script_outline': {},
            'production_notes': [],
            'engagement_tactics': [],
            'resources': []
        }
        
        if 'script' in query.lower() or 'write' in query.lower():
            creation_response['script_outline'] = await self._create_script_outline(query, context)
            creation_response['production_notes'] = self._generate_production_notes(query)
        elif 'youtube' in query.lower() or 'video' in query.lower():
            creation_response['strategy'] = await self._create_youtube_strategy(query, context)
            creation_response['optimization_tips'] = self._provide_youtube_optimization()
        elif 'story' in query.lower() or 'narrative' in query.lower():
            creation_response['strategy'] = await self._create_storytelling_strategy(query, context)
        elif 'idea' in query.lower() or 'topic' in query.lower():
            creation_response['content_ideas'] = await self._generate_content_ideas(query, context)
        
        creation_response['engagement_tactics'] = self._recommend_engagement_tactics(query)
        creation_response['resources'] = self._gather_content_resources(query)
        
        return creation_response
    
    def _determine_content_response_type(self, query: str) -> str:
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['script', 'write', 'outline']):
            return 'script'
        elif any(word in query_lower for word in ['strategy', 'plan', 'approach']):
            return 'strategy'
        elif any(word in query_lower for word in ['optimize', 'improve', 'better']):
            return 'optimization'
        elif any(word in query_lower for word in ['story', 'narrative', 'plot']):
            return 'storytelling'
        else:
            return 'general'
    
    async def _create_script_outline(self, query: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'title': 'The Hidden Truth: [Topic]',
            'duration': '15 minutes',
            'structure': {
                'hook': {
                    'duration': '0:00-0:15',
                    'content': 'Provocative question or shocking statement',
                    'example': 'What if everything you believed about [topic] was carefully constructed lie?'
                },
                'introduction': {
                    'duration': '0:15-1:00',
                    'content': 'Set context, preview revelations',
                    'example': 'Today we uncover the evidence they don\'t want you to see...'
                },
                'act_1': {
                    'duration': '1:00-5:00',
                    'content': 'Background and accepted narrative',
                    'beats': ['Common belief', 'How it started', 'Why people believe it']
                },
                'act_2': {
                    'duration': '5:00-10:00',
                    'content': 'Investigation and evidence',
                    'beats': ['First contradiction', 'Deeper investigation', 'Shocking discovery']
                },
                'act_3': {
                    'duration': '10:00-13:00',
                    'content': 'Revelations and implications',
                    'beats': ['The real truth', 'Who benefits', 'What it means']
                },
                'conclusion': {
                    'duration': '13:00-15:00',
                    'content': 'Summary and call to action',
                    'beats': ['Recap key points', 'What you can do', 'Next episode tease']
                }
            },
            'production_elements': {
                'b_roll_needs': ['Evidence screenshots', 'Historical footage', 'Data visualizations'],
                'music_cues': ['Mysterious intro', 'Building tension', 'Revelation moment', 'Hopeful ending'],
                'graphics': ['Title cards', 'Evidence highlights', 'Timeline', 'Summary points']
            }
        }
    
    def _generate_production_notes(self, query: str) -> List[str]:
        return [
            "Open with strongest hook - test multiple versions",
            "Use pattern interrupts every 60 seconds",
            "Include 3-5 open loops throughout",
            "End with clear CTA and next video tease",
            "Optimize for 50%+ retention",
            "Include chapter markers for navigation"
        ]
    
    async def _create_youtube_strategy(self, query: str, context: Dict[str, Any]) -> str:
        return """YouTube Content Strategy:

1. Content Pillars (70-20-10 Rule):
   - 70%: Core content (documentaries, deep dives)
   - 20%: Experimental (new formats, topics)
   - 10%: Community focused (Q&A, behind scenes)

2. Upload Schedule:
   - Main videos: 2x per week (Tuesday, Friday)
   - Shorts: Daily for growth
   - Community posts: 3x per week

3. Optimization Focus:
   - CTR: Target 10%+ (thumbnail/title testing)
   - Retention: Aim for 50%+ average
   - Session time: Create bingeable series

4. Growth Tactics:
   - Collaborate monthly
   - Trending topic angles
   - Series for binge potential
   - Community engagement priority"""
    
    def _provide_youtube_optimization(self) -> List[Dict[str, str]]:
        return [
            {
                'area': 'Titles',
                'tip': 'Use curiosity gap + SEO keywords',
                'example': 'Include power words and numbers'
            },
            {
                'area': 'Thumbnails',
                'tip': 'Test 3-4 variations per video',
                'example': 'Different emotions, colors, text'
            },
            {
                'area': 'Descriptions',
                'tip': 'Front-load keywords, add timestamps',
                'example': 'First 125 characters are crucial'
            },
            {
                'area': 'Tags',
                'tip': 'Mix broad and specific, 10-15 tags',
                'example': 'Include misspellings and variations'
            }
        ]
    
    async def _create_storytelling_strategy(self, query: str, context: Dict[str, Any]) -> str:
        return """Storytelling Framework:

1. Narrative Structure:
   - Start in the middle of action
   - Build tension through reveals
   - Use parallel storylines
   - End with transformation

2. Emotional Journey:
   - Curiosity → Surprise → Understanding → Action
   - Create empathy with characters
   - Use contrast for impact

3. Documentary Techniques:
   - Show, don't just tell
   - Use real voices/testimonies
   - Layer evidence gradually
   - Leave some questions open

4. Pacing Strategy:
   - Fast hook, slow build, fast climax
   - Vary rhythm to maintain interest
   - Use music to guide emotion"""
    
    async def _generate_content_ideas(self, query: str, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [
            {
                'title': 'The Algorithm Behind Your Thoughts',
                'angle': 'How social media rewires your brain',
                'hook': 'You make 35,000 decisions daily. How many are really yours?',
                'potential': 'Very High'
            },
            {
                'title': 'The $50 Trillion Wealth Transfer Nobody Talks About',
                'angle': 'Hidden economic shift happening now',
                'hook': 'The largest wealth transfer in history is happening right now',
                'potential': 'High'
            },
            {
                'title': 'Why Successful People Are Secretly Miserable',
                'angle': 'The dark side of achievement culture',
                'hook': 'They have everything, except the one thing that matters',
                'potential': 'Very High'
            },
            {
                'title': 'The Crime That Changed Internet Forever',
                'angle': 'Unknown story behind online privacy',
                'hook': 'One hack in 2008 created the internet you use today',
                'potential': 'High'
            }
        ]
    
    def _recommend_engagement_tactics(self, query: str) -> List[Dict[str, str]]:
        return [
            {
                'tactic': 'Strategic Questions',
                'when': 'Every 3-4 minutes',
                'example': 'But what would you have done?'
            },
            {
                'tactic': 'Community Challenges',
                'when': 'End of video',
                'example': 'Try this for a week and report back'
            },
            {
                'tactic': 'Pinned Comment Strategy',
                'when': 'Immediately after upload',
                'example': 'Add context or bonus information'
            }
        ]
    
    def _gather_content_resources(self, query: str) -> List[Dict[str, str]]:
        return [
            {'type': 'tool', 'name': 'VidIQ/TubeBuddy', 'purpose': 'Keyword research and optimization'},
            {'type': 'resource', 'name': 'Pexels/Unsplash', 'purpose': 'Free stock footage'},
            {'type': 'music', 'name': 'Epidemic Sound', 'purpose': 'Copyright-free music'},
            {'type': 'graphics', 'name': 'Canva', 'purpose': 'Thumbnail and graphic design'}
        ]
    
    async def _provide_script_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Script Writing Principles:
- Hook within 5 seconds
- Preview the payoff early
- Use conversational tone
- Include pattern interrupts
- End with clear next action"""
    
    async def _provide_content_strategy(self, query: str, context: Dict[str, Any]) -> str:
        return """Content Strategy Essentials:
- Define clear content pillars
- Maintain consistent schedule
- Optimize for audience retention
- Build series for binge potential
- Engage actively with community"""
    
    async def _provide_optimization_advice(self, query: str, context: Dict[str, Any]) -> str:
        return """Optimization Priorities:
- A/B test everything
- Focus on CTR and retention
- Use analytics to guide decisions
- Optimize for suggested videos
- Build session time through playlists"""
    
    async def _provide_storytelling_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return """Storytelling Mastery:
- Start with emotion, add facts
- Create curiosity gaps
- Use the power of three
- Show transformation
- Leave them wanting more"""
    
    async def _provide_general_content_advice(self, query: str, context: Dict[str, Any]) -> str:
        return """Content Creation Excellence:
- Value density is key
- Authenticity beats perfection
- Consistency builds trust
- Engage genuinely with audience
- Always be testing and learning"""
    
    def _identify_content_goals(self, context: Dict[str, Any]) -> List[str]:
        return ['educate', 'reveal_truth', 'build_community', 'generate_revenue']
    
    def _analyze_target_audience(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'demographics': {'age': '25-45', 'interests': 'knowledge_seekers'},
            'psychographics': {'values': 'truth_authenticity_growth'},
            'behavior': {'viewing_habits': 'long_form_preferred'}
        }
    
    def _assess_channel_stage(self, context: Dict[str, Any]) -> str:
        return 'startup'  # or 'growth', 'established', 'scaling'
    
    def _identify_content_opportunities(self, context: Dict[str, Any]) -> List[str]:
        return ['trending_topics', 'underserved_niches', 'controversial_angles', 'educational_gaps']
    
    async def create_content_calendar(self, topics: List[str], frequency: str) -> Dict[str, Any]:
        return {
            'monthly_themes': self._assign_monthly_themes(topics),
            'weekly_schedule': self._create_weekly_schedule(frequency),
            'content_batching': self._plan_content_batching(),
            'special_events': self._identify_special_events(),
            'backup_content': self._plan_backup_content()
        }
    
    def _assign_monthly_themes(self, topics: List[str]) -> Dict[int, str]:
        return {
            1: 'Financial Revelations',
            2: 'Psychology Deep Dives',
            3: 'Technology Impacts',
            4: 'Cultural Shifts'
        }
    
    def _create_weekly_schedule(self, frequency: str) -> Dict[str, str]:
        return {
            'Monday': 'Community post',
            'Tuesday': 'Main video',
            'Wednesday': 'Short',
            'Thursday': 'Community engagement',
            'Friday': 'Second video',
            'Saturday': 'Short',
            'Sunday': 'Planning/rest'
        }
    
    def _plan_content_batching(self) -> Dict[str, str]:
        return {
            'research': 'Monday-Tuesday',
            'writing': 'Wednesday',
            'filming': 'Thursday',
            'editing': 'Friday-Saturday',
            'optimization': 'Sunday'
        }
    
    def _identify_special_events(self) -> List[Dict[str, str]]:
        return [
            {'event': 'Channel anniversary', 'content': 'Special documentary'},
            {'event': 'Milestone celebration', 'content': 'Community Q&A'},
            {'event': 'Trending topic', 'content': 'Rapid response video'}
        ]
    
    def _plan_backup_content(self) -> List[str]:
        return [
            'Evergreen educational video',
            'Compilation of best moments',
            'Behind the scenes content',
            'Community response video'
        ]