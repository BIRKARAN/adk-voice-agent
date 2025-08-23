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

"""Job application agent - specialized agent for job application operations using JobHai API."""

import os
from google.adk.agents import Agent
from .tools import apply_for_job
from .prompt import JOB_APPLICATION_AGENT_INSTR

# Get model from environment or use default
JOB_APPLICATION_MODEL = os.environ.get("SUB_AGENT_MODEL", "gemini-2.0-flash-exp")

job_application_agent = Agent(
    model=JOB_APPLICATION_MODEL,
    name="job_application_agent", 
    description="Specialized agent for job application operations using JobHai API",
    instruction=JOB_APPLICATION_AGENT_INSTR,
    tools=[apply_for_job],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
