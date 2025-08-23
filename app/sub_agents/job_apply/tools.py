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

"""Job application tools for JobHai API integration."""

import os
import re
import json
from typing import Dict, Any, Optional
import requests
from google.adk.tools import ToolContext
from app.shared.models import JobApplyAPIConfig


class JobApplicationService:
    """JobHai job application API integration service following travel-concierge pattern."""

    def __init__(self):
        self.config = JobApplyAPIConfig()

    def extract_job_id(self, query: str) -> Optional[int]:
        """Extract job ID from user query."""
        # Look for patterns like "job id 5913585", "job ID: 5913585", "id 5913585", etc.
        patterns = [
            r'job\s*id\s*:?\s*(\d+)',
            r'id\s*:?\s*(\d+)',
            r'apply\s+(?:for\s+)?(?:job\s+)?id\s*:?\s*(\d+)',
            r'(\d{6,})',  # Fallback: any number with 6+ digits (typical job ID format)
        ]
        
        query_lower = query.lower()
        
        for pattern in patterns:
            match = re.search(pattern, query_lower)
            if match:
                try:
                    return int(match.group(1))
                except ValueError:
                    continue
        
        return None

    def apply_for_job(self, job_id: int) -> Dict[str, Any]:
        """Apply for a job using JobHai API following the same pattern as search."""
        try:
            print(f"🔄 Applying for job with ID: {job_id}")
            
            # Build API request payload
            payload = {"job_id": job_id}
            
            # Log the request for debugging (following job search pattern)
            print(f"🔍 JobHai Job Application API Request:")
            print(f"   URL: {self.config.base_url}{self.config.endpoint}")
            print(f"   Payload: {json.dumps(payload, indent=2)}")

            # Make API request (following exact same pattern as job search)
            url = f"{self.config.base_url}{self.config.endpoint}"
            headers = self.config.get_headers()

            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=10
            )
            
            print(f"📊 API Response Status: {response.status_code}")
            
            # Handle successful application
            if response.status_code == 200:
                try:
                    response_data = response.json()
                    print(f"📋 API Response Data: {json.dumps(response_data, indent=2)}")
                    
                    return {
                        "success": True,
                        "job_id": job_id,
                        "message": "Successfully applied for the job!",
                        "response_data": response_data
                    }
                except ValueError:
                    # If response is not JSON, still consider it success if status is 200
                    return {
                        "success": True,
                        "job_id": job_id,
                        "message": "Successfully applied for the job!",
                        "response_data": response.text
                    }
            
            # Handle client errors (400-499)
            elif 400 <= response.status_code < 500:
                try:
                    error_data = response.json()
                    error_message = error_data.get("message", f"Application failed with status {response.status_code}")
                except ValueError:
                    error_message = f"Application failed with status {response.status_code}"
                
                return {
                    "success": False,
                    "job_id": job_id,
                    "error": error_message,
                    "status_code": response.status_code
                }
            
            # Handle server errors (500+)
            else:
                return {
                    "success": False,
                    "job_id": job_id,
                    "error": f"Server error occurred. Status code: {response.status_code}",
                    "status_code": response.status_code
                }

        except requests.exceptions.Timeout:
            return {
                "success": False,
                "job_id": job_id,
                "error": "Request timed out. Please try again."
            }
        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "job_id": job_id,
                "error": "Unable to connect to job application service. Please check your internet connection."
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "job_id": job_id,
                "error": f"Application request failed: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "job_id": job_id,
                "error": f"Unexpected error occurred: {str(e)}"
            }


def apply_for_job(query: str, tool_context: ToolContext) -> str:
    """Apply for a job based on user query with job ID following travel-concierge tool pattern."""
    service = JobApplicationService()
    
    # Extract job ID from the query
    job_id = service.extract_job_id(query)
    
    if not job_id:
        return """I need a job ID to apply for a job. Please provide the job ID in one of these formats:
        
🔢 Examples:
- "Apply for job ID 5913585"
- "I want to apply for job 5913585"
- "Apply job id: 5913585"
- "Job ID 5913585"

You can find job IDs from the job search results. Would you like me to help you search for jobs first?"""

    # Apply for the job
    result = service.apply_for_job(job_id)
    
    if result["success"]:
        return f"""✅ **Job Application Successful!**

🎉 Great news! Your application has been successfully submitted for job ID {job_id}.

📋 **Next Steps:**
- The employer will review your application
- You may receive a call or message from the company
- Keep your phone accessible for potential interview calls

🔔 **Tip:** Make sure your profile is complete and up-to-date to increase your chances of getting selected!

Good luck with your application! 🍀"""

    else:
        error_msg = result.get("error", "Unknown error occurred")
        status_code = result.get("status_code")
        
        response = f"""❌ **Job Application Failed**

Sorry, I couldn't submit your application for job ID {job_id}.

🔍 **Error Details:** {error_msg}"""

        if status_code:
            response += f"\n📊 **Status Code:** {status_code}"

        response += f"""

💡 **Possible Solutions:**
- Verify the job ID is correct
- Check if the job is still available
- Make sure you haven't already applied for this job
- Try again after a few minutes

Would you like me to help you search for other similar jobs?"""

        return response
