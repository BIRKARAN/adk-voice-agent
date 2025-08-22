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
import json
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
            print(f"🔍 Start JobHai API Request Body:")
            # Extract parameters from natural language query
            parameters = self._extract_parameters(query)

            # Build API request payload
            payload = self._build_request_payload(parameters)

            # Log the request body for debugging
            print(f"🔍 JobHai API Request Body:")
            print(f"   URL: {self.config.base_url}{self.config.endpoint}")
            print(f"   Payload: {json.dumps(payload, indent=2, ensure_ascii=False)}")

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
            print(f"   Payload: {json.dumps(data, indent=2, ensure_ascii=False)}")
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

        # Extract contextual filters - more flexible matching
        # Check for new/latest/recent jobs
        if any(word in query_lower for word in ['new', 'latest', 'recent']) and \
           any(word in query_lower for word in ['job', 'jobs', 'position', 'opening', 'vacancy']):
            parameters.contextual_filters.append('New Jobs')
            
        # Check for field jobs
        field_job_keywords = ['field job', 'field jobs', 'outdoor job', 'outdoor jobs']
        for keyword in field_job_keywords:
            if keyword in query_lower:
                parameters.contextual_filters.append('Field Job')
                break

        # Extract metro/bus station filters
        metro_keywords = ['metro', 'metro station', 'subway', 'underground']
        bus_keywords = ['bus', 'bus stop', 'bus stand', 'bus station']
        
        for keyword in metro_keywords:
            if keyword in query_lower:
                parameters.metro_bus_filters.append('metro')
                break
        
        for keyword in bus_keywords:
            if keyword in query_lower:
                parameters.metro_bus_filters.append('bus')
                break

        # Extract educational qualification filters
        education_keywords = [
            'below 10th', 'below tenth', 'no degree', 'no qualification', 
            'without degree', 'no education required', '10th pass', 'school level',
            'any qualification', 'no experience needed'
        ]
        
        for keyword in education_keywords:
            if keyword in query_lower:
                parameters.educational_filters.append('below_10th')
                break

        return parameters

    def _build_request_payload(self, params: JobSearchParameters) -> Dict[str, Any]:
        """Build JobHai API request payload matching exact curl structure."""

        # Create the complete payload structure exactly as in the curl
        payload = {
            "job_type": "near_by",
            "page": 0,
            "size": 20,
            "filter": [
                {
                    "is_selected": False,
                    "header": "City",
                    "title": "City",
                    "id": "city",
                    "type": "multi_select",
                    "options": [
                        {"is_selected": False, "value": "Delhi", "key": "1_LOCATION"},
                        {"is_selected": None, "value": "Noida", "key": "7_LOCATION"},
                        {"is_selected": False, "value": "Ghaziabad", "key": "9_LOCATION"},
                        {"is_selected": None, "value": "Faridabad", "key": "10_LOCATION"},
                        {"is_selected": None, "value": "Gurgaon", "key": "8_LOCATION"},
                        {"is_selected": None, "value": "Greater Noida", "key": "222_LOCATION"}
                    ]
                },
                {
                    "is_selected": False,
                    "header": "Job Role",
                    "title": "Job Role",
                    "id": "category",
                    "type": "multi_select",
                    "options": [
                        {"is_selected": False, "value": "Delivery", "key": "28"},
                        {"is_selected": False, "value": "Driver", "key": "38"},
                        {"is_selected": False, "value": "Painter", "key": "49"},
                        {"is_selected": False, "value": "Customer Support / TeleCaller", "key": "2"},
                        {"is_selected": False, "value": "Warehouse", "key": "26"},
                        {"is_selected": False, "value": "Manufacturing", "key": "27"},
                        {"is_selected": False, "value": "Housekeeping", "key": "32"},
                        {"is_selected": False, "value": "Security Guard", "key": "33"},
                        {"is_selected": False, "value": "Labour/Helper", "key": "42"},
                        {"is_selected": False, "value": "Technician", "key": "44"},
                        {"is_selected": False, "value": "Refrigerator &AC Technician", "key": "45"},
                        {"is_selected": False, "value": "Ward Boy", "key": "24"},
                        {"is_selected": False, "value": "Telesales / Telemarketing", "key": "23"},
                        {"is_selected": False, "value": "Sales / Business Development", "key": "3"},
                        {"is_selected": False, "value": "Digital Marketing", "key": "47"},
                        {"is_selected": False, "value": "Marketing", "key": "6"},
                        {"is_selected": False, "value": "Field Sales", "key": "21"},
                        {"is_selected": False, "value": "Electrician", "key": "46"},
                        {"is_selected": False, "value": "Carpenter", "key": "39"},
                        {"is_selected": False, "value": "Plumber", "key": "40"},
                        {"is_selected": False, "value": "Mechanic", "key": "41"}
                    ]
                },
                {
                    "is_selected": False,
                    "header": "Salary",
                    "title": "Salary",
                    "id": "salary",
                    "type": "single_select",
                    "options": [
                        {"is_selected": False, "value": "More than ₹5000", "key": "5000"},
                        {"is_selected": False, "value": "More than ₹10000", "key": "10000"},
                        {"is_selected": False, "value": "More than ₹20000", "key": "20000"},
                        {"is_selected": False, "value": "More than ₹30000", "key": "30000"},
                        {"is_selected": False, "value": "More than ₹40000", "key": "40000"},
                        {"is_selected": False, "value": "More than ₹50000", "key": "50000"}
                    ]
                },
                {
                    "is_selected": False,
                    "header": "Near Bus/Metro Station",
                    "title": "Near Bus/Metro Station",
                    "id": "mobility",
                    "type": "multi_select",
                    "options": [
                        {"is_selected": False, "value": "Jobs near Metro", "key": "metro"},
                        {"is_selected": False, "value": "Jobs near Bus Stand", "key": "bus"}
                    ]
                }
            ],
            "title_filters": None,
            "distance_filters": None,
            "contextual_filters": [
                {"is_selected": False, "title": "New Jobs", "id": "NEW_JOBS", "filter_type": "direct", "show_filter": False},
                {"is_selected": False, "title": "Field job", "id": "FIELD_JOB", "filter_type": "direct", "show_filter": False},
                {"is_selected": False, "title": "Below 10th jobs", "id": "USER_EXACT_QUALIFICATION_MATCH", "filter_type": "direct", "show_filter": False},
                {"is_selected": False, "title": "Salary", "id": "salary", "filter_type": "open", "show_filter": False},
                {"is_selected": False, "title": "Job Role", "id": "category", "filter_type": "open", "show_filter": False},
                {"is_selected": False, "title": "Near Bus/Metro Station", "id": "mobility", "filter_type": "open", "show_filter": False}
            ],
            "bus_metro_filters": None,
            "keyword": "",
            "category": None,
            "city": None,
            "locality": "192_LOCALITY",
            "topMatchJobsOnly": False,
            "passed_filters": None
        }

        # Update city selections
        city_filter = payload["filter"][0]  # City filter
        city_selected = False
        for city in params.cities:
            for option in city_filter["options"]:
                if option["value"].lower() == city.lower():
                    option["is_selected"] = True
                    city_selected = True
        if city_selected:
            city_filter["is_selected"] = True

        # Update job role selections
        role_filter = payload["filter"][1]  # Job Role filter
        role_selected = False
        for role in params.job_roles:
            for option in role_filter["options"]:
                if option["value"].lower() == role.lower() or role.lower() in option["value"].lower():
                    option["is_selected"] = True
                    role_selected = True
        if role_selected:
            role_filter["is_selected"] = True

        # Update salary selection
        if params.min_salary:
            salary_filter = payload["filter"][2]  # Salary filter
            # Find closest salary bracket
            for option in salary_filter["options"]:
                salary_value = int(option["key"])
                if params.min_salary <= salary_value:
                    option["is_selected"] = True
                    salary_filter["is_selected"] = True
                    break

        # Update metro/bus station filters  
        if params.metro_bus_filters:
            metro_bus_filter = payload["filter"][3]  # Near Bus/Metro Station filter
            metro_bus_selected = False
            
            for transport_type in params.metro_bus_filters:
                for option in metro_bus_filter["options"]:
                    if transport_type == "metro" and "metro" in option["value"].lower():
                        option["is_selected"] = True
                        metro_bus_selected = True
                    elif transport_type == "bus" and "bus" in option["value"].lower():
                        option["is_selected"] = True
                        metro_bus_selected = True
            
            if metro_bus_selected:
                metro_bus_filter["is_selected"] = True

        # Update contextual filters
        for context_filter in params.contextual_filters:
            for cf in payload["contextual_filters"]:
                if context_filter.lower() in cf["title"].lower():
                    cf["is_selected"] = True

        # Update educational qualification filters
        if params.educational_filters:
            for cf in payload["contextual_filters"]:
                if cf["id"] == "USER_EXACT_QUALIFICATION_MATCH":  # Below 10th jobs
                    cf["is_selected"] = True

        return payload

    def _format_response(self, data: Dict[str, Any], params: JobSearchParameters, original_query: str) -> Dict[str, Any]:
        """Format JobHai API response for agent consumption."""
        try:
            # Check if API call was successful
            if not data.get("status", False):
                return {"error": "API call failed or returned error status"}
                
            jobs_data = data.get("data", {}).get("jobs", [])
            total_job_count = data.get("data", {}).get("job_count", 0)
            jobs = []

            for job in jobs_data:
                # Parse company info
                company_info = job.get("company", {})
                company_name = company_info.get("company_name", "N/A") if isinstance(company_info, dict) else "N/A"
                
                # Parse salary info
                salary_info = job.get("salary_html_new") or job.get("salary_srp")
                if not salary_info and job.get("min_sal") and job.get("max_sal"):
                    salary_info = f"₹{job.get('min_sal'):,} - ₹{job.get('max_sal'):,} /month"
                
                # Format job description from audio if available
                description = job.get("short_audio") or job.get("full_audio")
                if description and len(description) > 200:
                    description = description[:200] + "..."
                
                jobs.append({
                    "title": job.get("job_title", "N/A"),
                    "company": company_name,
                    "location": job.get("job_city_label") or job.get("short_job_address", "N/A"),
                    "salary": salary_info,
                    "job_type": job.get("srp_tuple_message") or job.get("job_type_location"),
                    "description": description,
                    "posted_date": job.get("posted_on"),
                    "openings": job.get("openings"),
                    "job_id": job.get("job_id"),
                    "locality": job.get("job_locality_label")
                })

            # Create summary message
            if jobs:
                cities_str = ", ".join(params.cities) if params.cities else "all locations"
                roles_str = ", ".join(params.job_roles) if params.job_roles else "all roles"
                salary_str = f" with salary above ₹{params.min_salary}" if params.min_salary else ""
                message = f"Found {len(jobs)} {roles_str} jobs in {cities_str}{salary_str} (showing top {len(jobs)} out of {total_job_count} total jobs)"
            else:
                message = "No jobs found matching your criteria. Try broadening your search parameters."

            return {
                "jobs": jobs,
                "total_count": total_job_count,
                "showing_count": len(jobs),
                "search_parameters": params.model_dump(),
                "message": message,
                "original_query": original_query
            }

        except Exception as e:
            print(f"❌ Error formatting response: {str(e)}")
            return {"error": f"Failed to format response: {str(e)}"}


def search_jobs(query: str, tool_context: ToolContext) -> str:
    """Search for jobs based on user query following travel-concierge tool pattern."""
    service = JobHaiService()
    result = service.search_jobs(query)

    if "error" in result:
        return f"Sorry, I encountered an error while searching for jobs: {result['error']}"

    jobs = result.get("jobs", [])
    message = result.get("message", "")
    total_count = result.get("total_count", 0)

    if not jobs:
        return message or "No jobs found matching your criteria. Try adjusting your search parameters."

    # Format response for user
    response = [message, "\nHere are the top job opportunities I found:\n"]

    for i, job in enumerate(jobs[:5], 1):  # Show top 5 jobs
        job_line = f"{i}. **{job['title']}** at **{job['company']}**"
        response.append(job_line)
        
        # Location with locality if available
        location = job['location']
        if job.get('locality') and job['locality'] != job['location']:
            location = f"{job['locality']}, {job['location']}"
        response.append(f"   📍 Location: {location}")
        
        # Salary information
        if job.get('salary'):
            response.append(f"   💰 Salary: {job['salary']}")
        
        # Job type and openings
        job_details = []
        if job.get('job_type'):
            job_details.append(job['job_type'])
        if job.get('openings'):
            job_details.append(job['openings'])
        if job_details:
            response.append(f"   💼 {' • '.join(job_details)}")
        
        # Posted date
        if job.get('posted_date'):
            response.append(f"   📅 {job['posted_date']}")
        
        # Description (short audio in Hindi for JobHai)
        if job.get('description'):
            response.append(f"   📝 {job['description']}")
        
        response.append("")  # Empty line between jobs

    # Show total count information
    if len(jobs) > 5:
        response.append(f"... and {total_count - 5} more jobs available out of {total_count} total matches.")
    elif total_count > len(jobs):
        response.append(f"Showing {len(jobs)} jobs out of {total_count} total matches.")

    return "\n".join(response)
