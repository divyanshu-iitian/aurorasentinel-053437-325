from datetime import datetime
from typing import List, Optional, Union
from pydantic import BaseModel, validator

class Incident(BaseModel):
    id: int
    title: str
    description: str
    location: str
    timestamp: datetime
    severity: str

class Resource(BaseModel):
    id: int
    resource_type: str
    quantity_available: int
    location: str

class Communicator(BaseModel):
    id: int
    name: str
    communication_channel: str
    contact_info: Union[str, dict]

class Recommendation(BaseModel):
    recommendation_id: int
    incident_id: int
    resource_id: Optional[int]
    action_plan: str
    timestamp: datetime

class User(BaseModel):
    id: int
    username: str
    role: str
    email: str

# Example of nested usage
class IncidentReporting(BaseModel):
    user_id: int
    incident_description: Union[Incident, dict]

class ResourceAllocation(BaseModel):
    user_id: int
    recommended_resource_id: Optional[int]
    allocation_details: str

class CommunicationUpdate(BaseModel):
    user_id: int
    communication_channel: str
    message: str