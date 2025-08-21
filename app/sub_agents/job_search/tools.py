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

"""Job search tools for JobHai API integration."""

import os
import re
from typing import Dict, List, Any
import requests
from google.adk.tools import ToolContext
from app.shared.models import APIConfig
from app.shared.types import JobSearchParameters


class JobHaiService:
    """JobHai API integration service following travel-concierge pattern."""
    
    def __init__(self):
        self.config = APIConfig()
    
    def search_jobs(self, query: str) -> Dict[str, Any]:
        """Search for jobs using JobHai API following places.py pattern."""
        try:
            # Extract parameters from natural language query
            parameters = self._extract_parameters(query)
            
            # Build API request payload
            payload = self._build_request_payload(parameters)
            
            # Make API request
            url = f"{self.config.base_url}{self.config.endpoint}"
            headers = self.config.get_headers()
            
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            return self._format_response(data, parameters, query)
            
        except requests.exceptions.Timeout:
            return {"error": "API request timed out. Please try again."}
        except requests.exceptions.RequestException as e:
            return {"error": f"API request failed: {str(e)}"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def _extract_parameters(self, query: str) -> JobSearchParameters:
        """Extract job search parameters from natural language query."""
        query_lower = query.lower()
        parameters = JobSearchParameters()
        
        # Extract cities
        for city, key in JobSearchParameters.CITY_MAPPING.items():
            if city in query_lower:
                parameters.cities.append(city.title())
        
        # Extract job roles  
        for role, key in JobSearchParameters.ROLE_MAPPING.items():
            if role in query_lower:
                parameters.job_roles.append(role.title())
        
        # Extract salary requirements
        salary_patterns = [
            r'above.*?₹?(\d+)', r'more than.*?₹?(\d+)', r'greater than.*?₹?(\d+)',
            r'minimum.*?₹?(\d+)', r'min.*?₹?(\d+)', r'>.*?₹?(\d+)'
        ]
        for pattern in salary_patterns:
            match = re.search(pattern, query_lower)
            if match:
                parameters.min_salary = int(match.group(1))
                break
        
        # Extract contextual filters
        if 'new job' in query_lower:
            parameters.contextual_filters.append('New Jobs')
        if 'field job' in query_lower:
            parameters.contextual_filters.append('Field Job')
        
        return parameters
    
    def _build_request_payload(self, params: JobSearchParameters) -> Dict[str, Any]:
        """Build JobHai API request payload from parameters."""
        # Base payload structure from provided curl example
        payload = {
            "job_type": "near_by",
            "page": 0,
            "size": 20,
            "filter": [],
            "title_filters": None,
            "distance_filters": None,
            "contextual_filters": [
                {
                    "is_selected": False,
                    "title": "New Jobs",
                    "id": "NEW_JOBS",
                    "filter_type": "direct",
                    "show_filter": False
                },
                {
                    "is_selected": False,
                    "title": "Field job",
                    "id": "FIELD_JOB", 
                    "filter_type": "direct",
                    "show_filter": False
                }
            ],
            "bus_metro_filters": None,
            "keyword": "",
            "category": None,
            "city": None,
            "locality": "192_LOCALITY",
            "topMatchJobsOnly": False,
            "passed_filters": None
        }
        
        # Add city filter
        if params.cities:
            city_options = []
            for city in params.cities:
                key = params.CITY_MAPPING.get(city.lower())
                if key:
                    city_options.append({
                        "is_selected": True,
                        "value": city,
                        "key": key
                    })
            
            if city_options:
                payload["filter"].append({
                    "is_selected": True,
                    "header": "City",
                    "title": "City",
                    "id": "city",
                    "type": "multi_select",
                    "options": city_options
                })
        
        # Add job role filter
        if params.job_roles:
            role_options = []
            for role in params.job_roles:
                key = params.ROLE_MAPPING.get(role.lower())
                if key:
                    role_options.append({
                        "is_selected": True,
                        "value": role,
                        "key": key
                    })
            
            if role_options:
                payload["filter"].append({
                    "is_selected": True,
                    "header": "Job Role",
                    "title": "Job Role",
                    "id": "category",
                    "type": "multi_select",
                    "options": role_options
                })
        
        # Add salary filter
        if params.min_salary:
            # Find closest salary bracket
            salary_key = None
            for salary_threshold in [5000, 10000, 20000, 30000, 40000, 50000]:
                if params.min_salary <= salary_threshold:
                    salary_key = str(salary_threshold)
                    break
            
            if salary_key:
                payload["filter"].append({
                    "is_selected": True,
                    "header": "Salary",
                    "title": "Salary",
                    "id": "salary",
                    "type": "single_select",
                    "options": [{
                        "is_selected": True,
                        "value": f"More than ₹{salary_key}",
                        "key": salary_key
                    }]
                })
        
        # Update contextual filters based on parameters
        for i, cf in enumerate(payload["contextual_filters"]):
            if cf["title"] in params.contextual_filters:
                payload["contextual_filters"][i]["is_selected"] = True
        
        return payload
    
    def _format_response(self, data: Dict[str, Any], params: JobSearchParameters, original_query: str) -> Dict[str, Any]:
        """Format API response for agent consumption."""
        try:
            jobs_data = data.get("data", {}).get("jobs", [])
            jobs = []
            
            for job in jobs_data:
                jobs.append({
                    "title": job.get("job_title", "N/A"),
                    "company": job.get("company_name", "N/A"),
                    "location": job.get("job_location", "N/A"),
                    "salary": job.get("salary_range", None),
                    "job_type": job.get("job_type", None),
                    "description": job.get("job_description", "")[:200] + "..." if job.get("job_description") else None,
                    "posted_date": job.get("posted_date", None)
                })
            
            # Create summary message
            if jobs:
                cities_str = ", ".join(params.cities) if params.cities else "all locations"
                roles_str = ", ".join(params.job_roles) if params.job_roles else "all roles"
                salary_str = f" with salary above ₹{params.min_salary}" if params.min_salary else ""
                message = f"Found {len(jobs)} jobs for {roles_str} in {cities_str}{salary_str}"
            else:
                message = "No jobs found matching your criteria. Try broadening your search."
            
            return {
                "jobs": jobs,
                "total_count": len(jobs),
                "search_parameters": params.model_dump(),
                "message": message,
                "original_query": original_query
            }
            
        except Exception as e:
            return {"error": f"Failed to format response: {str(e)}"}


def search_jobs(context: ToolContext, query: str) -> str:
    """Search for jobs based on user query following travel-concierge tool pattern."""
    service = JobHaiService()
    result = service.search_jobs(query)
    
    if "error" in result:
        return f"Sorry, I encountered an error while searching for jobs: {result['error']}"
    
    jobs = result.get("jobs", [])
    message = result.get("message", "")
    
    if not jobs:
        return message
    
    # Format response for user
    response = [message, "\nHere are the job opportunities I found:\n"]
    
    for i, job in enumerate(jobs[:5], 1):  # Show top 5 jobs
        response.append(f"{i}. **{job['title']}** at {job['company']}")
        response.append(f"   📍 Location: {job['location']}")
        if job['salary']:
            response.append(f"   💰 Salary: {job['salary']}")
        if job['description']:
            response.append(f"   📝 {job['description']}")
        response.append("")
    
    if len(jobs) > 5:
        response.append(f"... and {len(jobs) - 5} more jobs available.")
    
    return "\n".join(response) 