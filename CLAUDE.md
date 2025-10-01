# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an advanced Gatekeeper AI Assistant system designed as a personal mentor and advisor. The system implements a hierarchical agent architecture where a main Gatekeeper agent orchestrates specialized sub-agents to provide targeted expertise across multiple competency areas.

## Architecture

### Core Components

**Main Gatekeeper Agent** (`src/agents/gatekeeper.py`)
- High-level reasoning and emotional intelligence
- Orchestrates sub-agents and synthesizes responses
- Manages user interaction and learning adaptation
- Implements advanced reasoning patterns (holistic, strategic, analytical)

**Specialized Sub-Agents** (`src/subagents/`)
- `CodingMentorAgent`: Programming skills (Python, JavaScript, CSS, HTML, SQL, Next.js)
- `PsychologyExpertAgent`: Human behavior, communication, body language, negotiation
- `BusinessStrategistAgent`: YouTube business, monetization, marketing, growth strategies
- `MindsetCoachAgent`: Stoic philosophy, emotional regulation, habit formation
- `ContentCreatorAgent`: Storytelling, video optimization, audience engagement

**Communication System** (`src/core/`)
- `BaseAgent`: Abstract base class for all agents with emotional intelligence
- `CommunicationHub`: Routes messages between agents and manages collaboration
- `MessageRouter`: Handles routing by capability and expertise

**User Management** (`src/user_management/`)
- `UserProfile`: Comprehensive user tracking with skills, goals, progress
- Behavioral pattern analysis and personalized recommendations

**Learning System** (`src/learning_path/`)
- `RoadmapGenerator`: Creates personalized learning paths based on goals and current skills
- Adaptive milestone generation and progress tracking

**Knowledge Base** (`src/knowledge_base/`)
- `KnowledgeManager`: Stores and retrieves domain-specific knowledge
- Supports insights, facts, procedures, and case studies across all competency areas

## Commands

### Development Commands
```bash
# Setup and initialization
python setup.py                 # Initial system setup
python main.py                  # Run the interactive assistant

# Testing and maintenance
python -m pytest tests/         # Run test suite (when implemented)
python -c "import src.agents.gatekeeper; print('Import successful')"  # Test imports
```

### System Features

**Interactive Commands** (within the application):
- `help` - Show available commands
- `roadmap` - View personalized learning roadmap  
- `progress` - See current progress analysis
- `goals` - View and manage goals
- `set goal [title]` - Add new goal
- `exit/quit/bye` - Exit the assistant

## Key Implementation Notes

### Agent Communication Protocol
- All agents inherit from `BaseAgent` with emotional intelligence capabilities
- Messages include emotional context and priority levels
- Agents can collaborate through the `CommunicationHub`

### Personalization System
- User profile tracks skills (0.0-1.0 scale), goals, behavioral patterns
- Learning paths adapt based on progress and learning style
- Emotional state tracking influences agent responses

### Knowledge Management
- Domain-specific knowledge with reliability scores
- Tag-based indexing for efficient retrieval
- Auto-population of expert knowledge on initialization

### Configuration Management
- Environment-specific settings in `config/config.py`
- Agent-specific configurations for specialized behavior
- Storage paths and performance tuning options

## Development Guidelines

### Adding New Sub-Agents
1. Inherit from `BaseAgent` 
2. Implement required methods: `process_message`, `analyze_context`, `generate_response`
3. Define domain-specific capabilities and knowledge
4. Register with `CommunicationHub` in main application

### Extending Knowledge Base
- Use `KnowledgeItem` class with appropriate `KnowledgeType` and `Domain`
- Include reliability scores and source attribution
- Link related items for better knowledge graph navigation

### User Profile Extensions
- Add new skill categories in `_initialize_skills()`
- Extend behavioral pattern tracking as needed
- Ensure proper serialization for persistence

## File Structure Importance

```
src/
├── agents/          # Main Gatekeeper agent
├── subagents/       # Specialized domain experts  
├── core/            # Communication and base classes
├── user_management/ # User profiling and tracking
├── learning_path/   # Roadmap generation
├── knowledge_base/  # Domain knowledge storage
└── utils/           # Shared utilities

config/              # Configuration management
data/               # Knowledge base storage
user_profiles/      # User data persistence
logs/               # System logging
```

## Testing Approach

Focus testing on:
- Agent communication protocols
- User profile persistence and loading
- Knowledge base search and retrieval
- Learning path generation logic
- Configuration loading and validation

## Performance Considerations

- Agents run asynchronously to prevent blocking
- Knowledge base uses indexed search for efficiency
- User profiles auto-save every 5 interactions
- Memory management for large knowledge bases

## Integration Points

System designed for future integration with:
- External APIs (OpenAI, Anthropic) for enhanced reasoning
- Web interfaces for broader accessibility  
- Database backends for enterprise deployment
- Analytics platforms for usage tracking