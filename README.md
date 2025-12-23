# Task 3 – Multi-Cloud Architecture

## Objective
Design and demonstrate a multi-cloud architecture where services are distributed across two different cloud providers and communicate with each other successfully.

## Architecture Overview
This project simulates a multi-cloud environment using Docker containers.

- **AWS Backend (Simulated)**
  - Flask-based REST API
  - Exposes an endpoint that returns JSON data

- **GCP Frontend (Simulated)**
  - Nginx-based frontend
  - Calls the AWS backend API and displays the response

## Technology Stack
- Docker & Docker Compose
- Python (Flask)
- HTML & JavaScript
- Nginx

## Services Description

### AWS Backend
- Service name: `aws-backend`
- Technology: Flask (Python)
- Endpoint: `/api/data`
- Port: `5000`

### GCP Frontend
- Service name: `gcp-frontend`
- Technology: Nginx + HTML/JavaScript
- Port: `8080`
- Function: Calls AWS backend API and displays response

## How to Run the Project

```bash
docker compose up -d --build
