
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from routers import incidents, escalations, notifications
from models import RBACUser
from auth import get_current_user

app = FastAPI(
    title="Incident & On-Call Management API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(incidents.router, prefix="/api/v1/incidents", tags=["Incidents"], dependencies=[Depends(get_current_user)])
app.include_router(escalations.router, prefix="/api/v1/escalations", tags=["Escalations"], dependencies=[Depends(get_current_user)])
app.include_router(notifications.router, prefix="/api/v1/notifications", tags=["Notifications"], dependencies=[Depends(get_current_user)])
