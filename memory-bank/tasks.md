# Task: Multi-Agent Job Search System Implementation

## Description
Build a multi-agent system using Google ADK where a Root Agent orchestrates workflow and delegates tasks to specialized agents, starting with a Job Search Agent that integrates with an existing job search API. The system should support natural language queries like "find me delivery jobs in Delhi with salary > 10000" and route them to appropriate specialized agents.

## Complexity
Level: 3
Type: Intermediate Feature

## Technology Stack
- Framework: Google ADK (Agent Development Kit) v0.5.0
- Build Tool: Python setuptools/pip
- Language: Python 3.8+
- HTTP Client: httpx (already in requirements.txt)
- API Integration: REST API calls to job search service
- Storage: In-memory session management (existing ADK pattern)

## Technology Validation Checkpoints
- [x] Project initialization command verified
- [x] Required dependencies identified and installed
- [x] Build configuration validated
- [x] Hello world verification completed
- [x] Test build passes successfully

## Status  
- [x] Initialization complete
- [x] Planning complete
- [x] Technology validation complete
- [x] Creative phase complete
- [x] Folder structure setup complete
- [x] Root Agent refactor complete
- [x] Job Search Agent implementation complete
- [x] API integration complete
- [x] Root agent routing instructions complete
- [x] Job search parameter extraction complete
- [x] Multi-agent system implementation complete
- [x] End-to-end testing complete
- [x] All validation tests passed (100% success rate)

## Implementation Plan

### Phase 1: Architecture Setup
1. Create Sub-Agents Folder Structure
   - Follow travel-concierge pattern with sub_agents directory
   - Extract calendar agent to dedicated folder
   - Set up job search agent structure

2. Refactor Root Agent (Jarvis → Multi-Agent Orchestrator)
   - Extract calendar functionality to dedicated Calendar Agent
   - Transform into routing/orchestration agent using ADK sub_agents pattern
   - Add simple natural language routing instructions (no complex intent parsing)
   - Use LLM-powered delegation based on conversation context

### Phase 2: Job Search Agent Implementation  
1. Create Job Search Agent Structure
   - Implement agent in `app/sub_agents/job_search/agent.py`
   - Create job search tools following travel-concierge pattern
   - Use structured output schemas for parameter extraction

2. API Integration Module
   - Create simple HTTP client following travel-concierge places.py pattern
   - Use requests library with basic error handling
   - Implement request builder for JobHai API format
   - Handle authentication with JWT token

3. Natural Language Processing
   - Root agent: Simple natural language routing instructions (following travel-concierge pattern)
   - Job search agent: LLM-powered parameter extraction with structured output schemas
   - No explicit intent parsing needed - rely on LLM understanding of routing rules

### Phase 3: Integration & Testing
1. Agent Communication Integration
   - Refactor Root Agent to use ADK sub_agents pattern
   - Test natural language routing instructions
   - Validate sub-agent delegation and response handling

2. End-to-End Testing
   - Test natural language queries
   - Validate API integration
   - Verify response formatting
   - Performance testing

## Creative Phases Required
- [x] Agent Contract Design - ADK sub_agents pattern with AgentTool wrappers
- [x] Root Agent Architecture - Sub-agents folder structure following travel-concierge
- [x] Natural Language Processing - Simple routing instructions + structured schemas (no complex intent parsing)  
- [x] API Integration Architecture - Simple HTTP client with basic error handling

## Dependencies
- google-adk==0.5.0 (existing)
- httpx (existing in requirements.txt)
- pydantic (existing) for data models
- python-dotenv (existing) for configuration

## Challenges & Mitigations
- **Challenge**: Transforming single-purpose agent into multi-agent orchestrator
  **Mitigation**: Incremental refactor, maintain backward compatibility with calendar functions

- **Challenge**: Dynamic API parameter mapping from natural language
  **Mitigation**: Use LLM-powered extraction with structured output schemas (travel-concierge pattern)

- **Challenge**: Error handling across distributed agents
  **Mitigation**: Implement proper exception propagation and fallback mechanisms

- **Challenge**: Maintaining session state across agent calls
  **Mitigation**: Leverage existing ADK session management, pass context through agent calls

## Future Extensibility
- Agent contract designed to support additional agents (ApplyJobAgent, ProfileEditAgent, FeedbackAgent)
- Modular architecture allows easy addition of new specialized agents
- Natural language routing can be extended for new agent capabilities 