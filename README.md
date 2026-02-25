
# Incident & On-Call Management System

This is a backend system for managing incidents and on-call rotations, similar to PagerDuty.

## Features

- Incident lifecycle management
- Escalation policies
- Idempotent alert ingestion API
- Webhook support
- Asynchronous notifications
- SLA tracking
- RBAC

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repo_url>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn main:app --reload
   ```
