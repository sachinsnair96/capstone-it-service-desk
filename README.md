# IT Service Desk

A production-oriented IT Service Desk ticket management application demonstrating Docker, PostgreSQL, GitHub Actions CI/CD, Terraform, Amazon ECS Fargate, Application Load Balancer, Amazon RDS PostgreSQL, AWS Secrets Manager, CloudWatch Logs, and secure VPC networking.

## 1. Project Overview

The project progressed through:

```text
Local Development
       |
       v
Docker + PostgreSQL
       |
       v
GitHub + CI/CD
       |
       v
AWS EC2 Deployment
       |
       v
AWS ECS Fargate Production Architecture
       |
       v
RDS PostgreSQL + ALB + Secrets Manager
```

The final deployment uses AWS managed services and infrastructure as code.

## 2. Key Features

- Create and manage IT service desk tickets
- REST API
- PostgreSQL persistence
- Nginx reverse proxy
- Docker containerization
- Automated testing with Pytest
- GitHub Actions CI/CD
- Terraform infrastructure as code
- ECS Fargate
- Application Load Balancer
- Amazon ECR
- Amazon RDS PostgreSQL
- AWS Secrets Manager
- CloudWatch Logs
- Private application networking
- VPC endpoints
- Health checks
- Production troubleshooting and validation

## 3. Final Production Architecture

```text
                              Internet
                                  |
                                  v
                     +------------------------+
                     | Application Load       |
                     | Balancer               |
                     | Public Subnets         |
                     +-----------+------------+
                                 |
                                 | HTTP :80
                                 v
                +-----------------------------------+
                |        ECS Fargate Service        |
                |       Private Subnets             |
                |                                   |
                |  +-----------------------------+  |
                |  | Nginx :80                  |  |
                |  | Frontend + Reverse Proxy   |  |
                |  +-------------+---------------+  |
                |                |
                |                v
                |  +-----------------------------+  |
                |  | Flask / Gunicorn :5000     |  |
                |  | Backend REST API            |  |
                |  +-------------+---------------+  |
                +----------------|------------------+
                                 |
                                 | PostgreSQL :5432
                                 v
                     +------------------------+
                     | Amazon RDS PostgreSQL  |
                     | Private Subnets        |
                     +------------------------+
```

### Supporting AWS Services

```text
Amazon ECR
  +-- Backend container image
  +-- Frontend container image

AWS Secrets Manager
  +-- DATABASE_URL

Amazon CloudWatch Logs
  +-- ECS backend logs
  +-- ECS nginx logs

VPC Endpoints
  +-- ECR API
  +-- ECR Docker
  +-- CloudWatch Logs
  +-- Secrets Manager
  +-- S3

Terraform
  +-- Infrastructure provisioning
  +-- Infrastructure validation
```

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML / JavaScript |
| Backend | Python / Flask |
| Application Server | Gunicorn |
| Database | PostgreSQL |
| ORM | Flask-SQLAlchemy |
| Testing | Pytest |
| Web Server | Nginx |
| Containerization | Docker |
| Local Orchestration | Docker Compose |
| Version Control | Git / GitHub |
| CI/CD | GitHub Actions |
| Infrastructure as Code | Terraform |
| Container Registry | Amazon ECR |
| Container Platform | Amazon ECS Fargate |
| Load Balancer | Application Load Balancer |
| Database Service | Amazon RDS PostgreSQL |
| Secret Management | AWS Secrets Manager |
| Logging | Amazon CloudWatch Logs |
| Networking | Amazon VPC |
| Region | ap-south-1 |

## 5. Repository Structure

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
|   +-- nginx.conf
|   +-- nginx.ecs.conf
|
+-- terraform/
|   +-- providers.tf
|   +-- variables.tf
|   +-- networking.tf
|   +-- networking_private.tf
|   +-- security.tf
|   +-- ecr.tf
|   +-- ecs.tf
|   +-- ecs_service.tf
|   +-- task_definition.tf
|   +-- alb.tf
|   +-- rds.tf
|   +-- secrets.tf
|   +-- iam.tf
|   +-- logging.tf
|   +-- endpoints.tf
|
+-- docs/
|   +-- capstone-submission.md
|   +-- submission-plan.md
|   +-- IT-Service-Desk-Capstone-Documentation.docx
|   +-- IT-Service-Desk-Capstone presentation.pptx
|   +-- screenshots/
|
+-- docker-compose.yml
+-- Dockerfile.frontend
+-- .env.example
+-- .gitignore
+-- README.md
```

## 6. Local Development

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

Health check:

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

## 7. Database

Connect to the local PostgreSQL container:

```bash
docker compose exec db psql -U servicedesk -d servicedesk
```

List tables:

```sql
\dt
```

The application uses Flask-SQLAlchemy to persist service desk tickets.

## 8. Testing

Backend tests use Pytest:

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```

CI configures the Python module path using:

```yaml
env:
  PYTHONPATH: .
```

## 9. Continuous Integration

CI is implemented in:

```text
.github/workflows/ci.yml
```

Pipeline:

```text
Git Push
   |
   v
GitHub Actions
   |
   +-- Checkout
   +-- Setup Python
   +-- Install dependencies
   +-- Run pytest
   +-- Build backend Docker image
   +-- Validate frontend
```

## 10. Continuous Deployment

The original CD workflow used EC2:

```text
Git Push
    |
    v
GitHub Actions
    |
    +-- CI
    |
    +-- CD
         +-- SSH to EC2
         +-- git pull
         +-- docker compose up -d --build
         +-- docker compose ps
         +-- API health check
```

The project subsequently evolved to the ECS Fargate architecture documented below.

## 11. AWS Deployment Evolution

### Stage 1 — EC2

The initial AWS deployment used:

```text
AWS EC2
Ubuntu 24.04 LTS
Region: ap-south-1
```

Architecture:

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

This stage demonstrated EC2 provisioning, security groups, SSH access, Docker Compose, GitHub Actions CD, troubleshooting, and public health verification.

### Stage 2 — ECS Fargate

The application was migrated to:

```text
Internet
   |
   v
Application Load Balancer
   |
   v
ECS Fargate
   |
   +-- Nginx / Frontend
   |
   +-- Flask / Gunicorn Backend
           |
           v
       RDS PostgreSQL
```

## 12. Terraform Infrastructure

AWS infrastructure is managed from:

```text
terraform/
```

Terraform provisions and manages:

- VPC
- Public subnets
- Private subnets
- Internet Gateway
- Route tables
- VPC endpoints
- Security groups
- ECR repositories
- ECS cluster
- ECS task definition
- ECS service
- Application Load Balancer
- Target group
- HTTP listener
- RDS PostgreSQL
- DB subnet group
- AWS Secrets Manager
- IAM execution role
- CloudWatch log group

Validate the infrastructure:

```bash
terraform init
terraform validate
terraform plan
```

Final validation:

```text
No changes. Your infrastructure matches the configuration.
```

## 13. Container Images

Production images are stored in Amazon ECR:

```text
Amazon ECR
|
+-- it-service-desk-backend:v2
|
+-- it-service-desk-frontend:v2
```

The ECS task definition references these images.

## 14. ECS Task Architecture

```text
ECS Fargate Task
|
+-- nginx
|   +-- Port 80
|   +-- Frontend
|   +-- /api reverse proxy
|
+-- backend
    +-- Port 5000
    +-- Flask
    +-- Gunicorn
```

The backend receives `DATABASE_URL` through ECS secret injection.

```text
AWS Secrets Manager
        |
        | DATABASE_URL
        v
ECS Execution Role
        |
        v
ECS Backend Container
```

## 15. Secrets Management

The production database connection string is stored in AWS Secrets Manager.

The ECS task definition references:

```text
DATABASE_URL
```

Sensitive credentials are not stored in application source code.

Sensitive files must never be committed:

```text
.env
*.pem
*.key
```

## 16. Production Database

The production database uses:

```text
Amazon RDS PostgreSQL
```

The RDS instance is deployed in private subnets.

The database is not exposed directly to the public internet.

Traffic flow:

```text
Internet
   |
   v
ALB
   |
   v
ECS
   |
   v
RDS PostgreSQL :5432
```

## 17. CloudWatch Logging

ECS containers send logs to:

```text
/ecs/it-service-desk
```

Example streams:

```text
backend/backend/<task-id>
nginx/nginx/<task-id>
```

Logs provide visibility into application startup, Gunicorn, backend errors, Nginx activity, and container troubleshooting.

## 18. Health Checks

Backend:

```text
/api/health
```

ECS backend:

```text
http://localhost:5000/api/health
```

Nginx:

```text
http://localhost/
```

The ALB target group also performs application health checking.

## 19. Final Production Verification

The final ECS service was verified successfully:

```text
Desired:  1
Running:  1
Pending:  0
Status:   ACTIVE
```

The active ECS task was:

```text
RUNNING
HEALTHY
```

Both containers were healthy:

```text
backend   RUNNING   HEALTHY
nginx     RUNNING   HEALTHY
```

The ALB target was:

```text
healthy
```

RDS was:

```text
available
PostgreSQL
```

The application returned:

```text
HTTP 200 OK
```

The health endpoint returned:

```json
{
  "service": "ticket-api",
  "status": "healthy"
}
```

Ticket creation was verified:

```text
POST /api/tickets
HTTP 201 CREATED
```

Ticket retrieval was verified:

```text
GET /api/tickets
HTTP 200 OK
```

End-to-end path:

```text
ALB
 |
 v
Nginx
 |
 v
Flask / Gunicorn
 |
 v
RDS PostgreSQL
```

## 20. Production Troubleshooting

During ECS deployment, the backend initially failed to start with:

```text
sqlalchemy.exc.ArgumentError:
Could not parse SQLAlchemy URL from given URL string
```

The issue was investigated using:

- ECS stopped task information
- CloudWatch logs
- Secrets Manager inspection
- SQLAlchemy URL parsing
- ECS task definition inspection
- IAM permission verification

The database URL was corrected and the Secrets Manager version was updated.

After redeployment:

```text
backend   RUNNING   HEALTHY
nginx     RUNNING   HEALTHY
ALB       healthy
RDS       available
```

## 21. Security Architecture

```text
Public Subnets
|
+-- Application Load Balancer
|
v
Private Subnets
|
+-- ECS Fargate
|
+-- RDS PostgreSQL
```

Security groups control:

```text
ALB -> ECS
ECS -> RDS
ECS -> VPC Endpoints
```

The application and database are kept in private networking where appropriate.

## 22. VPC Endpoints

Configured endpoints include:

```text
ECR API
ECR Docker
CloudWatch Logs
Secrets Manager
S3
```

These provide private AWS service connectivity for the ECS environment.

## 23. Documentation

Project documentation is maintained under:

```text
docs/
```

Important files:

```text
docs/IT-Service-Desk-Capstone-Documentation.docx
docs/IT-Service-Desk-Capstone presentation.pptx
docs/capstone-submission.md
docs/submission-plan.md
```

## 24. Evidence

All deployment and troubleshooting evidence is stored under:

```text
docs/screenshots/
```

Evidence covers:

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
- Terraform initialization
- Terraform validation
- Networking
- Security groups
- ECR
- Docker images
- Secrets Manager
- RDS
- ECS
- IAM
- CloudWatch
- ECS task definition
- Application Load Balancer
- ECS service
- Deployment events
- Troubleshooting
- Database URL validation
- ECS health
- ALB target health
- Final Terraform validation
- Production application
- Production ticket creation

## 25. Project Status

**PRODUCTION DEPLOYMENT VERIFIED**

The application has been:

- Developed
- Containerized
- Tested
- Stored in GitHub
- Integrated with GitHub Actions CI
- Integrated with GitHub Actions CD
- Deployed to AWS EC2
- Migrated to ECS Fargate
- Integrated with Amazon ECR
- Integrated with Application Load Balancer
- Integrated with Amazon RDS PostgreSQL
- Integrated with AWS Secrets Manager
- Integrated with CloudWatch Logs
- Secured using private subnets and security groups
- Provisioned using Terraform
- Validated through production API testing
- Validated through ALB target health
- Validated through ECS health checks
- Validated through RDS availability

## 26. Repository

GitHub repository:

```text
https://github.com/sachinsnair96/capstone-it-service-desk
```

Current production branch:

```text
production-ready-v2
```
