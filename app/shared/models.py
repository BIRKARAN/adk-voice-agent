"""
Shared data models for the multi-agent system

Contains Pydantic models for job search, API requests, and other
shared data structures used across different agents.
"""

from typing import List, Optional, Any, Dict, ClassVar
from pydantic import BaseModel, Field
from enum import Enum


class JobType(str, Enum):
    """Types of job searches supported"""
    NEAR_BY = "near_by"
    REMOTE = "remote"
    HYBRID = "hybrid"


class FilterType(str, Enum):
    """Types of filters available"""
    MULTI_SELECT = "multi_select"
    SINGLE_SELECT = "single_select"


class FilterOption(BaseModel):
    """Individual filter option"""
    is_selected: Optional[bool] = False
    value: str
    key: str


class JobFilter(BaseModel):
    """Job search filter structure"""
    is_selected: bool = False
    header: str
    title: str
    id: str
    type: FilterType
    options: List[FilterOption]


class ContextualFilter(BaseModel):
    """Contextual filter for job search"""
    is_selected: bool = False
    title: str
    id: str
    filter_type: str
    show_filter: bool = False


class JobSearchRequest(BaseModel):
    """Complete job search API request structure"""
    job_type: JobType = JobType.NEAR_BY
    page: int = 0
    size: int = 20
    filter: List[JobFilter] = []
    title_filters: Optional[Any] = None
    distance_filters: Optional[Any] = None
    contextual_filters: List[ContextualFilter] = []
    bus_metro_filters: Optional[Any] = None
    keyword: str = ""
    category: Optional[str] = None
    city: Optional[str] = None
    locality: Optional[str] = None
    topMatchJobsOnly: bool = False
    passed_filters: Optional[Any] = None


class JobListing(BaseModel):
    """Individual job listing result"""
    id: str
    title: str
    company: str
    location: str
    salary: Optional[str] = None
    description: Optional[str] = None
    job_type: Optional[str] = None
    posted_date: Optional[str] = None
    requirements: Optional[List[str]] = []


class JobSearchResponse(BaseModel):
    """Job search API response"""
    success: bool
    total_jobs: int
    current_page: int
    jobs: List[JobListing]
    message: Optional[str] = None


class JobSearchParameters(BaseModel):
    """Parsed parameters from natural language query"""
    cities: List[str] = []
    job_roles: List[str] = []
    min_salary: Optional[int] = None
    max_salary: Optional[int] = None
    job_type: Optional[str] = None
    keywords: List[str] = []
    contextual_filters: List[str] = []

    # Location keys mapping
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

    # Salary mapping
    SALARY_MAPPING: ClassVar[Dict[int, str]] = {
        5000: "5000",
        10000: "10000",
        20000: "20000",
        30000: "30000",
        40000: "40000",
        50000: "50000",
    }


class APIConfig(BaseModel):
    """Configuration for JobHai Search API"""
    base_url: str = "http://10.10.146.50:4000"
    endpoint: str = "/jobs/v4/get-jobs"

    # Required headers
    device_id: str = "141e34f9-a954-498b-9538-6ea81dea1acc"
    source: str = "APP"
    language: str = "en"
    version_code: str = "230040712"
    transaction_id: str = "JsApp-68a82c7f-7888-4b5d-ba77-de5ac2534e53"
    user_agent: str = "JsApp/230040712"
    session_id: str = "eb7d4800-8507-4148-b7ff-ec95f43f70ca"
    referer: str = "https://www.jobhai.com"
    cookie: str = "source=JsApp/230040712"
    authorization: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJwYXlsb2FkIjp7InVzZXJfaWQiOjkzNjExMDMsInN0YXR1cyI6InZlcmlmaWVkIn0sImlhdCI6MTc1MTI2MzQ1NSwiZXhwIjoxNzgyNzk5NDU1fQ.b6vPqAAJIWMmuGpy8WP6yDIIQhOQzBIx2WCdwirF5Bs"

    def get_headers(self) -> Dict[str, str]:
        """Get complete headers for API request"""
        return {
            "device-id": self.device_id,
            "source": self.source,
            "language": self.language,
            "versionCode": self.version_code,
            "X-TRANSACTION-ID": self.transaction_id,
            "User-Agent": self.user_agent,
            "Session-Id": self.session_id,
            "Referer": self.referer,
            "Cookie": self.cookie,
            "Accept": "*/*",
            "Accept-Language": "*",
            "Accept-Encoding": "*",
            "Connection": "close",
            "authorization": self.authorization,
            "Content-Type": "application/json",
        }


class JobApplyAPIConfig(BaseModel):
    """Configuration for JobHai Job Application API"""
    base_url: str = "http://10.10.146.50:4000"
    endpoint: str = "/jobs/v3/apply"

    # # Required headers for job application API
    # device_id: str = "2de48aa5-3de8-433f-8c24-e4f39975317c"
    # source: str = "WEB"
    # language: str = "en"
    # transaction_id: str = "JS-WEB-9ccd8f54-7dbb-42b9-bd84-bd29c2d6c6d8"
    # authorization: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJwYXlsb2FkIjp7InVzZXJfaWQiOjE5NTM4MTE5NDEsInN0YXR1cyI6InZlcmlmaWVkIn0sImlhdCI6MTc1NTU4NDEzNCwiZXhwIjoxNzg3MTIwMTM0fQ.gDW8tNjH3VPJBJtHkaQos4dQV0d7vXtxfaUnfBNooCU"
    # referer: str = "https://www.jobhai.com"
    # origin: str = "http://10.20.81.93:22000"

    # Required headers
    device_id: str = "141e34f9-a954-498b-9538-6ea81dea1acc"
    source: str = "APP"
    language: str = "en"
    version_code: str = "230040712"
    transaction_id: str = "JsApp-68a82c7f-7888-4b5d-ba77-de5ac2534e53"
    user_agent: str = "JsApp/230040712"
    session_id: str = "eb7d4800-8507-4148-b7ff-ec95f43f70ca"
    referer: str = "https://www.jobhai.com"
    cookie: str = "source=JsApp/230040712"
    authorization: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJwYXlsb2FkIjp7InVzZXJfaWQiOjkzNjExMDMsInN0YXR1cyI6InZlcmlmaWVkIn0sImlhdCI6MTc1MTI2MzQ1NSwiZXhwIjoxNzgyNzk5NDU1fQ.b6vPqAAJIWMmuGpy8WP6yDIIQhOQzBIx2WCdwirF5Bs"

    # def get_headers(self) -> Dict[str, str]:
    #     """Get complete headers for job application API request"""
    #     return {
    #         "Accept": "application/json, text/plain, */*",
    #         "Accept-Language": "en-US,en;q=0.9,de;q=0.8,fi;q=0.7,it;q=0.6,sq;q=0.5",
    #         "Authorization": self.authorization,
    #         "Cache-Control": "no-cache",
    #         "Connection": "keep-alive",
    #         "Content-Type": "application/json;charset=UTF-8",
    #         "Origin": self.origin,
    #         "Pragma": "no-cache",
    #         "Referer": self.referer,
    #         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0",
    #         "device-id": self.device_id,
    #         "language": self.language,
    #         "source": self.source,
    #         "x-transaction-id": self.transaction_id
    #     }

    def get_headers(self) -> Dict[str, str]:
        """Get complete headers for API request"""
        return {
            "device-id": self.device_id,
            "source": self.source,
            "language": self.language,
            "versionCode": self.version_code,
            "X-TRANSACTION-ID": self.transaction_id,
            "User-Agent": self.user_agent,
            "Session-Id": self.session_id,
            "Referer": self.referer,
            "Cookie": self.cookie,
            "Accept": "*/*",
            "Accept-Language": "*",
            "Accept-Encoding": "*",
            "Connection": "close",
            "authorization": self.authorization,
            "Content-Type": "application/json",
        }
