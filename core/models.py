from pydantic import BaseModel

class IncidentReport(BaseModel):
    incident_id: str
    location: str
    time_of_occurrence: str
    description: str
    severity_level: int
    response_required: bool

class ResourceRequest(BaseModel):
    resource_request_id: str
    resource_type: str
    quantity_needed: int
    location: str
    status: str

class CommunicationNetwork(BaseModel):
    network_id: str
    type_of_network: str
    capacity: int
    connection_status: bool

class Resource(BaseModel):
    resource_id: str
    resource_type: str
    availability: int
    location: str

class User(BaseModel):
    user_id: str
    username: str
    role: str
    contact_info: dict

class Prediction(BaseModel):
    prediction_id: str
    event_type: str
    probability: float
    forecast_date_time: str