
from fastapi import APIRouter, HTTPException
from models import Incident, IncidentState

router = APIRouter()

# In-memory "database" for demonstration purposes
database = {}

@router.post("/", response_model=Incident)
async def create_incident(incident: Incident):
    if incident.id in database:
        raise HTTPException(status_code=400, detail="Incident already exists.")
    database[incident.id] = incident
    return incident

@router.get("/{incident_id}", response_model=Incident)
async def read_incident(incident_id: str):
    incident = database.get(incident_id)
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found.")
    return incident

@router.put("/{incident_id}", response_model=Incident)
async def update_incident(incident_id: str, state: IncidentState):
    incident = database.get(incident_id)
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found.")
    incident.state = state
    incident.updated_at = datetime.now()
    return incident
