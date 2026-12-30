# AI-Powered Smart Campus Helpdesk & Incident Management System

## Project Overview
An AI-Powered Smart Campus Helpdesk system designed to manage student queries and campus incidents efficiently.

## Technologies Used
- Python
- Flask
- Docker
- Jenkins
- Git and GitHub
- Kubernetes
- Minikube
- AWS EC2
- Pytest
- Flake8

## Features
- Student helpdesk management
- Incident and ticket management
- REST API
- Health monitoring API
- Automated testing
- Code quality checking
- Docker containerization
- Kubernetes deployment
- Jenkins CI/CD automation

## CI/CD Pipeline
1. GitHub Checkout
2. Python Version Check
3. Install Dependencies
4. Run Tests
5. Code Quality Check
6. Docker Build
7. Minikube Image Load
8. Kubernetes Deployment
9. Rollout Status Verification

## API Health Check
Endpoint: `/api/health`

Expected Response:
`{"status":"healthy"}`

## Deployment
The application is deployed using Docker and Kubernetes on AWS EC2 through Jenkins CI/CD.

## Project Status
CI/CD Pipeline: Successful
Kubernetes Pod: Running
Deployment: Successful
API Health: Healthy
