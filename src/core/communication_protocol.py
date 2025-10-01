from typing import Dict, Any, List, Optional, Callable
from collections import defaultdict
import asyncio
import json
from datetime import datetime
from .base_agent import AgentMessage, MessageType, EmotionalState


class CommunicationHub:
    def __init__(self):
        self.agents: Dict[str, Any] = {}
        self.message_queue: asyncio.Queue = asyncio.Queue()
        self.subscribers: Dict[str, List[Callable]] = defaultdict(list)
        self.conversation_threads: Dict[str, List[AgentMessage]] = {}
        self.active = True
        
    async def register_agent(self, agent_id: str, agent_instance: Any):
        self.agents[agent_id] = agent_instance
        print(f"Agent {agent_id} registered with Communication Hub")
    
    async def unregister_agent(self, agent_id: str):
        if agent_id in self.agents:
            del self.agents[agent_id]
            print(f"Agent {agent_id} unregistered from Communication Hub")
    
    async def route_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        if message.receiver not in self.agents:
            return AgentMessage(
                sender="communication_hub",
                receiver=message.sender,
                message_type=MessageType.ERROR,
                content={"error": f"Agent {message.receiver} not found"}
            )
        
        receiver_agent = self.agents[message.receiver]
        response = await receiver_agent.receive_message(message)
        
        thread_id = f"{message.sender}_{message.receiver}_{datetime.now().date()}"
        if thread_id not in self.conversation_threads:
            self.conversation_threads[thread_id] = []
        self.conversation_threads[thread_id].extend([message, response])
        
        await self._notify_subscribers(message.receiver, response)
        
        return response
    
    async def broadcast_message(self, sender: str, content: Any, 
                              message_type: MessageType = MessageType.NOTIFICATION,
                              exclude_agents: List[str] = None):
        exclude_agents = exclude_agents or []
        responses = []
        
        for agent_id, agent in self.agents.items():
            if agent_id != sender and agent_id not in exclude_agents:
                message = AgentMessage(
                    sender=sender,
                    receiver=agent_id,
                    message_type=message_type,
                    content=content
                )
                response = await self.route_message(message)
                responses.append(response)
        
        return responses
    
    async def orchestrate_collaboration(self, task: Dict[str, Any], 
                                       required_agents: List[str]) -> Dict[str, Any]:
        collaboration_result = {
            'task': task,
            'responses': {},
            'consensus': None,
            'timestamp': datetime.now()
        }
        
        for agent_id in required_agents:
            if agent_id in self.agents:
                message = AgentMessage(
                    sender="orchestrator",
                    receiver=agent_id,
                    message_type=MessageType.REQUEST,
                    content=task
                )
                response = await self.route_message(message)
                collaboration_result['responses'][agent_id] = response.content
        
        collaboration_result['consensus'] = await self._build_consensus(
            collaboration_result['responses']
        )
        
        return collaboration_result
    
    async def _build_consensus(self, responses: Dict[str, Any]) -> Dict[str, Any]:
        consensus = {
            'agreed_points': [],
            'disagreements': [],
            'recommendations': [],
            'confidence': 0.0
        }
        
        if not responses:
            return consensus
        
        all_recommendations = []
        for agent_id, response in responses.items():
            if isinstance(response, dict):
                if 'recommendations' in response:
                    all_recommendations.extend(response['recommendations'])
                if 'confidence' in response:
                    consensus['confidence'] += response.get('confidence', 0)
        
        if responses:
            consensus['confidence'] /= len(responses)
        
        consensus['recommendations'] = list(set(all_recommendations))
        
        return consensus
    
    def subscribe(self, agent_id: str, callback: Callable):
        self.subscribers[agent_id].append(callback)
    
    async def _notify_subscribers(self, agent_id: str, message: AgentMessage):
        if agent_id in self.subscribers:
            for callback in self.subscribers[agent_id]:
                asyncio.create_task(callback(message))
    
    def get_conversation_history(self, thread_id: str) -> List[AgentMessage]:
        return self.conversation_threads.get(thread_id, [])
    
    def get_all_agents(self) -> List[str]:
        return list(self.agents.keys())
    
    async def shutdown(self):
        self.active = False
        for agent in self.agents.values():
            agent.shutdown()
        print("Communication Hub shutting down")


class MessageRouter:
    def __init__(self, hub: CommunicationHub):
        self.hub = hub
        self.routing_rules: Dict[str, Callable] = {}
        self.priority_queue: List[AgentMessage] = []
        
    def add_routing_rule(self, pattern: str, handler: Callable):
        self.routing_rules[pattern] = handler
    
    async def route_by_capability(self, message: AgentMessage, 
                                 required_capability: str) -> Optional[AgentMessage]:
        capable_agents = []
        
        for agent_id, agent in self.hub.agents.items():
            if hasattr(agent, 'capabilities') and required_capability in agent.capabilities:
                capable_agents.append(agent_id)
        
        if not capable_agents:
            return None
        
        best_agent = capable_agents[0]
        message.receiver = best_agent
        return await self.hub.route_message(message)
    
    async def route_by_expertise(self, message: AgentMessage, 
                                domain: str) -> Optional[AgentMessage]:
        expertise_map = {
            'coding': ['coding_mentor', 'technical_advisor'],
            'psychology': ['psychology_expert', 'communication_coach'],
            'business': ['business_strategist', 'entrepreneur_mentor'],
            'personal': ['mindset_coach', 'personal_development'],
            'content': ['content_creator', 'youtube_specialist']
        }
        
        if domain in expertise_map:
            for agent_id in expertise_map[domain]:
                if agent_id in self.hub.agents:
                    message.receiver = agent_id
                    return await self.hub.route_message(message)
        
        return None