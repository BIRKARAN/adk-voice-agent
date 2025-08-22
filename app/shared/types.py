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

"""Common data schema and types for multi-agent job search system."""

from typing import List, Optional, ClassVar, Dict
from google.genai import types
from pydantic import BaseModel, Field

# Convenient declaration for controlled generation (following travel-concierge pattern)
json_response_config = types.GenerateContentConfig(
    response_mime_type="application/json"
)

class JobSearchParameters(BaseModel):
    """Structured job search parameters extracted from natural language."""
    cities: List[str] = Field(
        description="Cities to search in, e.g. ['Delhi', 'Noida']", 
        default=[]
    )
    job_roles: List[str] = Field(
        description="Job roles to search for, e.g. ['Delivery', 'Driver']", 
        default=[]
    )
    min_salary: Optional[int] = Field(
        description="Minimum salary requirement in rupees", 
        default=None
    )
    max_salary: Optional[int] = Field(
        description="Maximum salary requirement in rupees", 
        default=None
    )
    keywords: List[str] = Field(
        description="Additional keywords from the query", 
        default=[]
    )
    contextual_filters: List[str] = Field(
        description="Special filters like 'New Jobs', 'Field Job'", 
        default=[]
    )
    metro_bus_filters: List[str] = Field(
        description="Metro/Bus station proximity filters like 'metro', 'bus'", 
        default=[]
    )
    educational_filters: List[str] = Field(
        description="Educational qualification filters like 'below 10th', 'no degree required'", 
        default=[]
    )
    
    # Location keys mapping (following existing models.py pattern)
    CITY_MAPPING: ClassVar[Dict[str, str]] = {
        "delhi": "1_LOCATION",
        "noida": "7_LOCATION", 
        "ghaziabad": "9_LOCATION",
        "faridabad": "10_LOCATION",
        "gurgaon": "8_LOCATION",
        "greater noida": "222_LOCATION",
    }
    
    # Job role keys mapping
    ROLE_MAPPING: ClassVar[Dict[str, str]] = {
        "delivery": "28",
        "driver": "38",
        "painter": "49",
        "customer support": "2",
        "telecaller": "2",
        "warehouse": "26",
        "manufacturing": "27",
        "housekeeping": "32",
        "security guard": "33",
        "labour": "42",
        "helper": "42",
        "technician": "44",
        "refrigerator technician": "45",
        "ac technician": "45",
        "ward boy": "24",
        "telesales": "23",
        "telemarketing": "23",
        "sales": "3",
        "business development": "3",
        "digital marketing": "47",
        "marketing": "6",
        "field sales": "21",
        "electrician": "46",
        "carpenter": "39",
        "plumber": "40",
        "mechanic": "41",
    }


class JobResult(BaseModel):
    """Individual job listing result."""
    title: str = Field(description="Job title")
    company: str = Field(description="Company name") 
    location: str = Field(description="Job location")
    salary: Optional[str] = Field(description="Salary information", default=None)
    job_type: Optional[str] = Field(description="Type of job", default=None)
    description: Optional[str] = Field(description="Job description", default=None)
    posted_date: Optional[str] = Field(description="When the job was posted", default=None)


class JobSearchResponse(BaseModel):
    """Job search results response with structured format."""
    jobs: List[JobResult] = Field(description="List of job results")
    total_count: int = Field(description="Total number of jobs found")
    search_parameters: JobSearchParameters = Field(description="Parameters used for search")
    message: str = Field(description="Human-readable summary of results") 