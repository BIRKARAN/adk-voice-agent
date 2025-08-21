# Project Brief: ADK Multi-Agent Voice System

## Project Overview
A Google ADK-powered voice agent system that provides intelligent job search and career management services through a multi-agent architecture. The system transforms from a single-purpose calendar agent into a sophisticated orchestrator managing specialized job-related agents.

## Core Objectives
1. **Multi-Agent Architecture**: Implement agent orchestration pattern for scalable service delivery
2. **Job Search Integration**: Connect with JobHai API for comprehensive job search capabilities  
3. **Natural Language Processing**: Handle conversational job search queries
4. **Extensible Design**: Create foundation for additional career-related agents

## Target Users
- Job seekers looking for employment opportunities
- Users needing career guidance and job application assistance
- Professionals managing their job search workflow

## Key Features

### Immediate (Phase 1)
- **Root Agent Orchestration**: Route user requests to appropriate specialized agents
- **Job Search Agent**: Search jobs by location, role, salary, and other criteria
- **Natural Query Processing**: Handle requests like "find delivery jobs in Delhi above ₹15000"
- **Calendar Integration**: Maintain existing calendar management capabilities

### Future Phases
- **Job Application Agent**: Automated job application submission
- **Profile Management Agent**: Resume and profile optimization
- **Interview Scheduling Agent**: Coordinate interview appointments
- **Feedback Collection Agent**: Gather and analyze job search feedback

## Technical Foundation
- **Platform**: Google ADK (Agent Development Kit) v0.5.0
- **Interface**: Voice and text through WebSocket connections
- **Architecture**: Multi-agent system with orchestration layer
- **API Integration**: REST API integration with JobHai job search service

## Success Metrics
1. **Functional**: Successful job search queries with relevant results
2. **User Experience**: Natural conversation flow with multi-turn interactions
3. **Performance**: Sub-2-second response times for job search queries
4. **Extensibility**: Easy addition of new specialized agents

## Business Value
- **For Job Seekers**: Streamlined job search with conversational interface
- **For System**: Scalable architecture supporting multiple career services
- **For Platform**: Demonstration of ADK's multi-agent capabilities

## Project Scope
**In Scope**: Root agent orchestration, job search agent, API integration, natural language processing for job queries
**Out of Scope**: Job application submission, profile creation, payment processing, employer-side features

## Risk Considerations
- **API Dependency**: Reliance on external JobHai API availability and stability
- **Architecture Complexity**: Managing state and communication across multiple agents
- **Natural Language Processing**: Accurately parsing diverse job search queries
- **Performance**: Maintaining response times with agent orchestration overhead 