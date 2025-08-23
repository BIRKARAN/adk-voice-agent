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

"""Feedback tools for collecting and saving user feedback."""

import os
import json
import re
from datetime import datetime
from typing import Dict, Any, Optional, List
from google.adk.tools import ToolContext


class FeedbackService:
    """Service for handling user feedback collection and storage."""

    def __init__(self):
        # Create feedback directory if it doesn't exist
        self.feedback_dir = "/home/dev_saxena/adk-voice-agent/feedback_data"
        os.makedirs(self.feedback_dir, exist_ok=True)
        self.feedback_file = os.path.join(self.feedback_dir, "feedback.json")
        
        # Initialize JSON file if it doesn't exist
        self._init_feedback_file()

    def _init_feedback_file(self):
        """Initialize the feedback JSON file."""
        if not os.path.exists(self.feedback_file):
            with open(self.feedback_file, 'w', encoding='utf-8') as file:
                json.dump([], file, indent=2)

    def _generate_feedback_id(self) -> str:
        """Generate a unique feedback ID."""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"FB_{timestamp}"

    def _extract_phone_number(self, text: str) -> Optional[str]:
        """Extract phone number from text using regex patterns."""
        # Common phone number patterns
        patterns = [
            r'\+91[-\s]?(\d{10})',  # +91 followed by 10 digits
            r'\b(\d{10})\b',        # 10 digit number
            r'\b(\d{3}[-\s]?\d{3}[-\s]?\d{4})\b',  # xxx-xxx-xxxx format
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1) if '+91' in pattern else match.group(0)
        return None

    def _extract_job_id(self, text: str) -> Optional[str]:
        """Extract job ID from text."""
        patterns = [
            r'job\s*id\s*:?\s*(\d+)',
            r'id\s*:?\s*(\d+)',
            r'(\d{6,})',  # Any number with 6+ digits
        ]
        
        text_lower = text.lower()
        for pattern in patterns:
            match = re.search(pattern, text_lower)
            if match:
                return match.group(1)
        return None

    def _extract_recruiter_id(self, text: str) -> Optional[str]:
        """Extract recruiter ID from text."""
        patterns = [
            r'recruiter\s*id\s*:?\s*([a-zA-Z0-9]+)',
            r'recruiter\s*id\s*:?\s*(\d+)',
            r'id\s*:?\s*([a-zA-Z0-9]+)'  # Generic ID pattern
        ]
        
        text_lower = text.lower()
        for pattern in patterns:
            match = re.search(pattern, text_lower)
            if match:
                return match.group(1)
        return None


    def check_missing_details(
        self,
        recruiter_id: str = "",
        recruiter_phone: str = "",
        job_id: str = ""
    ) -> Dict[str, Any]:
        """Check which required details are missing and return appropriate questions."""
        # Mandatory fields - at least one required
        mandatory_fields = {
            "recruiter_id": recruiter_id.strip() if recruiter_id else "",
            "recruiter_phone": recruiter_phone.strip() if recruiter_phone else "",
            "job_id": job_id.strip() if job_id else ""
        }
        
        # Check if at least one mandatory field is provided
        mandatory_provided = [field for field, value in mandatory_fields.items() if value]
        
        # Missing mandatory fields
        missing_mandatory = [field for field, value in mandatory_fields.items() if not value]
        
        # Need collection if NO mandatory fields are provided
        needs_collection = len(mandatory_provided) == 0
        
        return {
            "has_missing_details": len(missing_mandatory) > 0,
            "missing_mandatory": missing_mandatory,
            "provided_mandatory": mandatory_provided,
            "all_provided": mandatory_provided,
            "needs_collection": needs_collection,
            "has_mandatory_field": len(mandatory_provided) > 0
        }

    def save_negative_feedback(
        self, 
        user_query: str, 
        recruiter_id: str = "",
        recruiter_phone: str = "", 
        job_id: str = "",
        additional_details: str = ""
    ) -> Dict[str, Any]:
        """Save negative feedback to JSON file."""
        try:
            # Validate that at least one mandatory field is provided
            mandatory_fields = [recruiter_id.strip(), recruiter_phone.strip(), job_id.strip()]
            if not any(mandatory_fields):
                return {
                    "success": False,
                    "error": "Mandatory field validation failed",
                    "message": "At least one mandatory field (recruiter_id, recruiter_phone, job_id) is required."
                }
            
            # Generate unique feedback ID
            feedback_id = self._generate_feedback_id()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Extract information from user query if not provided
            combined_text = f"{user_query} {additional_details}".strip()
            
            if not recruiter_phone:
                extracted_phone = self._extract_phone_number(combined_text)
                if extracted_phone:
                    recruiter_phone = extracted_phone
            
            if not job_id:
                extracted_job_id = self._extract_job_id(combined_text)
                if extracted_job_id:
                    job_id = extracted_job_id

            # Create feedback record as JSON object
            feedback_record = {
                "feedback_id": feedback_id,
                "timestamp": timestamp,
                "recruiter_id": recruiter_id if recruiter_id.strip() else None,
                "recruiter_phone": recruiter_phone if recruiter_phone.strip() else None,
                "job_id": job_id if job_id.strip() else None,
                "feedback_text": combined_text,
                "feedback_type": "negative"
            }

            # Load existing feedback data
            try:
                with open(self.feedback_file, 'r', encoding='utf-8') as file:
                    feedback_data = json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                feedback_data = []

            # Add new feedback record
            feedback_data.append(feedback_record)

            # Save updated data to JSON file
            with open(self.feedback_file, 'w', encoding='utf-8') as file:
                json.dump(feedback_data, file, indent=2, ensure_ascii=False)

            print(f"📝 Saved negative feedback to {self.feedback_file}")
            print(f"   Feedback ID: {feedback_id}")
            print(f"   Timestamp: {timestamp}")
            
            return {
                "success": True,
                "feedback_id": feedback_id,
                "message": "Your feedback has been successfully recorded. Thank you for helping us improve!",
                "file_location": self.feedback_file,
                "details_collected": {
                    "recruiter_id": recruiter_id or None,
                    "recruiter_phone": recruiter_phone or None,
                    "job_id": job_id or None
                }
            }

        except Exception as e:
            print(f"❌ Error saving feedback: {str(e)}")
            return {
                "success": False,
                "error": f"Failed to save feedback: {str(e)}",
                "message": "Sorry, there was an issue saving your feedback. Please try again."
            }


# Initialize the service
feedback_service = FeedbackService()


def collect_feedback_details(
    user_query: str,
    tool_context: ToolContext
) -> str:
    """
    Analyze feedback and ask for missing details before saving.
    
    This tool checks if the user has provided enough details about their negative
    feedback and asks for additional information if needed.
    
    Args:
        user_query: The original user feedback/complaint
        tool_context: ADK tool context
    
    Returns:
        String message asking for additional details or confirming what's needed
    """
    try:
        # Extract any details that might already be in the query
        extracted_phone = feedback_service._extract_phone_number(user_query)
        extracted_job_id = feedback_service._extract_job_id(user_query)
        extracted_recruiter_id = feedback_service._extract_recruiter_id(user_query)
        
        # Check what's available
        missing_check = feedback_service.check_missing_details(
            recruiter_id=extracted_recruiter_id or "",
            recruiter_phone=extracted_phone or "",
            job_id=extracted_job_id or ""
        )
        
        # Check if at least one mandatory field is provided
        if missing_check["needs_collection"]:
            return (
                f"I understand your frustration about this experience. To record your feedback properly, "
                f"I need at least one of the following details:\n\n"
                f"**Required (at least one):**\n"
                f"• 🆔 **Recruiter ID** (if you have it)\n"
                f"• 📞 **Recruiter's phone number**\n"
                f"• 🔢 **Job ID** (if this was through our platform)\n\n"
                f"Please provide at least one of the required details so I can save your feedback."
            )
        else:
            # If we have at least one mandatory field, proceed to save
            return save_negative_feedback(
                user_query=user_query,
                tool_context=tool_context,
                recruiter_id=extracted_recruiter_id or "",
                recruiter_phone=extracted_phone or "",
                job_id=extracted_job_id or ""
            )
            
    except Exception as e:
        return f"I apologize, but there was an issue processing your feedback: {str(e)}. Please try again."


def save_negative_feedback(
    user_query: str,
    tool_context: ToolContext,
    recruiter_id: str = "",
    recruiter_phone: str = "",
    job_id: str = "",
    additional_details: str = ""
) -> str:
    """
    Save negative feedback from users about their job search experience.
    
    This tool collects and stores negative feedback about recruiters,
    or job application experiences in a structured JSON format for analysis.
    
    Args:
        user_query: The original user feedback/complaint
        tool_context: ADK tool context
        recruiter_id: ID of the recruiter (if provided)
        recruiter_phone: Phone number of the recruiter (if provided)
        job_id: Job ID related to the feedback (if provided)
        additional_details: Any additional details from the conversation
    
    Returns:
        String message confirming the feedback was saved
    """
    try:
        # Validate that at least one mandatory field is provided
        mandatory_fields = [recruiter_id.strip(), recruiter_phone.strip(), job_id.strip()]
        if not any(mandatory_fields):
            return (
                "I cannot save your feedback without at least one required detail. "
                "Please provide the recruiter's ID, phone number, or job ID."
            )
        result = feedback_service.save_negative_feedback(
            user_query=user_query,
            recruiter_id=recruiter_id,
            recruiter_phone=recruiter_phone,
            job_id=job_id,
            additional_details=additional_details
        )
        
        if result["success"]:
            details = result["details_collected"]
            
            # Format the response based on what details we have
            details_list = []
            if details['recruiter_id']:
                details_list.append(f"🆔 Recruiter ID: {details['recruiter_id']}")
            if details['recruiter_phone']:
                details_list.append(f"📞 Phone: {details['recruiter_phone']}")
            if details['job_id']:
                details_list.append(f"🔢 Job ID: {details['job_id']}")
            
            details_text = "\n".join(details_list) if details_list else "📝 Feedback recorded with available information"
            
            return (
                f"Thank you for your feedback! I've successfully recorded your experience.\n\n"
                f"📝 **Feedback ID:** {result['feedback_id']}\n"
                f"{details_text}\n\n"
                f"Your report is important and will help us:\n"
                f"• Improve our service quality\n"
                f"• Take appropriate action if needed\n"
                f"• Protect other job seekers from similar issues\n\n"
                f"Is there anything else about this experience you'd like to add?"
            )
        else:
            return result["message"]
            
    except Exception as e:
        return f"I apologize, but there was an issue recording your feedback: {str(e)}. Please try again."


__all__ = ["collect_feedback_details", "save_negative_feedback"]
