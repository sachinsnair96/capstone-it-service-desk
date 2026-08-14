# Capstone Project – IT Service Desk

A mid-level three-tier IT Service Desk application demonstrating an end-to-end CI/CD pipeline.

## Application

Users can:
- Create IT support tickets
- View tickets
- Set priority
- Close tickets
- Check API health

## Architecture

Browser → Nginx → Flask REST API → PostgreSQL

CI/CD:
GitHub → GitHub Actions CI → Docker → GitHub/EC2 → Docker Compose → Production

## Technology Stack

- Frontend: HTML/CSS/JavaScript
- Backend: Python Flask REST API
- Database: PostgreSQL
- Reverse Proxy: Nginx
- Containerization: Docker
- Orchestration: Docker Compose
- CI/CD: GitHub Actions
- Cloud: AWS EC2
- Testing: Pytest

## Local deployment

```bash
cp .env.example .env
docker compose up -d --build
```

Open:

`http://localhost`

Health endpoint:

`http://localhost/api/health`

## GitHub Actions

CI performs:
1. Checkout
2. Python dependency installation
3. Backend unit tests
4. Docker image build
5. Frontend validation

CD runs on `main` and deploys the application to EC2 using SSH and Docker Compose.

## EC2 deployment

Create:

```bash
sudo mkdir -p /opt/capstone-it-service-desk
sudo chown $USER:$USER /opt/capstone-it-service-desk
cd /opt/capstone-it-service-desk
git clone <REPOSITORY_URL> .
```

Install Docker and Docker Compose plugin, create `.env`, then:

```bash
docker compose up -d --build
```

## Required GitHub Secrets

- `EC2_HOST`
- `EC2_USER`
- `EC2_SSH_KEY`

## Submission evidence

Capture:
- GitHub repository
- Branches/PR
- CI successful run
- Unit test results
- Docker build
- EC2 deployment
- Docker Compose status
- Application in browser
- API health response
- Architecture diagram
- README/project report
