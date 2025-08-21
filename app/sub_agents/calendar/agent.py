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

"""Calendar agent - specialized agent for calendar management and scheduling operations."""

import os
from google.adk.agents import Agent
from .tools import (
    create_event,
    delete_event,
    edit_event,
    list_events
)
from .prompt import CALENDAR_AGENT_INSTR

# Get model from environment or use default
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