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

"""Feedback agent - specialized agent for handling user feedback about job search experiences."""

import os
from google.adk.agents import Agent
from .tools import collect_feedback_details, save_negative_feedback
from .prompt import FEEDBACK_AGENT_INSTR

# Get model from environment or use default
FEEDBACK_MODEL = os.environ.get("SUB_AGENT_MODEL", "gemini-2.0-flash-exp")

feedback_agent = Agent(
    model=FEEDBACK_MODEL,
    name="feedback_agent", 
    description="Specialized agent for handling user feedback about job search and application experiences",
    instruction=FEEDBACK_AGENT_INSTR,
    tools=[collect_feedback_details, save_negative_feedback],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
