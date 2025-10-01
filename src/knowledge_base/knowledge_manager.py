from typing import Dict, Any, List, Optional, Set
from datetime import datetime
from dataclasses import dataclass, field
from enum import Enum
import json
import hashlib
import os


class KnowledgeType(Enum):
    FACT = "fact"
    CONCEPT = "concept"
    PROCEDURE = "procedure"
    PRINCIPLE = "principle"
    CASE_STUDY = "case_study"
    RESOURCE = "resource"
    INSIGHT = "insight"


class Domain(Enum):
    CODING = "coding"
    PSYCHOLOGY = "psychology"
    BUSINESS = "business"
    MINDSET = "mindset"
    CONTENT_CREATION = "content_creation"
    GENERAL = "general"


@dataclass
class KnowledgeItem:
    id: str
    title: str
    content: str
    knowledge_type: KnowledgeType
    domain: Domain
    tags: Set[str] = field(default_factory=set)
    source: Optional[str] = None
    reliability_score: float = 0.8  # 0.0 to 1.0
    last_updated: datetime = field(default_factory=datetime.now)
    related_items: Set[str] = field(default_factory=set)
    usage_count: int = 0
    
    def __post_init__(self):
        if not self.id:
            self.id = self._generate_id()
    
    def _generate_id(self) -> str:
        content_hash = hashlib.md5(self.content.encode()).hexdigest()[:8]
        return f"{self.domain.value}_{content_hash}"
    
    def add_tag(self, tag: str):
        self.tags.add(tag.lower())
    
    def add_related_item(self, item_id: str):
        self.related_items.add(item_id)
    
    def increment_usage(self):
        self.usage_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'knowledge_type': self.knowledge_type.value,
            'domain': self.domain.value,
            'tags': list(self.tags),
            'source': self.source,
            'reliability_score': self.reliability_score,
            'last_updated': self.last_updated.isoformat(),
            'related_items': list(self.related_items),
            'usage_count': self.usage_count
        }


class KnowledgeBase:
    def __init__(self, storage_path: str = "data/knowledge_base"):
        self.storage_path = storage_path
        self.items: Dict[str, KnowledgeItem] = {}
        self.domain_index: Dict[Domain, Set[str]] = {domain: set() for domain in Domain}
        self.tag_index: Dict[str, Set[str]] = {}
        self.type_index: Dict[KnowledgeType, Set[str]] = {ktype: set() for ktype in KnowledgeType}
        
        self._initialize_storage()
        self._load_knowledge_base()
        self._populate_initial_knowledge()
    
    def _initialize_storage(self):
        os.makedirs(self.storage_path, exist_ok=True)
    
    def add_knowledge_item(self, item: KnowledgeItem) -> str:
        self.items[item.id] = item
        self._update_indices(item)
        self._save_item(item)
        return item.id
    
    def _update_indices(self, item: KnowledgeItem):
        self.domain_index[item.domain].add(item.id)
        self.type_index[item.knowledge_type].add(item.id)
        
        for tag in item.tags:
            if tag not in self.tag_index:
                self.tag_index[tag] = set()
            self.tag_index[tag].add(item.id)
    
    def search(self, query: str, domain: Optional[Domain] = None, 
              knowledge_type: Optional[KnowledgeType] = None,
              tags: Optional[List[str]] = None) -> List[KnowledgeItem]:
        
        query_lower = query.lower()
        candidates = set(self.items.keys())
        
        # Filter by domain
        if domain:
            candidates &= self.domain_index[domain]
        
        # Filter by knowledge type
        if knowledge_type:
            candidates &= self.type_index[knowledge_type]
        
        # Filter by tags
        if tags:
            for tag in tags:
                if tag.lower() in self.tag_index:
                    candidates &= self.tag_index[tag.lower()]
        
        # Text search
        matching_items = []
        for item_id in candidates:
            item = self.items[item_id]
            if (query_lower in item.title.lower() or 
                query_lower in item.content.lower() or
                any(query_lower in tag for tag in item.tags)):
                item.increment_usage()
                matching_items.append(item)
        
        # Sort by relevance (usage count and reliability)
        matching_items.sort(key=lambda x: (x.reliability_score, x.usage_count), reverse=True)
        
        return matching_items
    
    def get_related_knowledge(self, item_id: str, max_items: int = 5) -> List[KnowledgeItem]:
        if item_id not in self.items:
            return []
        
        item = self.items[item_id]
        related_items = []
        
        # Direct relations
        for related_id in item.related_items:
            if related_id in self.items:
                related_items.append(self.items[related_id])
        
        # Similar domain and tags
        for other_id, other_item in self.items.items():
            if other_id != item_id and other_id not in item.related_items:
                if (other_item.domain == item.domain and 
                    len(item.tags & other_item.tags) > 0):
                    related_items.append(other_item)
        
        # Sort by relevance
        related_items.sort(key=lambda x: (
            len(x.tags & item.tags),  # Tag overlap
            x.reliability_score,
            x.usage_count
        ), reverse=True)
        
        return related_items[:max_items]
    
    def get_knowledge_by_domain(self, domain: Domain) -> List[KnowledgeItem]:
        return [self.items[item_id] for item_id in self.domain_index[domain]]
    
    def get_insights_for_context(self, context: Dict[str, Any]) -> List[KnowledgeItem]:
        insights = []
        
        # Extract relevant terms from context
        context_text = str(context).lower()
        
        # Find matching insights
        for item in self.items.values():
            if (item.knowledge_type == KnowledgeType.INSIGHT and
                any(tag in context_text for tag in item.tags)):
                insights.append(item)
        
        # Sort by relevance
        insights.sort(key=lambda x: x.reliability_score, reverse=True)
        
        return insights[:10]
    
    def add_insight(self, insight: str, domain: Domain, tags: List[str], 
                   source: str = "user_interaction") -> str:
        item = KnowledgeItem(
            id="",
            title=f"Insight: {insight[:50]}...",
            content=insight,
            knowledge_type=KnowledgeType.INSIGHT,
            domain=domain,
            tags=set(tags),
            source=source,
            reliability_score=0.7  # Lower initial score for user-generated insights
        )
        
        return self.add_knowledge_item(item)
    
    def _save_item(self, item: KnowledgeItem):
        filepath = os.path.join(self.storage_path, f"{item.id}.json")
        with open(filepath, 'w') as f:
            json.dump(item.to_dict(), f, indent=2)
    
    def _load_knowledge_base(self):
        if not os.path.exists(self.storage_path):
            return
        
        for filename in os.listdir(self.storage_path):
            if filename.endswith('.json'):
                filepath = os.path.join(self.storage_path, filename)
                try:
                    with open(filepath, 'r') as f:
                        data = json.load(f)
                        item = self._dict_to_knowledge_item(data)
                        self.items[item.id] = item
                        self._update_indices(item)
                except Exception as e:
                    print(f"Error loading {filename}: {e}")
    
    def _dict_to_knowledge_item(self, data: Dict[str, Any]) -> KnowledgeItem:
        return KnowledgeItem(
            id=data['id'],
            title=data['title'],
            content=data['content'],
            knowledge_type=KnowledgeType(data['knowledge_type']),
            domain=Domain(data['domain']),
            tags=set(data.get('tags', [])),
            source=data.get('source'),
            reliability_score=data.get('reliability_score', 0.8),
            last_updated=datetime.fromisoformat(data['last_updated']),
            related_items=set(data.get('related_items', [])),
            usage_count=data.get('usage_count', 0)
        )
    
    def _populate_initial_knowledge(self):
        if self.items:  # Already populated
            return
        
        self._add_coding_knowledge()
        self._add_psychology_knowledge()
        self._add_business_knowledge()
        self._add_mindset_knowledge()
        self._add_content_creation_knowledge()
    
    def _add_coding_knowledge(self):
        coding_items = [
            KnowledgeItem(
                id="",
                title="Python Best Practices",
                content="Follow PEP 8 style guide, use type hints, write comprehensive docstrings, implement error handling, use virtual environments, write unit tests.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.CODING,
                tags={"python", "best_practices", "clean_code"},
                source="PEP 8 Documentation",
                reliability_score=0.95
            ),
            KnowledgeItem(
                id="",
                title="JavaScript Async Programming",
                content="Use async/await for cleaner asynchronous code. Avoid callback hell by using Promises. Handle errors with try/catch blocks in async functions.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.CODING,
                tags={"javascript", "async", "promises"},
                source="MDN Documentation",
                reliability_score=0.9
            ),
            KnowledgeItem(
                id="",
                title="HTML Semantic Elements",
                content="Use semantic HTML elements like <header>, <nav>, <main>, <article>, <section>, <aside>, and <footer> for better accessibility and SEO.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.CODING,
                tags={"html", "semantic", "accessibility", "seo"},
                source="HTML5 Specification",
                reliability_score=0.95
            ),
            KnowledgeItem(
                id="",
                title="CSS Flexbox Layout",
                content="Flexbox is ideal for one-dimensional layouts. Use flex-direction, justify-content, and align-items to control layout. flex-grow, flex-shrink, and flex-basis control item sizing.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.CODING,
                tags={"css", "flexbox", "layout"},
                source="CSS Specification",
                reliability_score=0.9
            )
        ]
        
        for item in coding_items:
            self.add_knowledge_item(item)
    
    def _add_psychology_knowledge(self):
        psychology_items = [
            KnowledgeItem(
                id="",
                title="Body Language Fundamentals",
                content="Body language accounts for 55% of communication. Key indicators: eye contact (confidence/honesty), posture (open vs closed), facial expressions (micro-expressions reveal true emotions), gestures (open palms = honesty).",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.PSYCHOLOGY,
                tags={"body_language", "communication", "nonverbal"},
                source="Albert Mehrabian Research",
                reliability_score=0.85
            ),
            KnowledgeItem(
                id="",
                title="Deception Detection Principles",
                content="No single indicator proves deception. Look for clusters of behaviors: baseline deviations, microexpression leakage, verbal inconsistencies, increased cognitive load signs.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.PSYCHOLOGY,
                tags={"deception", "detection", "behavioral_analysis"},
                source="Paul Ekman Research",
                reliability_score=0.8
            ),
            KnowledgeItem(
                id="",
                title="Negotiation Strategies",
                content="Principled negotiation: 1) Separate people from problems, 2) Focus on interests not positions, 3) Generate options for mutual gain, 4) Use objective criteria.",
                knowledge_type=KnowledgeType.PROCEDURE,
                domain=Domain.PSYCHOLOGY,
                tags={"negotiation", "communication", "conflict_resolution"},
                source="Getting to Yes - Fisher & Ury",
                reliability_score=0.9
            ),
            KnowledgeItem(
                id="",
                title="Emotional Intelligence Components",
                content="EI has 5 components: Self-awareness (knowing your emotions), Self-regulation (managing emotions), Motivation (intrinsic drive), Empathy (understanding others), Social skills (managing relationships).",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.PSYCHOLOGY,
                tags={"emotional_intelligence", "self_awareness", "empathy"},
                source="Daniel Goleman",
                reliability_score=0.9
            )
        ]
        
        for item in psychology_items:
            self.add_knowledge_item(item)
    
    def _add_business_knowledge(self):
        business_items = [
            KnowledgeItem(
                id="",
                title="YouTube Algorithm Optimization",
                content="YouTube algorithm prioritizes: Click-through rate (CTR), Average view duration, Session time, Engagement (likes, comments, shares). Optimize thumbnails and titles for CTR, create engaging content for retention.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.BUSINESS,
                tags={"youtube", "algorithm", "optimization", "content"},
                source="YouTube Creator Academy",
                reliability_score=0.85
            ),
            KnowledgeItem(
                id="",
                title="Content Monetization Strategies",
                content="Diversify revenue streams: Ad revenue, sponsorships, affiliate marketing, digital products, memberships, consulting. Start with ad revenue and affiliate marketing for immediate income.",
                knowledge_type=KnowledgeType.PROCEDURE,
                domain=Domain.BUSINESS,
                tags={"monetization", "revenue_streams", "business_model"},
                source="Creator Economy Research",
                reliability_score=0.8
            ),
            KnowledgeItem(
                id="",
                title="Marketing Funnel Stages",
                content="AIDA model: Awareness (attract attention), Interest (generate interest), Desire (create desire), Action (prompt action). Modern version: Awareness → Interest → Consideration → Intent → Evaluation → Purchase → Retention.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.BUSINESS,
                tags={"marketing", "funnel", "customer_journey"},
                source="Marketing Literature",
                reliability_score=0.9
            ),
            KnowledgeItem(
                id="",
                title="Network Building Principles",
                content="Effective networking: Give value first, be genuinely interested in others, follow up consistently, maintain relationships over time, focus on quality over quantity.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.BUSINESS,
                tags={"networking", "relationships", "business_development"},
                source="Business Development Best Practices",
                reliability_score=0.85
            )
        ]
        
        for item in business_items:
            self.add_knowledge_item(item)
    
    def _add_mindset_knowledge(self):
        mindset_items = [
            KnowledgeItem(
                id="",
                title="Stoic Dichotomy of Control",
                content="Fundamental Stoic principle: Focus only on what you can control (thoughts, judgments, decisions, actions). Accept what you cannot control (others' actions, outcomes, external events). This reduces anxiety and increases effectiveness.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.MINDSET,
                tags={"stoicism", "control", "anxiety", "effectiveness"},
                source="Marcus Aurelius - Meditations",
                reliability_score=0.95
            ),
            KnowledgeItem(
                id="",
                title="Growth vs Fixed Mindset",
                content="Growth mindset believes abilities can be developed through dedication and hard work. Fixed mindset believes abilities are static. Growth mindset leads to greater achievement and resilience.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.MINDSET,
                tags={"growth_mindset", "learning", "resilience"},
                source="Carol Dweck Research",
                reliability_score=0.9
            ),
            KnowledgeItem(
                id="",
                title="Habit Formation Loop",
                content="Habit loop: Cue → Routine → Reward. To build habits: Make cue obvious, make routine attractive and easy, make reward satisfying. The 4 Laws of Behavior Change.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.MINDSET,
                tags={"habits", "behavior_change", "routine"},
                source="James Clear - Atomic Habits",
                reliability_score=0.9
            ),
            KnowledgeItem(
                id="",
                title="Emotional Regulation Techniques",
                content="Effective techniques: Deep breathing (4-7-8 pattern), cognitive reframing (challenge negative thoughts), mindfulness meditation, physical exercise, progressive muscle relaxation.",
                knowledge_type=KnowledgeType.PROCEDURE,
                domain=Domain.MINDSET,
                tags={"emotional_regulation", "stress_management", "mindfulness"},
                source="Cognitive Behavioral Therapy Research",
                reliability_score=0.85
            )
        ]
        
        for item in mindset_items:
            self.add_knowledge_item(item)
    
    def _add_content_creation_knowledge(self):
        content_items = [
            KnowledgeItem(
                id="",
                title="Storytelling Structure",
                content="Classic 3-act structure: Setup (introduce characters, establish stakes), Confrontation (conflict and obstacles), Resolution (climax and denouement). Hook audience in first 15 seconds.",
                knowledge_type=KnowledgeType.CONCEPT,
                domain=Domain.CONTENT_CREATION,
                tags={"storytelling", "structure", "narrative"},
                source="Storytelling Literature",
                reliability_score=0.85
            ),
            KnowledgeItem(
                id="",
                title="Video Retention Tactics",
                content="Maintain viewer attention: Pattern interrupts every 30-60 seconds, open loops (start stories without finishing), preview upcoming content, use visual variety, match pacing to content.",
                knowledge_type=KnowledgeType.PROCEDURE,
                domain=Domain.CONTENT_CREATION,
                tags={"video", "retention", "engagement", "youtube"},
                source="Video Creation Best Practices",
                reliability_score=0.8
            ),
            KnowledgeItem(
                id="",
                title="Thumbnail Design Principles",
                content="Effective thumbnails: High contrast colors, clear focal point, emotional facial expressions, readable text overlay, works at small size, consistent branding, A/B test variations.",
                knowledge_type=KnowledgeType.PRINCIPLE,
                domain=Domain.CONTENT_CREATION,
                tags={"thumbnails", "design", "youtube", "ctr"},
                source="YouTube Best Practices",
                reliability_score=0.85
            )
        ]
        
        for item in content_items:
            self.add_knowledge_item(item)


class ResourceManager:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.knowledge_base = knowledge_base
        self.resource_categories = {
            'books': [],
            'courses': [],
            'tools': [],
            'websites': [],
            'exercises': [],
            'templates': []
        }
        self._populate_resources()
    
    def _populate_resources(self):
        self.resource_categories['books'] = [
            {
                'title': 'Meditations by Marcus Aurelius',
                'category': 'mindset',
                'description': 'Classic Stoic philosophy and practical wisdom',
                'difficulty': 'intermediate',
                'estimated_hours': 8
            },
            {
                'title': 'Atomic Habits by James Clear',
                'category': 'mindset',
                'description': 'Practical guide to building good habits and breaking bad ones',
                'difficulty': 'beginner',
                'estimated_hours': 6
            },
            {
                'title': 'Python Crash Course by Eric Matthes',
                'category': 'coding',
                'description': 'Comprehensive introduction to Python programming',
                'difficulty': 'beginner',
                'estimated_hours': 30
            }
        ]
        
        self.resource_categories['courses'] = [
            {
                'title': 'Complete Web Development Bootcamp',
                'category': 'coding',
                'description': 'Full-stack web development from basics to advanced',
                'difficulty': 'beginner_to_advanced',
                'estimated_hours': 100
            },
            {
                'title': 'YouTube Creator Academy',
                'category': 'content_creation',
                'description': 'Official YouTube training for creators',
                'difficulty': 'beginner',
                'estimated_hours': 20
            }
        ]
        
        self.resource_categories['tools'] = [
            {
                'name': 'VS Code',
                'category': 'coding',
                'description': 'Popular code editor with excellent Python support',
                'cost': 'free'
            },
            {
                'name': 'Canva',
                'category': 'content_creation',
                'description': 'Design tool for thumbnails and graphics',
                'cost': 'freemium'
            }
        ]
    
    def get_resources_for_skill(self, skill: str, difficulty: str = None) -> List[Dict[str, Any]]:
        relevant_resources = []
        
        for category, resources in self.resource_categories.items():
            for resource in resources:
                if skill.lower() in resource.get('category', '').lower():
                    if difficulty is None or difficulty in resource.get('difficulty', ''):
                        relevant_resources.append({
                            'type': category,
                            **resource
                        })
        
        return relevant_resources
    
    def recommend_learning_path_resources(self, skills: List[str], 
                                        learning_style: str = 'mixed') -> Dict[str, List[Dict[str, Any]]]:
        recommendations = {}
        
        for skill in skills:
            skill_resources = self.get_resources_for_skill(skill)
            
            # Filter by learning style
            if learning_style == 'visual':
                skill_resources = [r for r in skill_resources if r['type'] in ['courses', 'tools']]
            elif learning_style == 'reading':
                skill_resources = [r for r in skill_resources if r['type'] in ['books', 'websites']]
            elif learning_style == 'hands_on':
                skill_resources = [r for r in skill_resources if r['type'] in ['exercises', 'tools']]
            
            recommendations[skill] = skill_resources
        
        return recommendations