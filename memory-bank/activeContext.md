# Active Context: Multi-Agent Job Search System

## Current Focus
Building a multi-agent system using Google ADK to transform the existing single-purpose Jarvis agent into a multi-agent orchestrator with specialized job search capabilities.

## Active Development Phase
**CREATIVE MODE COMPLETE** - Ready for implementation following travel-concierge patterns

## Key Context Elements

### Current System State
- **Existing Agent**: Jarvis agent with calendar management tools
- **Architecture**: Single agent with direct tool integration
- **Technology**: Google ADK v0.5.0, FastAPI backend, WebSocket communication
- **Session Management**: In-memory session service with live request queues

### Target Architecture
- **Root Agent**: Orchestrator that routes requests to specialized agents
- **Job Search Agent**: First specialized agent for job search API integration
- **Future Agents**: ApplyJob, ProfileEdit, Feedback agents (extensible design)

### Critical Requirements
1. **API Integration**: JobHai API with specific headers and authentication
2. **Natural Language Processing**: Simple routing instructions + structured parameter extraction (no complex intent parsing)
3. **Agent Communication**: ADK sub_agents pattern following travel-concierge
4. **Backward Compatibility**: Maintain existing calendar functionality

### Technology Decisions
- **HTTP Client**: requests library (following travel-concierge pattern)
- **Data Models**: Pydantic for request/response validation
- **Authentication**: JWT token management for API calls
- **Communication**: ADK sub_agents pattern with natural language routing
- **Intent Parsing**: No explicit parsing - rely on LLM understanding routing instructions

## Current File Structure Impact
```
app/
├── agents/
│   ├── root/          # New orchestrator agent (replaces jarvis)
│   ├── job_search/    # New job search agent
│   └── calendar/      # Extracted calendar agent
├── jarvis/            # Legacy - to be refactored
├── shared/
│   ├── agent_contract/  # New agent communication protocol
│   └── models/         # Shared data models
```

## Immediate Next Steps
1. Create sub_agents folder structure following travel-concierge pattern
2. Extract calendar functionality to dedicated calendar agent
3. Implement job search agent with structured output schemas
4. Create JobHai API integration tool using simple requests pattern
5. Refactor root agent with natural language routing instructions (no complex intent parsing) 