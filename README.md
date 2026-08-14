# IT Service Desk

A containerized IT Service Desk ticket management application demonstrating Docker, PostgreSQL, GitHub Actions CI/CD, and AWS EC2 deployment.

## Project Overview

The IT Service Desk provides a simple platform for creating and managing IT support tickets.

The project demonstrates a complete DevOps workflow:

- Application development
- Docker containerization
- PostgreSQL database
- Automated testing with pytest
- Git/GitHub version control
- GitHub Actions CI
- AWS EC2 deployment
- GitHub Actions CD
- Nginx reverse proxy
- Production troubleshooting
- Application health verification

## Architecture

```text
                    Internet
                       |
                       v
                  Nginx :80
                       |
                       v
                Flask / Gunicorn
                   Backend API
                       |
                       v
                 PostgreSQL 16
```

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML / JavaScript |
| Backend | Python / Flask |
| Application Server | Gunicorn |
| Database | PostgreSQL 16 |
| ORM | Flask-SQLAlchemy |
| Testing | Pytest |
| Web Server | Nginx |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Version Control | Git / GitHub |
| CI/CD | GitHub Actions |
| Cloud | AWS EC2 |
| Operating System | Ubuntu 24.04 LTS |
| AWS Region | ap-south-1 |

## Docker Services

```text
capstone-it-service-desk
|
+-- frontend
|   +-- nginx:1.27-alpine
|
+-- backend
|   +-- Python 3.12
|   +-- Flask
|   +-- Gunicorn
|
+-- db
    +-- PostgreSQL 16 Alpine
```

## Run Locally

```bash
git clone https://github.com/sachinsnair96/capstone-it-service-desk.git
cd capstone-it-service-desk
cp .env.example .env
docker compose up -d --build
docker compose ps
```

Open:

```text
http://localhost
```

## API Health Check

```bash
curl http://localhost/api/health
```

Expected:

```json
{
  "service": "ticket-api",
  "status": "healthy"
}
```

## Database

Connect to PostgreSQL:

```bash
docker compose exec db psql -U servicedesk -d servicedesk
```

List tables:

```sql
\dt
```

The application uses PostgreSQL to persist service desk tickets.

## Testing

Backend tests use pytest:

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```

## Continuous Integration

CI is implemented in:

```text
.github/workflows/ci.yml
```

The CI pipeline:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs dependencies.
4. Runs pytest.
5. Builds the backend Docker image.
6. Validates the frontend.

The Python module path is configured using:

```yaml
env:
  PYTHONPATH: .
```

## Continuous Deployment

CD is implemented in:

```text
.github/workflows/cd.yml
```

Deployment flow:

```text
Git Push
    |
    v
GitHub Actions
    |
    +-- CI
    |    +-- pytest
    |    +-- Docker build
    |
    +-- CD
         +-- SSH to EC2
         +-- git pull
         +-- docker compose up -d --build
         +-- docker compose ps
         +-- API health check
```

## AWS Deployment

The application was deployed to:

```text
AWS EC2
Ubuntu 24.04 LTS
Region: ap-south-1
Instance Type: t2.micro
```

EC2 application directory:

```text
/home/ubuntu/capstone-it-service-desk
```

Production architecture:

```text
Internet
   |
   v
Nginx :80
   |
   v
Flask / Gunicorn
   |
   v
PostgreSQL
```

## Production Application

The deployed application was verified through the EC2 public IP:

```text
http://13.127.28.233
```

Public health endpoint:

```text
http://13.127.28.233/api/health
```

Expected:

```json
{
  "service": "ticket-api",
  "status": "healthy"
}
```

## Production Troubleshooting

During deployment, the backend initially returned:

```text
502 Bad Gateway
```

Backend logs showed a PostgreSQL hostname parsing error caused by a special character in the production database password.

The password was changed to a URL-safe value and the Docker services were recreated.

After the correction:

- PostgreSQL connected successfully.
- Backend started successfully.
- Nginx returned API responses.
- The health check returned `healthy`.

## CI/CD Troubleshooting

The first CI run failed because Python could not locate the backend application module. The workflow was corrected using:

```yaml
PYTHONPATH: .
```

The first CD run failed because SSH access to EC2 was restricted to the developer's public IP. SSH connectivity was corrected and verified using:

```bash
nc -vz -w 5 13.127.28.233 22
```

The final CD pipeline successfully:

- Connected to EC2
- Pulled the latest GitHub code
- Rebuilt Docker services
- Started the application
- Verified container status
- Performed the health check

## Repository Structure

```text
capstone-it-service-desk/
|
+-- .github/
|   +-- workflows/
|       +-- ci.yml
|       +-- cd.yml
|
+-- backend/
+-- frontend/
+-- nginx/
|
+-- docs/
|   +-- IT-Service-Desk-Capstone-Documentation.docx
|   +-- capstone-submission.md
|   +-- submission-plan.md
|   +-- userdata.sh
|   +-- screenshots/
|
+-- docker-compose.yml
+-- .env.example
+-- .gitignore
+-- README.md
```

## Documentation

- [Complete Capstone Documentation](docs/IT-Service-Desk-Capstone-Documentation.docx)
- [Detailed Capstone Submission](docs/capstone-submission.md)
- [EC2 User Data Script](docs/userdata.sh)

## Evidence

All project and deployment evidence is stored under:

```text
docs/screenshots/
```

The evidence covers:

- Project setup
- Docker configuration
- Docker deployment
- Application testing
- PostgreSQL validation
- Git configuration
- GitHub repository
- CI pipeline
- CD pipeline
- AWS CLI
- EC2 provisioning
- Security group configuration
- EC2 SSH access
- Production deployment
- Troubleshooting
- Public application
- API health check
- Successful CD deployment

## Security

Sensitive information must never be committed to Git.

The following are intentionally excluded:

```text
.env
*.pem
*.key
```

The production `.env` file is maintained directly on the EC2 server.

The EC2 private SSH key is stored securely outside the repository.

PostgreSQL is not exposed publicly.

## Project Status

**COMPLETE**

The IT Service Desk application has been:

- Developed
- Containerized
- Tested
- Stored in GitHub
- Deployed to AWS EC2
- Integrated with CI
- Integrated with CD
- Publicly verified
