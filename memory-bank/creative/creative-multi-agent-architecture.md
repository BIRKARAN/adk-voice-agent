📌 CREATIVE PHASE START: Multi-Agent Job Search Architecture
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# ARCHITECTURAL DESIGN DECISIONS

## DECISION 1: Multi-Agent Communication Pattern

### 1️⃣ PROBLEM
**Description**: Implement agent communication following Google ADK patterns
**Requirements**: 
- Root agent delegates to specialized agents
- Follow proven ADK multi-agent patterns
- Maintain session context across agents
- Support structured responses

**Constraints**: Must follow travel-concierge patterns, use ADK built-in capabilities

### 2️⃣ OPTIONS
**Option A**: Custom agent registry with direct calls
**Option B**: ADK sub_agents with AgentTool pattern
**Option C**: Message queue system

### 3️⃣ ANALYSIS
| Criterion | Custom Registry | ADK Pattern | Message Queue |
|-----------|----------------|-------------|---------------|
| ADK Alignment | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| Simplicity | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Proven Pattern | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Session Management | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

**Key Insights**:
- Travel-concierge uses `sub_agents` parameter with `AgentTool` wrappers
- ADK handles session context automatically between sub-agents
- Proven pattern with minimal custom code required

### 4️⃣ DECISION
**Selected**: Option B: ADK sub_agents with AgentTool pattern
**Rationale**: Follows proven travel-concierge pattern, leverages ADK capabilities

### 5️⃣ IMPLEMENTATION NOTES
- Root agent declares sub-agents in `sub_agents=[]` parameter
- Each specialized agent wrapped with `AgentTool(agent=job_search_agent)`
- Use `disallow_transfer_to_parent=True` for focused sub-agents
- Leverage structured output schemas for predictable responses

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## DECISION 2: Root Agent Architecture Design

### 1️⃣ PROBLEM
**Description**: Separate job search functionality from calendar agent
**Requirements**:
- Independent folder structure for job-related agents
- Maintain calendar functionality 
- Clean separation of concerns
- Follow travel-concierge folder patterns

**Constraints**: Must not break existing calendar functionality, follow ADK patterns

### 2️⃣ OPTIONS
**Option A**: Single agents folder with mixed functionality
**Option B**: Separate sub_agents folder structure like travel-concierge
**Option C**: Completely separate projects

### 3️⃣ ANALYSIS
| Criterion | Mixed Folder | Sub-agents Structure | Separate Projects |
|-----------|--------------|---------------------|-------------------|
| Organization | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Maintainability | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| ADK Pattern | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Development Speed | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |

**Key Insights**:
- Travel-concierge uses clear folder separation: `sub_agents/booking/`, `sub_agents/planning/`
- Each domain gets dedicated folder with agent.py and prompt.py
- Shared libraries for common functionality

### 4️⃣ DECISION
**Selected**: Option B: Sub-agents folder structure
**Rationale**: Follows proven pattern, enables clean separation, scalable for future agents

### 5️⃣ IMPLEMENTATION NOTES
- Create `app/sub_agents/` directory structure
- Job search: `app/sub_agents/job_search/agent.py`
- Calendar: `app/sub_agents/calendar/agent.py` (extracted from jarvis)
- Each folder contains: `agent.py`, `prompt.py`, `tools.py`
- Shared utilities in `app/shared/`

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## DECISION 3: Natural Language Processing Design

### 1️⃣ PROBLEM
**Description**: Extract job search parameters from natural language
**Requirements**:
- Parse cities, job roles, salary from user queries
- Follow travel-concierge NLP patterns
- Use structured output schemas
- Handle conversational follow-ups

**Constraints**: Must integrate with existing JobHai API parameters

### 2️⃣ OPTIONS
**Option A**: Rule-based regex parsing
**Option B**: Travel-concierge pattern with structured prompts + Pydantic schemas
**Option C**: Custom LLM fine-tuning

### 3️⃣ ANALYSIS
| Criterion | Rule-based | ADK Pattern | Custom LLM |
|-----------|-----------|-------------|------------|
| ADK Alignment | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Flexibility | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Development Speed | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| Proven Pattern | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |

**Key Insights**:
- Travel-concierge uses simple natural language routing instructions for root agent
- No explicit intent parsing - relies on LLM understanding of routing rules
- Sub-agents use structured prompts with Pydantic schemas for parameter extraction
- Root agent: "If user asks about X → transfer to agent Y"

### 4️⃣ DECISION
**Selected**: Option B: ADK pattern with natural language routing + structured schemas
**Rationale**: Follows exact travel-concierge approach - simple and proven effective

### 5️⃣ IMPLEMENTATION NOTES
- Root agent: Simple routing instructions ("If user asks about jobs → transfer to job_search_agent")
- Job search agent: Structured prompts with `output_schema` for parameter extraction
- No complex intent parsing infrastructure needed
- Let LLM handle natural language understanding of routing rules

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## DECISION 4: API Integration Architecture

### 1️⃣ PROBLEM
**Description**: Integrate with JobHai API following ADK patterns
**Requirements**:
- Simple HTTP client implementation
- Basic error handling
- Follow travel-concierge tool patterns
- Handle authentication and timeouts

**Constraints**: External API dependency, must be reliable but simple

### 2️⃣ OPTIONS
**Option A**: Complex resilience patterns with circuit breakers
**Option B**: Travel-concierge pattern with requests + basic error handling
**Option C**: Raw httpx with minimal error handling

### 3️⃣ ANALYSIS
| Criterion | Complex Resilience | ADK Tool Pattern | Raw HTTP |
|-----------|-------------------|------------------|----------|
| ADK Alignment | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Simplicity | ⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Proven Pattern | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Error Handling | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |

**Key Insights**:
- Travel-concierge uses simple `requests.get()` with `response.raise_for_status()`
- Try-catch blocks for basic error handling
- Returns error messages in consistent format

### 4️⃣ DECISION
**Selected**: Option B: ADK tool pattern with requests + basic error handling
**Rationale**: Follows proven travel-concierge pattern, simple and reliable

### 5️⃣ IMPLEMENTATION NOTES
- Create job search tool following places.py pattern
- Use `requests` library with try-catch error handling
- Return structured error responses
- Include timeout configuration
- Handle authentication headers consistently

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# IMPLEMENTATION ARCHITECTURE

## Folder Structure
```
app/
├── sub_agents/
│   ├── job_search/
│   │   ├── agent.py          # Job search agent
│   │   ├── prompt.py         # Job search prompts
│   │   └── tools.py          # JobHai API integration
│   └── calendar/
│       ├── agent.py          # Extracted calendar agent
│       ├── prompt.py         # Calendar prompts
│       └── tools.py          # Calendar tools
├── shared/
│   ├── types.py              # Pydantic schemas
│   └── constants.py          # Shared constants
├── tools/
│   └── job_search_api.py     # JobHai API client
└── jarvis/
    └── agent.py              # Root orchestrator agent
```

## Agent Communication Flow
```
User Query → Root Agent → Job Search Agent → JobHai API
           ↳ Calendar Agent → Google Calendar API
```

## Key Components
1. **Root Agent**: Orchestrates using ADK `sub_agents` pattern
2. **Job Search Agent**: Specialized agent with structured output schema
3. **API Tools**: Simple HTTP client following places.py pattern
4. **Shared Types**: Pydantic schemas for job search parameters

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
�� CREATIVE PHASE END 