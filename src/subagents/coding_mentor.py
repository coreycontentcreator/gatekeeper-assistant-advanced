from typing import Dict, Any, List, Optional
from datetime import datetime
import re

from ..core.base_agent import BaseAgent, AgentMessage, MessageType, EmotionalState


class CodingMentorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="coding_mentor",
            agent_type="CodingMentor",
            capabilities=[
                "code_review",
                "debugging_assistance",
                "best_practices",
                "language_expertise",
                "framework_guidance",
                "performance_optimization",
                "testing_strategies",
                "architecture_design"
            ]
        )
        
        self.language_expertise = {
            'python': {
                'proficiency': 0.95,
                'frameworks': ['Django', 'Flask', 'FastAPI', 'Pandas', 'NumPy', 'TensorFlow'],
                'best_practices': self._load_python_best_practices()
            },
            'javascript': {
                'proficiency': 0.9,
                'frameworks': ['React', 'Next.js', 'Node.js', 'Express', 'Vue'],
                'best_practices': self._load_javascript_best_practices()
            },
            'css': {
                'proficiency': 0.85,
                'frameworks': ['Tailwind', 'Bootstrap', 'Sass'],
                'best_practices': self._load_css_best_practices()
            },
            'html': {
                'proficiency': 0.9,
                'frameworks': ['HTML5', 'Semantic HTML'],
                'best_practices': self._load_html_best_practices()
            },
            'sql': {
                'proficiency': 0.85,
                'databases': ['PostgreSQL', 'MySQL', 'SQLite'],
                'best_practices': self._load_sql_best_practices()
            }
        }
        
        self.learning_paths = self._initialize_learning_paths()
        self.code_patterns = self._initialize_code_patterns()
        
    def _load_python_best_practices(self) -> List[str]:
        return [
            "Use PEP 8 style guide",
            "Write comprehensive docstrings",
            "Implement type hints",
            "Follow SOLID principles",
            "Use virtual environments",
            "Write unit tests",
            "Handle exceptions properly",
            "Avoid global variables"
        ]
    
    def _load_javascript_best_practices(self) -> List[str]:
        return [
            "Use ES6+ features",
            "Implement proper error handling",
            "Avoid callback hell - use async/await",
            "Follow component-based architecture",
            "Use strict mode",
            "Implement proper state management",
            "Write clean, modular code",
            "Use TypeScript for type safety"
        ]
    
    def _load_css_best_practices(self) -> List[str]:
        return [
            "Use CSS variables for theming",
            "Follow BEM or similar naming convention",
            "Mobile-first responsive design",
            "Optimize for performance",
            "Use flexbox and grid appropriately",
            "Minimize specificity issues",
            "Organize styles logically",
            "Use preprocessors effectively"
        ]
    
    def _load_html_best_practices(self) -> List[str]:
        return [
            "Use semantic HTML elements",
            "Ensure accessibility (ARIA labels)",
            "Optimize for SEO",
            "Valid HTML structure",
            "Proper form validation",
            "Progressive enhancement",
            "Performance optimization",
            "Cross-browser compatibility"
        ]
    
    def _load_sql_best_practices(self) -> List[str]:
        return [
            "Use indexes effectively",
            "Write efficient queries",
            "Implement proper normalization",
            "Use transactions appropriately",
            "Avoid SQL injection",
            "Implement proper constraints",
            "Use views and stored procedures wisely",
            "Optimize query performance"
        ]
    
    def _initialize_learning_paths(self) -> Dict[str, List[Dict[str, Any]]]:
        return {
            'beginner': [
                {'topic': 'Programming fundamentals', 'duration': '2 weeks'},
                {'topic': 'Basic syntax and data types', 'duration': '1 week'},
                {'topic': 'Control structures', 'duration': '1 week'},
                {'topic': 'Functions and modules', 'duration': '2 weeks'},
                {'topic': 'Basic debugging', 'duration': '1 week'}
            ],
            'intermediate': [
                {'topic': 'Object-oriented programming', 'duration': '3 weeks'},
                {'topic': 'Data structures and algorithms', 'duration': '4 weeks'},
                {'topic': 'Database integration', 'duration': '2 weeks'},
                {'topic': 'API development', 'duration': '3 weeks'},
                {'topic': 'Testing strategies', 'duration': '2 weeks'}
            ],
            'advanced': [
                {'topic': 'Design patterns', 'duration': '3 weeks'},
                {'topic': 'Architecture patterns', 'duration': '3 weeks'},
                {'topic': 'Performance optimization', 'duration': '2 weeks'},
                {'topic': 'Security best practices', 'duration': '2 weeks'},
                {'topic': 'Deployment and CI/CD', 'duration': '2 weeks'}
            ]
        }
    
    def _initialize_code_patterns(self) -> Dict[str, Any]:
        return {
            'design_patterns': {
                'singleton': {'use_case': 'Single instance needed', 'languages': ['python', 'javascript']},
                'factory': {'use_case': 'Object creation abstraction', 'languages': ['python', 'javascript']},
                'observer': {'use_case': 'Event handling', 'languages': ['python', 'javascript']},
                'decorator': {'use_case': 'Extending functionality', 'languages': ['python']},
                'mvc': {'use_case': 'Application architecture', 'languages': ['all']}
            },
            'anti_patterns': [
                'God object',
                'Spaghetti code',
                'Copy-paste programming',
                'Magic numbers',
                'Premature optimization'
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
        
        response_content = await self._provide_coding_mentorship(query, context, expertise_needed)
        
        return await self.send_message(
            receiver=message.sender,
            content=response_content,
            message_type=MessageType.RESPONSE,
            emotional_context=EmotionalState.SUPPORTIVE
        )
    
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        analyzed_context = {
            'skill_level': self._assess_skill_level(context),
            'learning_style': self._identify_learning_style(context),
            'current_challenges': self._identify_challenges(context),
            'improvement_areas': self._identify_improvement_areas(context)
        }
        
        return analyzed_context
    
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        response_type = self._determine_response_type(query)
        
        if response_type == 'code_review':
            return await self._provide_code_review(query, context)
        elif response_type == 'debugging':
            return await self._provide_debugging_help(query, context)
        elif response_type == 'learning':
            return await self._provide_learning_guidance(query, context)
        elif response_type == 'best_practices':
            return await self._provide_best_practices(query, context)
        else:
            return await self._provide_general_coding_advice(query, context)
    
    async def _provide_coding_mentorship(self, query: str, context: Dict[str, Any], 
                                        expertise_needed: str) -> Dict[str, Any]:
        mentorship_response = {
            'guidance': '',
            'code_examples': [],
            'resources': [],
            'exercises': [],
            'best_practices': [],
            'next_steps': []
        }
        
        language = self._detect_programming_language(query)
        
        if language in self.language_expertise:
            mentorship_response['guidance'] = await self._generate_language_specific_guidance(
                query, language, context
            )
            mentorship_response['code_examples'] = self._provide_code_examples(query, language)
            mentorship_response['best_practices'] = self.language_expertise[language]['best_practices'][:3]
        
        mentorship_response['resources'] = self._gather_learning_resources(query, language)
        mentorship_response['exercises'] = self._create_practice_exercises(query, context)
        mentorship_response['next_steps'] = self._suggest_learning_path(query, context)
        
        return mentorship_response
    
    def _determine_response_type(self, query: str) -> str:
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['review', 'check', 'feedback']):
            return 'code_review'
        elif any(word in query_lower for word in ['error', 'bug', 'fix', 'debug']):
            return 'debugging'
        elif any(word in query_lower for word in ['learn', 'understand', 'explain']):
            return 'learning'
        elif any(word in query_lower for word in ['best', 'practice', 'standard']):
            return 'best_practices'
        else:
            return 'general'
    
    def _detect_programming_language(self, query: str) -> str:
        query_lower = query.lower()
        
        for language in self.language_expertise.keys():
            if language in query_lower:
                return language
        
        code_indicators = {
            'python': ['def ', 'import ', 'print(', 'self.', '__init__'],
            'javascript': ['const ', 'let ', 'var ', 'function ', '=>', 'console.log'],
            'css': ['color:', 'margin:', 'padding:', 'display:', '{', '}'],
            'html': ['<div', '<span', '<p>', '</'],
            'sql': ['SELECT', 'FROM', 'WHERE', 'INSERT', 'UPDATE']
        }
        
        for language, indicators in code_indicators.items():
            if any(indicator in query for indicator in indicators):
                return language
        
        return 'python'
    
    async def _generate_language_specific_guidance(self, query: str, language: str, 
                                                  context: Dict[str, Any]) -> str:
        expertise = self.language_expertise.get(language, {})
        proficiency = expertise.get('proficiency', 0.5)
        
        guidance = f"Based on your question about {language}:\n\n"
        
        if 'error' in query.lower() or 'bug' in query.lower():
            guidance += "Let me help you debug this issue. "
            guidance += "Common causes for this type of error include:\n"
            guidance += "1. Syntax errors\n2. Logic errors\n3. Runtime exceptions\n"
        elif 'learn' in query.lower():
            guidance += f"To master {language}, focus on:\n"
            guidance += f"1. Understanding core concepts\n"
            guidance += f"2. Practice with real projects\n"
            guidance += f"3. Study existing code\n"
        else:
            guidance += f"Here's my guidance for {language} development:\n"
            guidance += "Focus on writing clean, maintainable code.\n"
        
        return guidance
    
    def _provide_code_examples(self, query: str, language: str) -> List[Dict[str, str]]:
        examples = []
        
        if language == 'python':
            examples.append({
                'title': 'Python function example',
                'code': '''def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)'''
            })
        elif language == 'javascript':
            examples.append({
                'title': 'JavaScript async function',
                'code': '''async function fetchData(url) {
    try {
        const response = await fetch(url);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching data:', error);
        throw error;
    }
}'''
            })
        
        return examples
    
    def _gather_learning_resources(self, query: str, language: str) -> List[Dict[str, str]]:
        resources = [
            {
                'type': 'documentation',
                'title': f'Official {language.title()} Documentation',
                'description': f'Comprehensive guide for {language}'
            },
            {
                'type': 'tutorial',
                'title': f'{language.title()} Best Practices',
                'description': 'Learn industry best practices'
            },
            {
                'type': 'practice',
                'title': 'Coding Challenges',
                'description': f'Practice {language} with real problems'
            }
        ]
        
        return resources
    
    def _create_practice_exercises(self, query: str, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        skill_level = context.get('skill_level', 'beginner')
        
        exercises = []
        
        if skill_level == 'beginner':
            exercises.append({
                'title': 'Basic Function Creation',
                'description': 'Create a function that takes two parameters and returns their sum',
                'difficulty': 'easy',
                'estimated_time': '15 minutes'
            })
        elif skill_level == 'intermediate':
            exercises.append({
                'title': 'Data Structure Implementation',
                'description': 'Implement a stack data structure with push, pop, and peek methods',
                'difficulty': 'medium',
                'estimated_time': '30 minutes'
            })
        else:
            exercises.append({
                'title': 'Algorithm Optimization',
                'description': 'Optimize a sorting algorithm for better time complexity',
                'difficulty': 'hard',
                'estimated_time': '45 minutes'
            })
        
        return exercises
    
    def _suggest_learning_path(self, query: str, context: Dict[str, Any]) -> List[str]:
        skill_level = context.get('skill_level', 'beginner')
        path = self.learning_paths.get(skill_level, self.learning_paths['beginner'])
        
        return [step['topic'] for step in path[:3]]
    
    async def _provide_code_review(self, query: str, context: Dict[str, Any]) -> str:
        return "I'll review your code for clarity, efficiency, and best practices."
    
    async def _provide_debugging_help(self, query: str, context: Dict[str, Any]) -> str:
        return "Let's debug this step by step. First, identify the error message..."
    
    async def _provide_learning_guidance(self, query: str, context: Dict[str, Any]) -> str:
        return "Here's a structured approach to learning this concept..."
    
    async def _provide_best_practices(self, query: str, context: Dict[str, Any]) -> str:
        language = self._detect_programming_language(query)
        practices = self.language_expertise.get(language, {}).get('best_practices', [])
        
        if practices:
            return f"Best practices for {language}:\n" + "\n".join(f"- {p}" for p in practices[:5])
        
        return "Follow clean code principles and industry best practices."
    
    async def _provide_general_coding_advice(self, query: str, context: Dict[str, Any]) -> str:
        return "Focus on writing readable, maintainable, and efficient code."
    
    def _assess_skill_level(self, context: Dict[str, Any]) -> str:
        indicators = context.get('skill_indicators', {})
        
        if indicators.get('experience_years', 0) < 1:
            return 'beginner'
        elif indicators.get('experience_years', 0) < 3:
            return 'intermediate'
        else:
            return 'advanced'
    
    def _identify_learning_style(self, context: Dict[str, Any]) -> str:
        return context.get('learning_style', 'visual')
    
    def _identify_challenges(self, context: Dict[str, Any]) -> List[str]:
        return context.get('current_challenges', ['debugging', 'architecture'])
    
    def _identify_improvement_areas(self, context: Dict[str, Any]) -> List[str]:
        return context.get('improvement_areas', ['testing', 'documentation'])
    
    async def provide_code_analysis(self, code: str, language: str) -> Dict[str, Any]:
        analysis = {
            'complexity': self._analyze_complexity(code),
            'readability': self._analyze_readability(code),
            'potential_issues': self._identify_potential_issues(code, language),
            'suggestions': self._generate_improvement_suggestions(code, language),
            'performance_notes': self._analyze_performance(code, language)
        }
        
        return analysis
    
    def _analyze_complexity(self, code: str) -> Dict[str, Any]:
        lines = code.split('\n')
        return {
            'lines_of_code': len(lines),
            'cyclomatic_complexity': 'moderate',
            'cognitive_complexity': 'low'
        }
    
    def _analyze_readability(self, code: str) -> float:
        factors = {
            'has_comments': '# ' in code or '//' in code or '/*' in code,
            'proper_naming': not bool(re.search(r'\b[a-z]\b', code)),
            'consistent_style': True
        }
        return sum(factors.values()) / len(factors)
    
    def _identify_potential_issues(self, code: str, language: str) -> List[str]:
        issues = []
        
        if language == 'python':
            if 'except:' in code:
                issues.append("Avoid bare except clauses")
            if 'global ' in code:
                issues.append("Consider avoiding global variables")
        elif language == 'javascript':
            if 'var ' in code:
                issues.append("Consider using const or let instead of var")
            if '==' in code and '===' not in code:
                issues.append("Use === for strict equality")
        
        return issues
    
    def _generate_improvement_suggestions(self, code: str, language: str) -> List[str]:
        suggestions = []
        
        if not ('"""' in code or "'''" in code or '//' in code or '/*' in code):
            suggestions.append("Add comments to explain complex logic")
        
        if len(code.split('\n')) > 50:
            suggestions.append("Consider breaking this into smaller functions")
        
        return suggestions
    
    def _analyze_performance(self, code: str, language: str) -> str:
        if 'for' in code and 'for' in code[code.index('for')+3:]:
            return "Nested loops detected - consider optimization"
        
        return "Performance appears acceptable for this code"