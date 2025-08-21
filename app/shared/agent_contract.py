"""
Agent Contract Interface for Multi-Agent Communication

This module defines the base protocol for communication between agents
in the multi-agent system, enabling the Root Agent to delegate tasks
to specialized agents like Job Search Agent.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pydantic import BaseModel
from enum import Enum


class AgentRequestType(str, Enum):
    """Types of requests that can be sent between agents"""
    JOB_SEARCH = "job_search"
    CALENDAR = "calendar"
    PROFILE = "profile"
    APPLICATION = "application"


class AgentRequest(BaseModel):
    """Standard request format for inter-agent communication"""
    request_type: AgentRequestType
    parameters: Dict[str, Any]
    user_query: str
    session_id: str
    metadata: Optional[Dict[str, Any]] = None


class AgentResponse(BaseModel):
    """Standard response format for inter-agent communication"""
    success: bool
    data: Optional[Dict[str, Any]] = None
    message: str
    error_code: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class SpecializedAgent(ABC):
    """Base class for all specialized agents in the system"""
    
    @abstractmethod
    async def handle_request(self, request: AgentRequest) -> AgentResponse:
        """
        Handle a request from the Root Agent
        
        Args:
            request: AgentRequest containing the task details
            
        Returns:
            AgentResponse with the result or error information
        """
        pass
    
    @abstractmethod
    def get_supported_request_types(self) -> list[AgentRequestType]:
        """
        Return list of request types this agent can handle
        
        Returns:
            List of AgentRequestType enums
        """
        pass
    
    @property
    @abstractmethod
    def agent_name(self) -> str:
        """Return the unique name of this agent"""
        pass


class AgentRegistry:
    """Registry for managing specialized agents"""
    
    def __init__(self):
        self._agents: Dict[str, SpecializedAgent] = {}
        self._request_type_mapping: Dict[AgentRequestType, str] = {}
    
    def register_agent(self, agent: SpecializedAgent) -> None:
        """Register a specialized agent"""
        self._agents[agent.agent_name] = agent
        for request_type in agent.get_supported_request_types():
            self._request_type_mapping[request_type] = agent.agent_name
    
    def get_agent_for_request(self, request_type: AgentRequestType) -> Optional[SpecializedAgent]:
        """Get the appropriate agent for a request type"""
        agent_name = self._request_type_mapping.get(request_type)
        if agent_name:
            return self._agents.get(agent_name)
        return None
    
    def list_agents(self) -> Dict[str, SpecializedAgent]:
        """Get all registered agents"""
        return self._agents.copy()


# Global agent registry instance
agent_registry = AgentRegistry() 