from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass, field, asdict
import json
import os


@dataclass
class SkillProfile:
    skill_name: str
    current_level: float  # 0.0 to 1.0
    target_level: float
    progress_rate: float  # per week
    last_assessed: datetime
    learning_resources: List[str] = field(default_factory=list)
    completed_milestones: List[str] = field(default_factory=list)
    
    def update_level(self, new_level: float):
        self.progress_rate = (new_level - self.current_level) / max((datetime.now() - self.last_assessed).days / 7, 1)
        self.current_level = min(max(new_level, 0.0), 1.0)
        self.last_assessed = datetime.now()
    
    def add_milestone(self, milestone: str):
        if milestone not in self.completed_milestones:
            self.completed_milestones.append(milestone)
            self.update_level(self.current_level + 0.05)  # Boost for milestone completion


@dataclass
class Goal:
    goal_id: str
    title: str
    description: str
    category: str  # coding, business, psychology, mindset, content
    priority: int  # 1-5, 1 being highest
    status: str  # active, paused, completed, abandoned
    created_date: datetime
    target_date: Optional[datetime]
    progress: float  # 0.0 to 1.0
    milestones: List[Dict[str, Any]] = field(default_factory=list)
    related_skills: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    
    def update_progress(self, new_progress: float):
        self.progress = min(max(new_progress, 0.0), 1.0)
        if self.progress >= 1.0:
            self.status = 'completed'
    
    def add_milestone(self, milestone: str, completed: bool = False):
        self.milestones.append({
            'description': milestone,
            'completed': completed,
            'date_added': datetime.now(),
            'date_completed': datetime.now() if completed else None
        })


class UserProfile:
    def __init__(self, user_id: str = "main_user"):
        self.user_id = user_id
        self.created_at = datetime.now()
        self.last_updated = datetime.now()
        
        # Personal Information
        self.personal_info = {
            'name': '',
            'current_role': '',
            'aspirations': [],
            'values': [],
            'strengths': [],
            'weaknesses': [],
            'learning_style': 'visual'  # visual, auditory, kinesthetic, reading
        }
        
        # Skill Profiles
        self.skills: Dict[str, SkillProfile] = self._initialize_skills()
        
        # Goals
        self.goals: Dict[str, Goal] = {}
        self.goal_history: List[Goal] = []
        
        # Learning Progress
        self.learning_progress = {
            'total_hours_invested': 0,
            'current_streak': 0,
            'longest_streak': 0,
            'last_learning_date': None,
            'preferred_learning_times': [],
            'completed_courses': [],
            'current_courses': []
        }
        
        # Behavioral Patterns
        self.behavioral_patterns = {
            'personality_traits': {},
            'decision_making_style': '',
            'stress_responses': [],
            'motivation_triggers': [],
            'procrastination_patterns': [],
            'peak_performance_conditions': []
        }
        
        # Interaction History
        self.interaction_history = {
            'total_interactions': 0,
            'topics_discussed': {},
            'emotional_states': [],
            'feedback_received': [],
            'advice_implemented': []
        }
        
        # Business Profile
        self.business_profile = {
            'youtube_channels': [],
            'revenue_streams': {},
            'audience_size': 0,
            'content_categories': [],
            'monetization_status': 'not_started',
            'business_goals': []
        }
        
        # Mental/Emotional State
        self.mental_state = {
            'current_mood': 'neutral',
            'stress_level': 0.5,  # 0.0 to 1.0
            'confidence_level': 0.5,
            'motivation_level': 0.7,
            'resilience_score': 0.5,
            'emotional_intelligence_score': 0.5
        }
        
        # Preferences
        self.preferences = {
            'communication_style': 'direct',
            'feedback_preference': 'constructive',
            'challenge_level': 'progressive',
            'reminder_frequency': 'daily',
            'preferred_content_format': 'mixed'
        }
        
    def _initialize_skills(self) -> Dict[str, SkillProfile]:
        skill_categories = {
            'coding': ['python', 'javascript', 'css', 'html', 'sql', 'nextjs'],
            'psychology': ['behavioral_analysis', 'body_language', 'negotiation', 'emotional_intelligence'],
            'business': ['marketing', 'finance', 'networking', 'content_creation', 'monetization'],
            'mindset': ['stoicism', 'discipline', 'emotional_regulation', 'habit_formation'],
            'content': ['storytelling', 'video_editing', 'youtube_optimization', 'audience_engagement']
        }
        
        skills = {}
        for category, skill_list in skill_categories.items():
            for skill in skill_list:
                skills[skill] = SkillProfile(
                    skill_name=skill,
                    current_level=0.1,  # Starting level
                    target_level=0.9,   # Target mastery
                    progress_rate=0.0,
                    last_assessed=datetime.now()
                )
        
        return skills
    
    def add_goal(self, title: str, description: str, category: str, 
                 priority: int = 3, target_date: Optional[datetime] = None) -> Goal:
        goal_id = f"goal_{len(self.goals) + 1}_{datetime.now().timestamp()}"
        goal = Goal(
            goal_id=goal_id,
            title=title,
            description=description,
            category=category,
            priority=priority,
            status='active',
            created_date=datetime.now(),
            target_date=target_date,
            progress=0.0
        )
        
        self.goals[goal_id] = goal
        self.last_updated = datetime.now()
        return goal
    
    def update_skill(self, skill_name: str, new_level: float, resources: List[str] = None):
        if skill_name in self.skills:
            self.skills[skill_name].update_level(new_level)
            if resources:
                self.skills[skill_name].learning_resources.extend(resources)
            self.last_updated = datetime.now()
    
    def record_interaction(self, topic: str, emotional_state: str, advice_given: str):
        self.interaction_history['total_interactions'] += 1
        
        if topic not in self.interaction_history['topics_discussed']:
            self.interaction_history['topics_discussed'][topic] = 0
        self.interaction_history['topics_discussed'][topic] += 1
        
        self.interaction_history['emotional_states'].append({
            'state': emotional_state,
            'timestamp': datetime.now()
        })
        
        self.last_updated = datetime.now()
    
    def update_mental_state(self, updates: Dict[str, float]):
        for key, value in updates.items():
            if key in self.mental_state:
                self.mental_state[key] = min(max(value, 0.0), 1.0)
        self.last_updated = datetime.now()
    
    def add_learning_session(self, duration_hours: float, topics: List[str]):
        self.learning_progress['total_hours_invested'] += duration_hours
        
        today = datetime.now().date()
        if self.learning_progress['last_learning_date']:
            last_date = self.learning_progress['last_learning_date']
            if isinstance(last_date, str):
                last_date = datetime.fromisoformat(last_date).date()
            
            if (today - last_date).days == 1:
                self.learning_progress['current_streak'] += 1
            elif (today - last_date).days > 1:
                self.learning_progress['current_streak'] = 1
        else:
            self.learning_progress['current_streak'] = 1
        
        self.learning_progress['longest_streak'] = max(
            self.learning_progress['longest_streak'],
            self.learning_progress['current_streak']
        )
        
        self.learning_progress['last_learning_date'] = today
        
        current_hour = datetime.now().hour
        if current_hour not in self.learning_progress['preferred_learning_times']:
            self.learning_progress['preferred_learning_times'].append(current_hour)
        
        self.last_updated = datetime.now()
    
    def analyze_progress(self) -> Dict[str, Any]:
        analysis = {
            'skill_progress': {},
            'goal_completion_rate': 0.0,
            'learning_consistency': 0.0,
            'strongest_areas': [],
            'improvement_areas': [],
            'recommendations': []
        }
        
        # Analyze skill progress
        for skill_name, skill in self.skills.items():
            if skill.current_level > 0.1:  # Only include skills with progress
                analysis['skill_progress'][skill_name] = {
                    'level': skill.current_level,
                    'progress_rate': skill.progress_rate,
                    'milestones_completed': len(skill.completed_milestones)
                }
        
        # Calculate goal completion rate
        if self.goals:
            completed_goals = sum(1 for g in self.goals.values() if g.status == 'completed')
            analysis['goal_completion_rate'] = completed_goals / len(self.goals)
        
        # Calculate learning consistency
        if self.learning_progress['longest_streak'] > 0:
            analysis['learning_consistency'] = (
                self.learning_progress['current_streak'] / 
                self.learning_progress['longest_streak']
            )
        
        # Identify strongest areas
        strong_skills = sorted(
            [(s.skill_name, s.current_level) for s in self.skills.values()],
            key=lambda x: x[1],
            reverse=True
        )[:5]
        analysis['strongest_areas'] = [s[0] for s in strong_skills]
        
        # Identify improvement areas
        weak_skills = sorted(
            [(s.skill_name, s.current_level) for s in self.skills.values()],
            key=lambda x: x[1]
        )[:5]
        analysis['improvement_areas'] = [s[0] for s in weak_skills]
        
        # Generate recommendations
        analysis['recommendations'] = self._generate_recommendations(analysis)
        
        return analysis
    
    def _generate_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        recommendations = []
        
        if analysis['learning_consistency'] < 0.5:
            recommendations.append("Focus on building consistent daily learning habits")
        
        if analysis['goal_completion_rate'] < 0.3:
            recommendations.append("Break down large goals into smaller, achievable milestones")
        
        if self.mental_state['stress_level'] > 0.7:
            recommendations.append("Incorporate stress management techniques into daily routine")
        
        if self.mental_state['motivation_level'] < 0.5:
            recommendations.append("Revisit your 'why' and connect with deeper purpose")
        
        for skill in analysis['improvement_areas'][:2]:
            recommendations.append(f"Dedicate focused time to improving {skill}")
        
        return recommendations
    
    def get_personalized_advice(self) -> Dict[str, Any]:
        analysis = self.analyze_progress()
        
        advice = {
            'daily_focus': self._get_daily_focus(),
            'skill_priority': self._get_skill_priority(),
            'mindset_guidance': self._get_mindset_guidance(),
            'next_milestone': self._get_next_milestone(),
            'motivation_boost': self._get_motivation_boost()
        }
        
        return advice
    
    def _get_daily_focus(self) -> str:
        active_goals = [g for g in self.goals.values() if g.status == 'active']
        if active_goals:
            priority_goal = min(active_goals, key=lambda g: g.priority)
            return f"Focus on: {priority_goal.title}"
        return "Set a clear goal for today"
    
    def _get_skill_priority(self) -> str:
        skills_by_progress = sorted(
            self.skills.items(),
            key=lambda x: x[1].current_level
        )
        
        for skill_name, skill in skills_by_progress:
            if skill.current_level < 0.5 and skill.current_level > 0.1:
                return f"Priority skill: Master {skill_name} fundamentals"
        
        return "Continue building on your strongest skills"
    
    def _get_mindset_guidance(self) -> str:
        if self.mental_state['stress_level'] > 0.7:
            return "Practice: Take 3 deep breaths and focus on what you can control"
        elif self.mental_state['confidence_level'] < 0.4:
            return "Remember: Every expert was once a beginner. Trust the process"
        elif self.mental_state['motivation_level'] < 0.5:
            return "Reconnect: Why did you start this journey? Your future self is counting on you"
        else:
            return "Maintain momentum: Consistency beats perfection"
    
    def _get_next_milestone(self) -> str:
        for goal in self.goals.values():
            if goal.status == 'active' and goal.milestones:
                for milestone in goal.milestones:
                    if not milestone['completed']:
                        return f"Next milestone: {milestone['description']}"
        return "Define your next milestone"
    
    def _get_motivation_boost(self) -> str:
        motivational_quotes = [
            "The obstacle is the path",
            "Discipline equals freedom",
            "Progress over perfection",
            "Your only competition is yesterday's you",
            "Small daily improvements compound into remarkable results"
        ]
        
        import random
        return random.choice(motivational_quotes)
    
    def save_profile(self, filepath: str = None):
        if not filepath:
            filepath = f"user_profiles/{self.user_id}_profile.json"
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        profile_data = {
            'user_id': self.user_id,
            'created_at': self.created_at.isoformat(),
            'last_updated': self.last_updated.isoformat(),
            'personal_info': self.personal_info,
            'skills': {k: asdict(v) for k, v in self.skills.items()},
            'goals': {k: asdict(v) for k, v in self.goals.items()},
            'learning_progress': self._serialize_learning_progress(),
            'behavioral_patterns': self.behavioral_patterns,
            'interaction_history': self.interaction_history,
            'business_profile': self.business_profile,
            'mental_state': self.mental_state,
            'preferences': self.preferences
        }
        
        with open(filepath, 'w') as f:
            json.dump(profile_data, f, indent=2, default=str)
    
    def _serialize_learning_progress(self) -> Dict:
        progress = self.learning_progress.copy()
        if progress['last_learning_date']:
            progress['last_learning_date'] = progress['last_learning_date'].isoformat()
        return progress
    
    @classmethod
    def load_profile(cls, filepath: str) -> 'UserProfile':
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        profile = cls(data['user_id'])
        profile.created_at = datetime.fromisoformat(data['created_at'])
        profile.last_updated = datetime.fromisoformat(data['last_updated'])
        profile.personal_info = data['personal_info']
        profile.behavioral_patterns = data['behavioral_patterns']
        profile.interaction_history = data['interaction_history']
        profile.business_profile = data['business_profile']
        profile.mental_state = data['mental_state']
        profile.preferences = data['preferences']
        
        # Reconstruct complex objects
        # Skills, goals, etc. would need proper deserialization
        
        return profile