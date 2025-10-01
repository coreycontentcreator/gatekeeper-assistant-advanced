from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from datetime import datetime
from enum import Enum
import json
import logging
from dataclasses import dataclass, asdict


class MessageType(Enum):
    REQUEST = "request"
    RESPONSE = "response"
    NOTIFICATION = "notification"
    ERROR = "error"
    FEEDBACK = "feedback"
    ASSESSMENT = "assessment"


class EmotionalState(Enum):
    NEUTRAL = "neutral"
    SUPPORTIVE = "supportive"
    ENCOURAGING = "encouraging"
    CHALLENGING = "challenging"
    EMPATHETIC = "empathetic"


@dataclass
class AgentMessage:
    sender: str
    receiver: str
    message_type: MessageType
    content: Any
    timestamp: datetime = None
    emotional_context: EmotionalState = EmotionalState.NEUTRAL
    priority: int = 5
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.metadata is None:
            self.metadata = {}
    
    def to_dict(self) -> Dict:
        data = asdict(self)
        data['message_type'] = self.message_type.value
        data['emotional_context'] = self.emotional_context.value
        data['timestamp'] = self.timestamp.isoformat()
        return data
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'AgentMessage':
        data['message_type'] = MessageType(data['message_type'])
        data['emotional_context'] = EmotionalState(data['emotional_context'])
        data['timestamp'] = datetime.fromisoformat(data['timestamp'])
        return cls(**data)


class BaseAgent(ABC):
    def __init__(self, agent_id: str, agent_type: str, capabilities: List[str]):
        self.agent_id = agent_id
        self.agent_type = agent_type
        self.capabilities = capabilities
        self.emotional_intelligence = self._initialize_emotional_intelligence()
        self.communication_style = self._initialize_communication_style()
        self.logger = logging.getLogger(f"{agent_type}.{agent_id}")
        self.active = True
        self.message_history: List[AgentMessage] = []
        self.context_memory: Dict[str, Any] = {}
    
    def _initialize_emotional_intelligence(self) -> Dict[str, float]:
        return {
            'empathy': 0.8,
            'understanding': 0.85,
            'patience': 0.9,
            'adaptability': 0.85,
            'emotional_awareness': 0.9
        }
    
    def _initialize_communication_style(self) -> Dict[str, Any]:
        return {
            'tone': 'professional_friendly',
            'complexity_level': 'adaptive',
            'feedback_style': 'constructive',
            'explanation_depth': 'detailed'
        }
    
    @abstractmethod
    async def process_message(self, message: AgentMessage) -> AgentMessage:
        pass
    
    @abstractmethod
    async def analyze_context(self, context: Dict[str, Any]) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    async def generate_response(self, query: str, context: Dict[str, Any]) -> str:
        pass
    
    async def send_message(self, receiver: str, content: Any, 
                          message_type: MessageType = MessageType.RESPONSE,
                          emotional_context: EmotionalState = EmotionalState.NEUTRAL) -> AgentMessage:
        message = AgentMessage(
            sender=self.agent_id,
            receiver=receiver,
            message_type=message_type,
            content=content,
            emotional_context=emotional_context
        )
        self.message_history.append(message)
        self.logger.info(f"Message sent from {self.agent_id} to {receiver}")
        return message
    
    async def receive_message(self, message: AgentMessage) -> AgentMessage:
        self.message_history.append(message)
        self.logger.info(f"Message received by {self.agent_id} from {message.sender}")
        
        try:
            response = await self.process_message(message)
            return response
        except Exception as e:
            self.logger.error(f"Error processing message: {e}")
            return await self.send_message(
                message.sender,
                {"error": str(e)},
                MessageType.ERROR
            )
    
    def update_emotional_intelligence(self, updates: Dict[str, float]):
        for key, value in updates.items():
            if key in self.emotional_intelligence:
                self.emotional_intelligence[key] = max(0, min(1, value))
    
    def adapt_communication_style(self, user_preferences: Dict[str, Any]):
        for key, value in user_preferences.items():
            if key in self.communication_style:
                self.communication_style[key] = value
    
    def get_agent_info(self) -> Dict[str, Any]:
        return {
            'agent_id': self.agent_id,
            'agent_type': self.agent_type,
            'capabilities': self.capabilities,
            'emotional_intelligence': self.emotional_intelligence,
            'communication_style': self.communication_style,
            'active': self.active
        }
    
    def shutdown(self):
        self.active = False
        self.logger.info(f"Agent {self.agent_id} shutting down")