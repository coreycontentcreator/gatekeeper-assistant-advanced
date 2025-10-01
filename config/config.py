"""
Configuration settings for Gatekeeper AI Assistant
Centralized configuration management for the entire system
"""

import os
from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class AgentConfig:
    """Configuration for individual agents"""
    max_response_length: int = 2000
    response_timeout_seconds: int = 30
    emotional_intelligence_threshold: float = 0.8
    reliability_threshold: float = 0.7


@dataclass
class UserConfig:
    """User-specific configuration"""
    default_learning_style: str = "visual"
    session_timeout_minutes: int = 120
    auto_save_interval_minutes: int = 10
    max_interaction_history: int = 1000


@dataclass
class SystemConfig:
    """System-wide configuration"""
    debug_mode: bool = False
    log_level: str = "INFO"
    max_concurrent_agents: int = 10
    data_retention_days: int = 365
    backup_interval_hours: int = 24


@dataclass
class LearningConfig:
    """Learning and roadmap configuration"""
    default_study_hours_per_week: int = 10
    milestone_progress_threshold: float = 0.8
    skill_mastery_threshold: float = 0.9
    roadmap_adaptation_frequency_days: int = 7


@dataclass
class KnowledgeBaseConfig:
    """Knowledge base configuration"""
    max_items_per_search: int = 20
    similarity_threshold: float = 0.7
    auto_backup_enabled: bool = True
    cache_size_mb: int = 100


class Config:
    """Main configuration class"""
    
    def __init__(self):
        self.agent = AgentConfig()
        self.user = UserConfig()
        self.system = SystemConfig()
        self.learning = LearningConfig()
        self.knowledge_base = KnowledgeBaseConfig()
        
        # Load environment variables
        self._load_from_environment()
    
    def _load_from_environment(self):
        """Load configuration from environment variables"""
        
        # System config from environment
        self.system.debug_mode = os.getenv('GATEKEEPER_DEBUG', 'false').lower() == 'true'
        self.system.log_level = os.getenv('GATEKEEPER_LOG_LEVEL', 'INFO')
        
        # User config from environment
        self.user.default_learning_style = os.getenv('GATEKEEPER_LEARNING_STYLE', 'visual')
        
        try:
            self.user.session_timeout_minutes = int(os.getenv('GATEKEEPER_SESSION_TIMEOUT', '120'))
            self.learning.default_study_hours_per_week = int(os.getenv('GATEKEEPER_STUDY_HOURS', '10'))
        except ValueError:
            pass  # Use default values if conversion fails
    
    def get_storage_paths(self) -> Dict[str, str]:
        """Get all storage paths used by the system"""
        return {
            'user_profiles': 'user_profiles',
            'knowledge_base': 'data/knowledge_base',
            'logs': 'logs',
            'backups': 'backups',
            'cache': 'cache',
            'resources': 'resources'
        }
    
    def ensure_directories(self):
        """Create necessary directories"""
        paths = self.get_storage_paths()
        for path in paths.values():
            os.makedirs(path, exist_ok=True)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            'agent': {
                'max_response_length': self.agent.max_response_length,
                'response_timeout_seconds': self.agent.response_timeout_seconds,
                'emotional_intelligence_threshold': self.agent.emotional_intelligence_threshold,
                'reliability_threshold': self.agent.reliability_threshold
            },
            'user': {
                'default_learning_style': self.user.default_learning_style,
                'session_timeout_minutes': self.user.session_timeout_minutes,
                'auto_save_interval_minutes': self.user.auto_save_interval_minutes,
                'max_interaction_history': self.user.max_interaction_history
            },
            'system': {
                'debug_mode': self.system.debug_mode,
                'log_level': self.system.log_level,
                'max_concurrent_agents': self.system.max_concurrent_agents,
                'data_retention_days': self.system.data_retention_days,
                'backup_interval_hours': self.system.backup_interval_hours
            },
            'learning': {
                'default_study_hours_per_week': self.learning.default_study_hours_per_week,
                'milestone_progress_threshold': self.learning.milestone_progress_threshold,
                'skill_mastery_threshold': self.learning.skill_mastery_threshold,
                'roadmap_adaptation_frequency_days': self.learning.roadmap_adaptation_frequency_days
            },
            'knowledge_base': {
                'max_items_per_search': self.knowledge_base.max_items_per_search,
                'similarity_threshold': self.knowledge_base.similarity_threshold,
                'auto_backup_enabled': self.knowledge_base.auto_backup_enabled,
                'cache_size_mb': self.knowledge_base.cache_size_mb
            }
        }


# Global configuration instance
config = Config()


# Agent-specific configurations
CODING_MENTOR_CONFIG = {
    'supported_languages': ['python', 'javascript', 'html', 'css', 'sql'],
    'max_code_review_length': 1000,
    'default_difficulty': 'intermediate',
    'practice_project_types': ['web_app', 'automation', 'data_analysis', 'api']
}

PSYCHOLOGY_EXPERT_CONFIG = {
    'personality_models': ['big_five', 'mbti', 'disc'],
    'assessment_confidence_threshold': 0.75,
    'body_language_categories': ['facial', 'posture', 'gestures', 'vocal'],
    'intervention_strategies': ['cbt', 'mindfulness', 'behavioral_activation']
}

BUSINESS_STRATEGIST_CONFIG = {
    'market_analysis_factors': ['size', 'growth', 'competition', 'trends'],
    'revenue_projection_timeframes': [6, 12, 24, 36],  # months
    'risk_assessment_categories': ['market', 'execution', 'financial', 'regulatory'],
    'growth_metrics': ['subscribers', 'views', 'engagement', 'revenue']
}

MINDSET_COACH_CONFIG = {
    'philosophical_frameworks': ['stoicism', 'growth_mindset', 'positive_psychology'],
    'habit_formation_phases': ['cue_design', 'routine_practice', 'reward_system'],
    'emotional_regulation_techniques': ['breathing', 'reframing', 'mindfulness', 'exercise'],
    'assessment_frequency_days': 7
}

CONTENT_CREATOR_CONFIG = {
    'content_types': ['documentary', 'analysis', 'tutorial', 'entertainment'],
    'optimization_metrics': ['ctr', 'retention', 'engagement', 'session_time'],
    'storytelling_structures': ['three_act', 'heros_journey', 'problem_solution'],
    'production_phases': ['research', 'script', 'filming', 'editing', 'promotion']
}


def get_agent_config(agent_type: str) -> Dict[str, Any]:
    """Get configuration for specific agent type"""
    agent_configs = {
        'coding_mentor': CODING_MENTOR_CONFIG,
        'psychology_expert': PSYCHOLOGY_EXPERT_CONFIG,
        'business_strategist': BUSINESS_STRATEGIST_CONFIG,
        'mindset_coach': MINDSET_COACH_CONFIG,
        'content_creator': CONTENT_CREATOR_CONFIG
    }
    
    return agent_configs.get(agent_type, {})


# Environment-specific settings
DEVELOPMENT_CONFIG = {
    'debug_mode': True,
    'log_level': 'DEBUG',
    'auto_save_interval_minutes': 5,
    'session_timeout_minutes': 60
}

PRODUCTION_CONFIG = {
    'debug_mode': False,
    'log_level': 'INFO',
    'auto_save_interval_minutes': 10,
    'session_timeout_minutes': 120
}


def apply_environment_config(environment: str = 'development'):
    """Apply environment-specific configuration"""
    env_configs = {
        'development': DEVELOPMENT_CONFIG,
        'production': PRODUCTION_CONFIG
    }
    
    env_config = env_configs.get(environment, DEVELOPMENT_CONFIG)
    
    for key, value in env_config.items():
        if hasattr(config.system, key):
            setattr(config.system, key, value)
        elif hasattr(config.user, key):
            setattr(config.user, key, value)


# Initialize directories on import
config.ensure_directories()