# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Job search agent - specialized agent for job search operations using JobHai API."""

import os
from google.adk.agents import Agent
from .tools import search_jobs
from .prompt import JOB_SEARCH_AGENT_INSTR

# Get model from environment or use default
JOB_SEARCH_MODEL = os.environ.get("SUB_AGENT_MODEL", "gemini-2.0-flash-exp")

job_search_agent = Agent(
    model=JOB_SEARCH_MODEL,
    name="job_search_agent", 
    description="Specialized agent for job search operations using JobHai API",
    instruction=JOB_SEARCH_AGENT_INSTR,
    tools=[search_jobs],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
) 