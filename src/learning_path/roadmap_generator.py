from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime, timedelta
from enum import Enum
import json
from dataclasses import dataclass, field


class DifficultyLevel(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class LearningStyle(Enum):
    VISUAL = "visual"
    AUDITORY = "auditory"
    KINESTHETIC = "kinesthetic"
    READING = "reading"


@dataclass
class LearningResource:
    title: str
    type: str  # book, video, course, practice, project
    url: Optional[str] = None
    duration_hours: float = 0
    difficulty: DifficultyLevel = DifficultyLevel.BEGINNER
    prerequisites: List[str] = field(default_factory=list)
    learning_outcomes: List[str] = field(default_factory=list)
    cost: float = 0.0
    rating: float = 0.0
    
    def matches_style(self, style: LearningStyle) -> bool:
        style_mapping = {
            LearningStyle.VISUAL: ['video', 'infographic', 'diagram', 'tutorial'],
            LearningStyle.AUDITORY: ['podcast', 'audiobook', 'lecture', 'discussion'],
            LearningStyle.KINESTHETIC: ['practice', 'project', 'lab', 'hands_on'],
            LearningStyle.READING: ['book', 'article', 'documentation', 'guide']
        }
        return any(keyword in self.type.lower() for keyword in style_mapping.get(style, []))


@dataclass
class Milestone:
    id: str
    title: str
    description: str
    skill_requirements: Dict[str, float]  # skill_name: required_level
    estimated_hours: float
    resources: List[LearningResource] = field(default_factory=list)
    assessment_criteria: List[str] = field(default_factory=list)
    completion_reward: str = ""
    dependencies: List[str] = field(default_factory=list)
    
    def is_achievable(self, current_skills: Dict[str, float]) -> bool:
        for skill, required_level in self.skill_requirements.items():
            if current_skills.get(skill, 0.0) < required_level:
                return False
        return True


@dataclass
class LearningPath:
    path_id: str
    title: str
    description: str
    category: str
    target_skills: Dict[str, float]
    milestones: List[Milestone] = field(default_factory=list)
    total_duration_weeks: int = 0
    difficulty_progression: List[DifficultyLevel] = field(default_factory=list)
    
    def calculate_duration(self) -> int:
        total_hours = sum(m.estimated_hours for m in self.milestones)
        return max(int(total_hours / 10), 1)  # Assuming 10 hours per week


class RoadmapGenerator:
    def __init__(self):
        self.skill_taxonomy = self._initialize_skill_taxonomy()
        self.learning_resources = self._initialize_learning_resources()
        self.path_templates = self._initialize_path_templates()
        self.dependency_graph = self._build_dependency_graph()
        
    def _initialize_skill_taxonomy(self) -> Dict[str, Dict[str, Any]]:
        return {
            'programming': {
                'python': {
                    'prerequisites': [],
                    'fundamentals': ['variables', 'control_flow', 'functions', 'data_structures'],
                    'intermediate': ['oop', 'modules', 'error_handling', 'file_io'],
                    'advanced': ['decorators', 'generators', 'metaclasses', 'async_programming'],
                    'specializations': ['web_development', 'data_science', 'automation', 'ai_ml']
                },
                'javascript': {
                    'prerequisites': ['html', 'css'],
                    'fundamentals': ['variables', 'functions', 'dom_manipulation', 'events'],
                    'intermediate': ['promises', 'async_await', 'es6_features', 'modules'],
                    'advanced': ['frameworks', 'node_js', 'testing', 'build_tools'],
                    'specializations': ['react', 'vue', 'angular', 'backend_development']
                }
            },
            'psychology': {
                'behavioral_analysis': {
                    'prerequisites': [],
                    'fundamentals': ['observation_skills', 'pattern_recognition', 'basic_psychology'],
                    'intermediate': ['cognitive_biases', 'decision_making', 'motivation_theory'],
                    'advanced': ['personality_assessment', 'predictive_modeling', 'intervention_design'],
                    'specializations': ['criminal_psychology', 'organizational_behavior', 'social_psychology']
                }
            },
            'business': {
                'youtube_business': {
                    'prerequisites': ['basic_video_editing'],
                    'fundamentals': ['content_planning', 'audience_research', 'basic_seo'],
                    'intermediate': ['monetization', 'analytics', 'community_building'],
                    'advanced': ['brand_partnerships', 'scaling', 'team_building'],
                    'specializations': ['documentary_creation', 'educational_content', 'entertainment']
                }
            },
            'mindset': {
                'stoicism': {
                    'prerequisites': [],
                    'fundamentals': ['dichotomy_of_control', 'four_virtues', 'daily_practices'],
                    'intermediate': ['negative_visualization', 'obstacle_perception', 'memento_mori'],
                    'advanced': ['philosophical_reasoning', 'teaching_others', 'life_integration'],
                    'specializations': ['leadership', 'crisis_management', 'decision_making']
                }
            }
        }
    
    def _initialize_learning_resources(self) -> Dict[str, List[LearningResource]]:
        return {
            'python': [
                LearningResource(
                    title="Python Crash Course",
                    type="book",
                    duration_hours=30,
                    difficulty=DifficultyLevel.BEGINNER,
                    learning_outcomes=["Basic syntax", "Control structures", "Functions", "Basic OOP"]
                ),
                LearningResource(
                    title="Automate the Boring Stuff",
                    type="book",
                    duration_hours=25,
                    difficulty=DifficultyLevel.BEGINNER,
                    learning_outcomes=["Practical automation", "File handling", "Web scraping"]
                ),
                LearningResource(
                    title="Build a Web Scraper",
                    type="project",
                    duration_hours=15,
                    difficulty=DifficultyLevel.INTERMEDIATE,
                    prerequisites=["python_basics"],
                    learning_outcomes=["HTTP requests", "BeautifulSoup", "Data extraction"]
                )
            ],
            'stoicism': [
                LearningResource(
                    title="Meditations by Marcus Aurelius",
                    type="book",
                    duration_hours=8,
                    difficulty=DifficultyLevel.BEGINNER,
                    learning_outcomes=["Stoic principles", "Self-reflection", "Practical wisdom"]
                ),
                LearningResource(
                    title="Daily Stoic Practice",
                    type="practice",
                    duration_hours=1,
                    difficulty=DifficultyLevel.BEGINNER,
                    learning_outcomes=["Morning reflection", "Evening review", "Virtue practice"]
                )
            ]
        }
    
    def _initialize_path_templates(self) -> Dict[str, LearningPath]:
        return {
            'full_stack_developer': LearningPath(
                path_id="fullstack_dev",
                title="Full Stack Developer Journey",
                description="Comprehensive path to becoming a full-stack developer",
                category="programming",
                target_skills={
                    'html': 0.9,
                    'css': 0.8,
                    'javascript': 0.9,
                    'python': 0.8,
                    'sql': 0.7,
                    'nextjs': 0.7
                }
            ),
            'youtube_entrepreneur': LearningPath(
                path_id="youtube_entrepreneur",
                title="YouTube Content Empire Builder",
                description="Build and monetize successful YouTube channels",
                category="business",
                target_skills={
                    'content_creation': 0.9,
                    'video_editing': 0.8,
                    'youtube_optimization': 0.9,
                    'marketing': 0.8,
                    'audience_engagement': 0.8
                }
            ),
            'stoic_practitioner': LearningPath(
                path_id="stoic_master",
                title="Stoic Mindset Mastery",
                description="Develop unshakeable mental resilience and wisdom",
                category="mindset",
                target_skills={
                    'stoicism': 0.9,
                    'emotional_regulation': 0.8,
                    'discipline': 0.9,
                    'decision_making': 0.8
                }
            )
        }
    
    def _build_dependency_graph(self) -> Dict[str, List[str]]:
        return {
            'javascript': ['html', 'css'],
            'nextjs': ['javascript', 'react'],
            'react': ['javascript'],
            'web_development': ['html', 'css', 'javascript'],
            'youtube_optimization': ['content_creation'],
            'advanced_stoicism': ['stoicism'],
            'leadership': ['emotional_regulation', 'decision_making']
        }
    
    def generate_personalized_roadmap(self, 
                                    user_profile: Dict[str, Any],
                                    goals: List[str],
                                    time_commitment_hours_per_week: int = 10,
                                    learning_style: LearningStyle = LearningStyle.VISUAL) -> Dict[str, Any]:
        
        current_skills = user_profile.get('skills', {})
        learning_preferences = user_profile.get('preferences', {})
        
        roadmap = {
            'personalized_paths': [],
            'skill_development_plan': {},
            'timeline': {},
            'milestones': [],
            'resources': [],
            'assessment_schedule': []
        }
        
        for goal in goals:
            path = self._create_path_for_goal(goal, current_skills, learning_style)
            if path:
                roadmap['personalized_paths'].append(path)
        
        roadmap['skill_development_plan'] = self._create_skill_development_plan(
            current_skills, roadmap['personalized_paths']
        )
        
        roadmap['timeline'] = self._create_timeline(
            roadmap['personalized_paths'], time_commitment_hours_per_week
        )
        
        roadmap['milestones'] = self._extract_all_milestones(roadmap['personalized_paths'])
        roadmap['resources'] = self._gather_all_resources(roadmap['personalized_paths'], learning_style)
        roadmap['assessment_schedule'] = self._create_assessment_schedule(roadmap['milestones'])
        
        return roadmap
    
    def _create_path_for_goal(self, goal: str, current_skills: Dict[str, float], 
                             learning_style: LearningStyle) -> Optional[LearningPath]:
        
        goal_lower = goal.lower()
        
        if 'youtube' in goal_lower or 'content' in goal_lower:
            return self._generate_youtube_path(current_skills, learning_style)
        elif 'coding' in goal_lower or 'programming' in goal_lower:
            return self._generate_programming_path(current_skills, learning_style)
        elif 'mindset' in goal_lower or 'stoic' in goal_lower:
            return self._generate_mindset_path(current_skills, learning_style)
        elif 'psychology' in goal_lower:
            return self._generate_psychology_path(current_skills, learning_style)
        elif 'business' in goal_lower:
            return self._generate_business_path(current_skills, learning_style)
        
        return None
    
    def _generate_youtube_path(self, current_skills: Dict[str, float], 
                              learning_style: LearningStyle) -> LearningPath:
        path = LearningPath(
            path_id="youtube_mastery",
            title="YouTube Success Roadmap",
            description="Master content creation and build profitable YouTube channels",
            category="content_business",
            target_skills={
                'content_creation': 0.9,
                'storytelling': 0.8,
                'video_editing': 0.7,
                'youtube_optimization': 0.9,
                'audience_engagement': 0.8,
                'monetization': 0.8
            }
        )
        
        milestones = [
            Milestone(
                id="foundation",
                title="Content Foundation",
                description="Master the basics of content creation and planning",
                skill_requirements={'content_creation': 0.0},
                estimated_hours=20,
                assessment_criteria=[
                    "Create content calendar for 30 days",
                    "Identify target audience persona",
                    "Define unique value proposition"
                ]
            ),
            Milestone(
                id="first_videos",
                title="First 10 Videos",
                description="Create and publish your first 10 videos",
                skill_requirements={'content_creation': 0.3},
                estimated_hours=40,
                dependencies=["foundation"],
                assessment_criteria=[
                    "Upload 10 videos consistently",
                    "Achieve 30% average retention",
                    "Get 100 total views"
                ]
            ),
            Milestone(
                id="optimization",
                title="Optimization Mastery",
                description="Master SEO, thumbnails, and growth tactics",
                skill_requirements={'youtube_optimization': 0.0},
                estimated_hours=30,
                dependencies=["first_videos"],
                assessment_criteria=[
                    "Achieve 8%+ CTR on thumbnails",
                    "Rank in top 10 for target keywords",
                    "Double subscriber growth rate"
                ]
            ),
            Milestone(
                id="monetization",
                title="Revenue Generation",
                description="Start generating revenue from your content",
                skill_requirements={'monetization': 0.0},
                estimated_hours=25,
                dependencies=["optimization"],
                assessment_criteria=[
                    "Meet YouTube Partner Program requirements",
                    "Secure first brand partnership",
                    "Generate $100+ monthly revenue"
                ]
            )
        ]
        
        path.milestones = milestones
        path.total_duration_weeks = path.calculate_duration()
        
        return path
    
    def _generate_programming_path(self, current_skills: Dict[str, float], 
                                  learning_style: LearningStyle) -> LearningPath:
        path = LearningPath(
            path_id="programming_mastery",
            title="Programming Excellence Journey",
            description="Master programming skills for web development and automation",
            category="programming",
            target_skills={
                'python': 0.8,
                'javascript': 0.8,
                'html': 0.9,
                'css': 0.8,
                'sql': 0.7
            }
        )
        
        milestones = [
            Milestone(
                id="python_basics",
                title="Python Fundamentals",
                description="Master Python syntax and basic programming concepts",
                skill_requirements={'python': 0.0},
                estimated_hours=40,
                assessment_criteria=[
                    "Build a calculator program",
                    "Create a simple text-based game",
                    "Understand OOP principles"
                ]
            ),
            Milestone(
                id="web_basics",
                title="Web Development Foundation",
                description="Learn HTML, CSS, and basic web development",
                skill_requirements={'html': 0.0, 'css': 0.0},
                estimated_hours=35,
                assessment_criteria=[
                    "Build responsive website",
                    "Implement modern CSS features",
                    "Create interactive elements"
                ]
            ),
            Milestone(
                id="javascript_mastery",
                title="JavaScript Proficiency",
                description="Master JavaScript for dynamic web applications",
                skill_requirements={'javascript': 0.0},
                estimated_hours=45,
                dependencies=["web_basics"],
                assessment_criteria=[
                    "Build interactive web application",
                    "Understand async programming",
                    "Create API integrations"
                ]
            ),
            Milestone(
                id="full_project",
                title="Complete Web Application",
                description="Build a full-stack web application",
                skill_requirements={'python': 0.6, 'javascript': 0.6, 'sql': 0.3},
                estimated_hours=60,
                dependencies=["python_basics", "javascript_mastery"],
                assessment_criteria=[
                    "Deploy working web application",
                    "Implement user authentication",
                    "Create database with CRUD operations"
                ]
            )
        ]
        
        path.milestones = milestones
        path.total_duration_weeks = path.calculate_duration()
        
        return path
    
    def _generate_mindset_path(self, current_skills: Dict[str, float], 
                              learning_style: LearningStyle) -> LearningPath:
        path = LearningPath(
            path_id="mindset_mastery",
            title="Stoic Mindset Development",
            description="Develop mental resilience, discipline, and emotional mastery",
            category="mindset",
            target_skills={
                'stoicism': 0.9,
                'emotional_regulation': 0.8,
                'discipline': 0.9,
                'habit_formation': 0.8
            }
        )
        
        milestones = [
            Milestone(
                id="stoic_foundation",
                title="Stoic Principles",
                description="Learn and internalize core Stoic philosophy",
                skill_requirements={'stoicism': 0.0},
                estimated_hours=20,
                assessment_criteria=[
                    "Complete daily reflection practice for 30 days",
                    "Demonstrate understanding of dichotomy of control",
                    "Apply virtue ethics in daily decisions"
                ]
            ),
            Milestone(
                id="emotional_mastery",
                title="Emotional Regulation",
                description="Master your emotional responses and reactions",
                skill_requirements={'emotional_regulation': 0.0},
                estimated_hours=25,
                dependencies=["stoic_foundation"],
                assessment_criteria=[
                    "Maintain calm in 5 challenging situations",
                    "Practice negative visualization weekly",
                    "Complete emotion tracking for 30 days"
                ]
            ),
            Milestone(
                id="discipline_building",
                title="Self-Discipline Mastery",
                description="Build unbreakable self-discipline and willpower",
                skill_requirements={'discipline': 0.0},
                estimated_hours=30,
                dependencies=["emotional_mastery"],
                assessment_criteria=[
                    "Maintain morning routine for 60 days",
                    "Complete challenging physical tasks",
                    "Resist immediate gratification consistently"
                ]
            )
        ]
        
        path.milestones = milestones
        path.total_duration_weeks = path.calculate_duration()
        
        return path
    
    def _generate_psychology_path(self, current_skills: Dict[str, float], 
                                 learning_style: LearningStyle) -> LearningPath:
        path = LearningPath(
            path_id="psychology_mastery",
            title="Human Psychology & Communication",
            description="Master human behavior analysis and communication skills",
            category="psychology",
            target_skills={
                'behavioral_analysis': 0.8,
                'body_language': 0.8,
                'negotiation': 0.7,
                'emotional_intelligence': 0.9
            }
        )
        
        return path
    
    def _generate_business_path(self, current_skills: Dict[str, float], 
                               learning_style: LearningStyle) -> LearningPath:
        path = LearningPath(
            path_id="business_mastery",
            title="Business & Entrepreneurship",
            description="Build business acumen and entrepreneurial skills",
            category="business",
            target_skills={
                'marketing': 0.8,
                'finance': 0.7,
                'networking': 0.8,
                'strategy': 0.8
            }
        )
        
        return path
    
    def _create_skill_development_plan(self, current_skills: Dict[str, float], 
                                      paths: List[LearningPath]) -> Dict[str, Any]:
        plan = {}
        
        for path in paths:
            for skill, target_level in path.target_skills.items():
                current_level = current_skills.get(skill, 0.0)
                if skill not in plan:
                    plan[skill] = {
                        'current_level': current_level,
                        'target_level': target_level,
                        'gap': target_level - current_level,
                        'priority': 'high' if target_level - current_level > 0.5 else 'medium',
                        'estimated_hours': int((target_level - current_level) * 100),
                        'learning_approach': self._recommend_learning_approach(skill)
                    }
        
        return plan
    
    def _recommend_learning_approach(self, skill: str) -> str:
        approaches = {
            'programming': 'hands_on_projects',
            'psychology': 'theory_and_practice',
            'business': 'case_studies_and_implementation',
            'mindset': 'daily_practice_and_reflection',
            'content': 'create_and_iterate'
        }
        
        for category, approach in approaches.items():
            if category in skill.lower():
                return approach
        
        return 'balanced_learning'
    
    def _create_timeline(self, paths: List[LearningPath], 
                        hours_per_week: int) -> Dict[str, Any]:
        timeline = {
            'total_duration_weeks': 0,
            'weekly_schedule': {},
            'milestone_schedule': {},
            'parallel_learning': []
        }
        
        total_hours = sum(
            sum(m.estimated_hours for m in path.milestones)
            for path in paths
        )
        
        timeline['total_duration_weeks'] = max(int(total_hours / hours_per_week), 1)
        
        # Create week-by-week schedule
        current_week = 1
        for path in paths:
            for milestone in path.milestones:
                weeks_needed = max(int(milestone.estimated_hours / hours_per_week), 1)
                
                timeline['milestone_schedule'][milestone.id] = {
                    'start_week': current_week,
                    'end_week': current_week + weeks_needed - 1,
                    'hours_per_week': min(milestone.estimated_hours / weeks_needed, hours_per_week)
                }
                
                current_week += weeks_needed
        
        return timeline
    
    def _extract_all_milestones(self, paths: List[LearningPath]) -> List[Dict[str, Any]]:
        all_milestones = []
        
        for path in paths:
            for milestone in path.milestones:
                all_milestones.append({
                    'id': milestone.id,
                    'title': milestone.title,
                    'description': milestone.description,
                    'path': path.title,
                    'estimated_hours': milestone.estimated_hours,
                    'assessment_criteria': milestone.assessment_criteria,
                    'dependencies': milestone.dependencies
                })
        
        return all_milestones
    
    def _gather_all_resources(self, paths: List[LearningPath], 
                             learning_style: LearningStyle) -> List[LearningResource]:
        all_resources = []
        
        for path in paths:
            for skill in path.target_skills.keys():
                if skill in self.learning_resources:
                    for resource in self.learning_resources[skill]:
                        if resource.matches_style(learning_style):
                            all_resources.append(resource)
        
        # Remove duplicates and sort by difficulty
        unique_resources = list({r.title: r for r in all_resources}.values())
        unique_resources.sort(key=lambda r: r.difficulty.value)
        
        return unique_resources
    
    def _create_assessment_schedule(self, milestones: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        schedule = []
        
        for i, milestone in enumerate(milestones):
            assessment_week = (i + 1) * 4  # Assess every 4 weeks
            schedule.append({
                'week': assessment_week,
                'milestone': milestone['title'],
                'assessment_type': 'practical_demonstration',
                'criteria': milestone['assessment_criteria'],
                'followup_needed': True
            })
        
        return schedule
    
    def adapt_roadmap_based_on_progress(self, roadmap: Dict[str, Any], 
                                       progress_data: Dict[str, Any]) -> Dict[str, Any]:
        adapted_roadmap = roadmap.copy()
        
        # Analyze progress and adjust timeline
        completed_milestones = progress_data.get('completed_milestones', [])
        struggling_areas = progress_data.get('struggling_areas', [])
        accelerated_areas = progress_data.get('accelerated_areas', [])
        
        # Adjust timeline for struggling areas
        for area in struggling_areas:
            for milestone in adapted_roadmap['milestones']:
                if area in milestone['title'].lower():
                    milestone['estimated_hours'] *= 1.5
        
        # Accelerate timeline for areas of strength
        for area in accelerated_areas:
            for milestone in adapted_roadmap['milestones']:
                if area in milestone['title'].lower():
                    milestone['estimated_hours'] *= 0.8
        
        # Add remedial resources for struggling areas
        for area in struggling_areas:
            additional_resources = self._get_remedial_resources(area)
            adapted_roadmap['resources'].extend(additional_resources)
        
        return adapted_roadmap
    
    def _get_remedial_resources(self, area: str) -> List[LearningResource]:
        return [
            LearningResource(
                title=f"Remedial: {area.title()} Fundamentals",
                type="video",
                duration_hours=5,
                difficulty=DifficultyLevel.BEGINNER,
                learning_outcomes=[f"Reinforce {area} basics"]
            )
        ]
    
    def generate_daily_learning_plan(self, roadmap: Dict[str, Any], 
                                   current_week: int) -> Dict[str, Any]:
        daily_plan = {
            'monday': {'focus': '', 'tasks': [], 'resources': []},
            'tuesday': {'focus': '', 'tasks': [], 'resources': []},
            'wednesday': {'focus': '', 'tasks': [], 'resources': []},
            'thursday': {'focus': '', 'tasks': [], 'resources': []},
            'friday': {'focus': '', 'tasks': [], 'resources': []},
            'saturday': {'focus': '', 'tasks': [], 'resources': []},
            'sunday': {'focus': 'Review and Planning', 'tasks': ['Weekly review', 'Next week planning'], 'resources': []}
        }
        
        # Find current milestone
        current_milestone = None
        for milestone in roadmap['milestones']:
            milestone_schedule = roadmap['timeline']['milestone_schedule'].get(milestone['id'])
            if milestone_schedule and milestone_schedule['start_week'] <= current_week <= milestone_schedule['end_week']:
                current_milestone = milestone
                break
        
        if current_milestone:
            days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
            for i, day in enumerate(days):
                daily_plan[day]['focus'] = current_milestone['title']
                daily_plan[day]['tasks'] = [
                    f"Work on {current_milestone['title']} - Day {i+1}",
                    "Practice key concepts",
                    "Document progress"
                ]
        
        return daily_plan