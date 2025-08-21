# Technical Context: Multi-Agent Job Search System

## Architecture Overview
The system implements a multi-agent architecture using Google ADK, transforming from a single-purpose calendar agent into a sophisticated orchestrator managing specialized job-related agents.

## Technology Stack

### Core Framework
- **Google ADK v0.5.0**: Primary agent development framework
- **Google GenAI v1.14.0**: Underlying AI model integration
- **Python 3.11**: Runtime environment
- **FastAPI 0.115.12**: Web application framework
- **uvicorn**: ASGI server for production deployment

### Agent Communication
- **Pydantic v2.11.4**: Data validation and serialization
- **httpx 0.28.1**: HTTP client for external API integration
- **WebSocket**: Real-time communication with clients
- **JSON**: Message serialization format

### External Integration
- **JobHai API**: External job search service
  - Base URL: `http://10.20.81.91:8083`
  - Endpoint: `/jobs/v4/get-jobs`
  - Authentication: JWT token-based
  - Protocol: REST API with JSON payloads

## Agent Architecture

### Agent Contract Interface
```python
# Core communication protocol
class AgentRequest(BaseModel):
    request_type: AgentRequestType
    parameters: Dict[str, Any]
    user_query: str
    session_id: str
    metadata: Optional[Dict[str, Any]]

class AgentResponse(BaseModel):
    success: bool
    data: Optional[Dict[str, Any]]
    message: str
    error_code: Optional[str]
    metadata: Optional[Dict[str, Any]]
```

### Agent Registry Pattern
- **Centralized Discovery**: Global registry for agent management
- **Type-based Routing**: Automatic routing based on request types
- **Dynamic Registration**: Runtime agent registration capability
- **Extensible Design**: Easy addition of new specialized agents

## Data Models

### Job Search Integration
- **JobSearchParameters**: Natural language query parsing results
- **JobSearchRequest**: API request structure with filters
- **JobSearchResponse**: Standardized job listing response
- **JobListing**: Individual job posting model

### API Configuration
- **Centralized Headers**: Standardized API authentication
- **Environment-agnostic**: Configuration-driven API settings
- **Security**: Token-based authentication with JWT

## Communication Patterns

### Inter-Agent Communication
- **Synchronous Calls**: Direct method invocation for agent delegation
- **Structured Messaging**: Pydantic-validated request/response pairs
- **Error Propagation**: Standardized error handling across agents
- **Session Context**: Maintained across agent boundaries

### External API Integration
- **Async HTTP**: Non-blocking API calls using httpx
- **Timeout Management**: Configurable request timeouts
- **Error Handling**: Graceful degradation for API failures
- **Response Caching**: Prepared for future performance optimization

## Natural Language Processing

### Query Parsing Strategy
- **Entity Extraction**: Cities, job roles, salary ranges
- **Intent Classification**: Job search vs. other agent capabilities
- **Parameter Mapping**: Natural language to API parameters
- **Contextual Understanding**: Multi-turn conversation support

### Mapping Configurations
- **City Mapping**: 6 major cities with location keys
- **Role Mapping**: 21 job categories with classification keys
- **Salary Mapping**: 6 salary ranges with filter keys
- **Contextual Filters**: Special job attributes (New Jobs, Field Job, etc.)

## Session Management

### ADK Integration
- **InMemorySessionService**: Session state management
- **LiveRequestQueue**: Real-time message queuing
- **User Context**: Session-based user interaction tracking
- **State Persistence**: Conversation context maintenance

### Multi-Agent State
- **Agent Context**: State sharing between specialized agents
- **Request Tracing**: Track request flow across agents
- **Error Context**: Error state propagation and recovery

## Performance Considerations

### Async Architecture
- **Non-blocking I/O**: Async/await pattern throughout
- **Concurrent Requests**: Multiple agent requests in parallel
- **Resource Management**: Proper connection pooling

### Scalability Design
- **Agent Registry**: O(1) agent discovery
- **Stateless Agents**: Horizontal scaling capability
- **Connection Pooling**: Efficient HTTP client management

## Security & Configuration

### API Security
- **JWT Authentication**: Secure token-based API access
- **Header Management**: Centralized security header configuration
- **Environment Variables**: Secure credential management

### Error Handling
- **Graceful Degradation**: Fallback mechanisms for API failures
- **Timeout Management**: Prevent hanging requests
- **Error Categorization**: Structured error reporting

## Development Workflow

### Code Organization
```
app/
├── shared/
│   ├── agent_contract.py  # Agent communication protocol
│   ├── models.py          # Data models and API structures
│   └── types/             # Type definitions
├── agents/
│   ├── root/              # Orchestrator agent
│   ├── job_search/        # Job search specialist
│   └── calendar/          # Calendar management (extracted)
└── jarvis/                # Legacy agent (to be refactored)
```

### Testing Strategy
- **Unit Testing**: Individual agent testing
- **Integration Testing**: Agent communication validation
- **API Testing**: External service integration validation
- **End-to-End Testing**: Complete user journey validation

## Future Extensibility

### Agent Addition
- **Plugin Architecture**: Easy addition of new specialized agents
- **Contract Compliance**: Standardized agent interface
- **Dynamic Discovery**: Runtime agent registration
- **Capability Expansion**: Natural language routing extension

### API Integration
- **Multiple Backends**: Support for additional job APIs
- **Service Abstraction**: API-agnostic job search interface
- **Caching Layer**: Response caching for performance
- **Rate Limiting**: API usage optimization

## Deployment Considerations

### Production Setup
- **Docker Support**: Containerized deployment (future)
- **Environment Configuration**: Multi-environment support
- **Monitoring**: Logging and metrics collection
- **Health Checks**: System health monitoring

### Scalability
- **Horizontal Scaling**: Stateless agent design
- **Load Balancing**: Multiple instance support
- **Database Integration**: Persistent storage (future enhancement)
- **Caching**: Redis integration (future optimization) 