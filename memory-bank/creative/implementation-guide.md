# Implementation Guide: Multi-Agent Job Search System

## Overview
This guide provides concrete implementation steps based on the architectural decisions following travel-concierge patterns.

## Phase 1: Folder Structure Setup

### Create Sub-Agents Directory Structure
```bash
mkdir -p app/sub_agents/job_search
mkdir -p app/sub_agents/calendar
touch app/sub_agents/__init__.py
touch app/sub_agents/job_search/__init__.py
touch app/sub_agents/job_search/agent.py
touch app/sub_agents/job_search/prompt.py
touch app/sub_agents/job_search/tools.py
touch app/sub_agents/calendar/__init__.py
touch app/sub_agents/calendar/agent.py
touch app/sub_agents/calendar/prompt.py
touch app/sub_agents/calendar/tools.py
```

### Update Shared Types
```python
# app/shared/types.py
from google.genai import types
from pydantic import BaseModel, Field
from typing import List, Optional

# Convenient declaration for controlled generation
json_response_config = types.GenerateContentConfig(
    response_mime_type="application/json"
)

class JobSearchParameters(BaseModel):
    """Structured job search parameters extracted from natural language."""
    cities: List[str] = Field(description="Cities to search in, e.g. ['Delhi', 'Noida']")
    job_roles: List[str] = Field(description="Job roles to search for, e.g. ['Delivery', 'Driver']")
    min_salary: Optional[int] = Field(description="Minimum salary requirement in rupees")
    max_salary: Optional[int] = Field(description="Maximum salary requirement in rupees")
    keywords: List[str] = Field(description="Additional keywords from the query")
    contextual_filters: List[str] = Field(description="Special filters like 'New Jobs', 'Field Job'")

class JobResult(BaseModel):
    """Individual job listing result."""
    title: str = Field(description="Job title")
    company: str = Field(description="Company name")
    location: str = Field(description="Job location")
    salary: Optional[str] = Field(description="Salary information")
    job_type: Optional[str] = Field(description="Type of job")
    description: Optional[str] = Field(description="Job description")

class JobSearchResponse(BaseModel):
    """Job search results response."""
    jobs: List[JobResult] = Field(description="List of job results")
    total_count: int = Field(description="Total number of jobs found")
    search_parameters: JobSearchParameters = Field(description="Parameters used for search")
```

## Phase 2: Calendar Agent Extraction

### Extract Calendar Agent
```python
# app/sub_agents/calendar/agent.py
import os
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import (
    create_event,
    delete_event, 
    edit_event,
    list_events
)
from .prompt import CALENDAR_AGENT_INSTR

CALENDAR_MODEL = os.environ.get("SUB_AGENT_MODEL", "gemini-2.0-flash-exp")

calendar_agent = Agent(
    model=CALENDAR_MODEL,
    name="calendar_agent",
    description="Specialized agent for calendar management and scheduling operations",
    instruction=CALENDAR_AGENT_INSTR,
    tools=[
        list_events,
        create_event,
        edit_event,
        delete_event,
    ],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
```

### Calendar Prompt
```python
# app/sub_agents/calendar/prompt.py
CALENDAR_AGENT_INSTR = """
You are a specialized calendar management agent that handles scheduling operations.
You can perform calendar operations directly using these tools:
- `list_events`: Show events from calendar for a specific time period
- `create_event`: Add a new event to calendar 
- `edit_event`: Edit an existing event (change title or reschedule)
- `delete_event`: Remove an event from calendar

Always be concise and only return the information requested.
Never show raw tool outputs to the user.
"""
```

## Phase 3: Job Search Agent Implementation

### Job Search Agent
```python
# app/sub_agents/job_search/agent.py
import os
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.agent_tool import AgentTool
from app.shared.types import JobSearchResponse, json_response_config
from .tools import search_jobs
from .prompt import JOB_SEARCH_AGENT_INSTR

JOB_SEARCH_MODEL = os.environ.get("SUB_AGENT_MODEL", "gemini-2.0-flash-exp")

job_search_agent = Agent(
    model=JOB_SEARCH_MODEL,
    name="job_search_agent", 
    description="Specialized agent for job search operations using JobHai API",
    instruction=JOB_SEARCH_AGENT_INSTR,
    tools=[search_jobs],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    output_schema=JobSearchResponse,
    output_key="job_results",
    generate_content_config=json_response_config,
)
```

### Job Search Prompt  
```python
# app/sub_agents/job_search/prompt.py
JOB_SEARCH_AGENT_INSTR = """
You are a specialized job search agent that helps users find jobs using the JobHai API.

You can extract job search criteria from natural language queries and search for relevant jobs.

Supported search parameters:
- Cities: Delhi, Noida, Ghaziabad, Faridabad, Gurgaon, Greater Noida
- Job Roles: Delivery, Driver, Customer Support, Sales, Technician, etc.
- Salary: Minimum salary requirements (e.g., "above 10000", "more than ₹15000")
- Keywords: Any additional keywords from the user query
- Contextual Filters: "New Jobs", "Field Job", etc.

When user asks for job search:
1. Extract relevant parameters from their query
2. Use the `search_jobs` tool to find matching jobs
3. Present results in a clear, organized format
4. Always include job title, company, location, and salary when available

Be conversational and helpful in presenting job search results.
"""
```

## Phase 4: JobHai API Integration

### Job Search Tool
```python
# app/sub_agents/job_search/tools.py
import os
import requests
from typing import Dict, List, Any
from google.adk.tools import ToolContext
from app.shared.models import JobSearchParameters, APIConfig

class JobHaiService:
    """JobHai API integration service."""
    
    def __init__(self):
        self.config = APIConfig()
    
    def search_jobs(self, parameters: JobSearchParameters) -> Dict[str, Any]:
        """Search for jobs using JobHai API."""
        try:
            url = f"{self.config.base_url}{self.config.endpoint}"
            headers = self.config.get_headers()
            payload = self._build_request_payload(parameters)
            
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            return self._format_response(data, parameters)
            
        except requests.exceptions.Timeout:
            return {"error": "API request timed out. Please try again."}
        except requests.exceptions.RequestException as e:
            return {"error": f"API request failed: {str(e)}"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def _build_request_payload(self, params: JobSearchParameters) -> Dict[str, Any]:
        """Build JobHai API request payload from parameters."""
        # Implementation based on existing models.py structure
        # Convert natural language parameters to API format
        pass
    
    def _format_response(self, data: Dict[str, Any], params: JobSearchParameters) -> Dict[str, Any]:
        """Format API response for agent consumption."""
        # Extract job listings from API response
        # Format according to JobSearchResponse schema
        pass

# Tool function for ADK integration
def search_jobs(context: ToolContext, query: str) -> str:
    """Search for jobs based on user query."""
    service = JobHaiService()
    
    # Extract parameters from query (simplified for now)
    # In full implementation, use LLM to parse query
    parameters = JobSearchParameters()
    
    result = service.search_jobs(parameters)
    
    if "error" in result:
        return f"Sorry, I encountered an error: {result['error']}"
    
    return f"Found {result.get('total_count', 0)} jobs matching your criteria."
```

## Phase 5: Root Agent Refactor

### Updated Root Agent
```python
# app/jarvis/agent.py (refactored)
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from app.sub_agents.calendar.agent import calendar_agent
from app.sub_agents.job_search.agent import job_search_agent

root_agent = Agent(
    name="jarvis",
    model="gemini-2.0-flash-exp", 
    description="Multi-agent orchestrator for job search and calendar operations",
    instruction="""
    You are Jarvis, a helpful assistant that coordinates between specialized agents.
    
    You can help with:
    - Job searching: Use the job_search_agent for finding jobs, salary queries, job applications
    - Calendar management: Use the calendar_agent for scheduling, events, appointments
    
    When user asks about:
    - Finding jobs, salary, job roles, career opportunities → Transfer to job_search_agent
    - Calendar events, scheduling, appointments, meetings → Transfer to calendar_agent
    
    Always transfer to the appropriate specialized agent based on user intent.
    Be helpful and conversational while coordinating between agents.
    """,
    sub_agents=[
        job_search_agent,
        calendar_agent,
    ],
)
```

## Implementation Order

1. **Folder Structure** - Create directory structure and `__init__.py` files
2. **Shared Types** - Define Pydantic schemas in `app/shared/types.py`
3. **Calendar Agent** - Extract existing calendar functionality
4. **Job Search Tool** - Implement JobHai API integration
5. **Job Search Agent** - Create specialized agent with structured output
6. **Root Agent** - Refactor to use sub_agents pattern
7. **Testing** - Validate each component individually then end-to-end

## Key Implementation Notes

- Follow exact travel-concierge patterns for consistency
- Use `AgentTool` wrappers for sub-agents
- Implement structured output schemas for predictable responses  
- Use simple error handling with try-catch blocks
- Test each component incrementally
- Maintain backward compatibility during migration

This implementation follows proven ADK patterns and should integrate seamlessly with your existing system. 