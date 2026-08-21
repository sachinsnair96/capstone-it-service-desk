# IT Service Desk – Capstone Project Submission

## 1. Executive Summary

The IT Service Desk is a containerized ticket-management application developed as a DevOps capstone project. The project demonstrates the complete application delivery lifecycle, from local development and source control through automated testing, Docker containerization, continuous integration, cloud deployment, continuous deployment, troubleshooting, and application health verification.

The application consists of:

- **Frontend:** HTML and JavaScript
- **Reverse proxy/web server:** Nginx
- **Backend:** Python Flask
- **Application server:** Gunicorn
- **Database:** PostgreSQL 16
- **ORM/database access:** Flask-SQLAlchemy
- **Containerization:** Docker
- **Multi-container management:** Docker Compose
- **Source control:** Git and GitHub
- **CI/CD:** GitHub Actions
- **Cloud platform:** AWS EC2
- **Operating system:** Ubuntu 24.04 LTS

The final deployment was verified on an AWS EC2 instance and the API health endpoint returned a healthy response.

---

## 2. Problem Statement

IT support teams need a structured method to record, track and manage service requests. The project implements a simple web-based IT Service Desk that allows users to create and view support tickets while demonstrating modern DevOps practices for packaging, testing and deployment.

The project focuses on building a repeatable deployment workflow rather than only developing the application itself.

---

## 3. Project Objectives

The objectives of the project are:

1. Develop an IT Service Desk ticket-management application.
2. Implement a Python Flask REST API.
3. Persist ticket information in PostgreSQL.
4. Containerize application components using Docker.
5. Manage multiple services with Docker Compose.
6. Implement automated backend testing using pytest.
7. Store and manage source code using Git and GitHub.
8. Implement Continuous Integration using GitHub Actions.
9. Provision an AWS EC2 environment using AWS CLI.
10. Deploy the application to EC2.
11. Implement Continuous Deployment from GitHub to EC2.
12. Place Nginx in front of the backend as a reverse proxy.
13. Verify application availability using an HTTP health endpoint.
14. Document real deployment failures and their resolution.

---

## 4. Functional Scope

The application provides the following core functionality:

- Display the IT Service Desk interface.
- Create service tickets.
- Store tickets in PostgreSQL.
- Retrieve ticket information through the backend API.
- Validate required ticket information.
- Check API availability through `/api/health`.

The project also demonstrates the operational workflow required to build, test and deploy the application.

---

## 5. System Architecture

### 5.1 Application Architecture

```text
                         Internet / User
                                |
                                v
                         Nginx :80
                                |
                    +-----------+-----------+
                    |                       |
                    v                       v
              Frontend files          /api requests
                                            |
                                            v
                                     Flask / Gunicorn
                                            |
                                            v
                                      SQLAlchemy
                                            |
                                            v
                                     PostgreSQL 16
```

### 5.2 DevOps Architecture

```text
Developer
    |
    | git push
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +----------------------+
    |                      |
    v                      v
   CI                      CD
    |                      |
    | pytest               | SSH to EC2
    | Docker build         | git pull
    | frontend validation  | docker compose
    |                      | health check
    +----------+-----------+
               |
               v
            AWS EC2
               |
               v
       Docker Compose Stack
               |
       +-------+-------+
       |       |       |
     Nginx  Backend   DB
              |       |
           Gunicorn  PostgreSQL
```

---

## 6. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | HTML / JavaScript | User interface |
| Backend | Python / Flask | REST API and application logic |
| Application server | Gunicorn | Production WSGI server |
| ORM | Flask-SQLAlchemy | Database access |
| Database | PostgreSQL 16 | Persistent relational data |
| Web server | Nginx | Static content and reverse proxy |
| Containerization | Docker | Isolated application environments |
| Orchestration | Docker Compose | Multi-container application management |
| Testing | pytest | Automated backend tests |
| Version control | Git / GitHub | Source-code management |
| CI/CD | GitHub Actions | Automated validation and deployment |
| Cloud | AWS EC2 | Application hosting |
| OS | Ubuntu 24.04 LTS | EC2 operating system |

---

## 7. Why These Technologies Were Selected

### Flask

Flask is lightweight and suitable for implementing a focused REST API without unnecessary framework overhead.

### PostgreSQL

PostgreSQL provides a mature relational database with SQL support, transactions and persistent storage.

### Docker

Docker provides a reproducible runtime environment and packages application dependencies into containers.

### Docker Compose

The project contains multiple cooperating services. Docker Compose provides a single declarative configuration for running the frontend, backend and database together.

### Nginx

Nginx provides the public HTTP entry point and reverse-proxy layer between clients and the backend application.

### Gunicorn

Gunicorn provides a production-oriented WSGI server for running the Flask application.

### GitHub Actions

GitHub Actions integrates directly with the GitHub repository and automates CI/CD without requiring a separate CI server.

### AWS EC2

EC2 provides a practical cloud-hosted Linux environment on which the Dockerized application can be deployed and demonstrated.

---

## 8. Docker Implementation

The Compose application contains three services.

### 8.1 Database

```yaml
db:
  image: postgres:16-alpine
```

PostgreSQL stores service desk ticket data in a named Docker volume:

```text
postgres_data
```

### 8.2 Backend

The backend is built from:

```text
backend/Dockerfile
```

It runs Python 3.12, Flask and Gunicorn.

The backend connects to PostgreSQL through the Docker Compose service name:

```text
db
```

This works because Docker Compose provides service-name DNS on the application network.

### 8.3 Frontend

The frontend uses:

```text
nginx:1.27-alpine
```

The frontend files are mounted read-only into Nginx, and the Nginx configuration routes API traffic to the backend.

---

## 9. Database Design

The application uses PostgreSQL with:

```text
Database: servicedesk
User: servicedesk
```

The database is managed by the PostgreSQL Docker container.

The application uses SQLAlchemy for database interaction.

Database validation was performed using:

```bash
docker compose exec db psql -U servicedesk -d servicedesk
```

Inside PostgreSQL:

```sql
\dt
```

The ticket table was verified and a test ticket was persisted successfully.

PostgreSQL is intentionally not published as a public host port. The backend communicates with the database through the Docker network.

---

## 10. API Health Check

The backend exposes:

```text
GET /api/health
```

Local verification:

```bash
curl http://localhost/api/health
```

Expected response:

```json
{
  "service": "ticket-api",
  "status": "healthy"
}
```

The same health endpoint was verified after deployment on EC2.

This provides an application-level smoke test rather than relying only on container status.

---

## 11. Local Deployment

The application can be started locally with:

```bash
git clone https://github.com/sachinsnair96/capstone-it-service-desk.git
cd capstone-it-service-desk
cp .env.example .env
docker compose up -d --build
docker compose ps
```

The application can then be accessed through:

```text
http://localhost
```

Health verification:

```bash
curl http://localhost/api/health
```

---

## 12. Testing

Backend automated tests are implemented using pytest.

Tests cover application health and ticket-related API behavior, including validation of required ticket information.

Local test command:

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```

The same test suite is executed by GitHub Actions during CI.

---

## 13. Git and GitHub Workflow

The source code is maintained in Git.

Typical workflow:

```bash
git add .
git commit -m "Commit message"
git push origin main
```

The repository is hosted on GitHub:

```text
sachinsnair96/capstone-it-service-desk
```

Sensitive files are excluded from source control through `.gitignore`.

Excluded examples include:

```text
.env
*.pem
*.key
```

No production database password or EC2 private key is intended to be stored in the repository.

---

## 14. Continuous Integration

CI is implemented in:

```text
.github/workflows/ci.yml
```

### 14.1 CI Triggers

CI runs on:

- Push to `main`
- Push to `develop`
- Pull requests targeting `main`

### 14.2 Backend CI

The backend test job:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Sets the Python module path.
4. Installs development dependencies.
5. Runs pytest.

The workflow contains:

```yaml
env:
  PYTHONPATH: .
```

This ensures the application module can be resolved when tests run from the `backend` working directory.

### 14.3 Docker Build

The Docker build job waits for the backend test job:

```yaml
needs: backend-test
```

It then builds the backend image:

```bash
docker build -t capstone-backend:${{ github.sha }} ./backend
```

### 14.4 Frontend Validation

The workflow also executes the frontend's configured npm test command inside a Node 22 Alpine container.

This is a **frontend validation step**, not a full browser or application integration test.

---

## 15. CI Failure and Resolution

An initial CI execution failed because Python could not locate the backend application module.

The error was:

```text
ModuleNotFoundError: No module named 'app'
```

### Investigation

The backend job used:

```text
working-directory: backend
```

while the application module needed to be resolved relative to the project root.

### Resolution

The workflow was updated with:

```yaml
env:
  PYTHONPATH: .
```

After the correction, the CI workflow completed successfully.

### DevOps Lesson

The incident demonstrated the importance of understanding:

- Python import paths
- GitHub Actions working directories
- Environment variables
- Test execution context

---

## 16. AWS Infrastructure

The application was deployed to:

```text
AWS EC2
Region: ap-south-1
OS: Ubuntu 24.04 LTS
Instance type: t2.micro
```

The EC2 application directory is:

```text
/home/ubuntu/capstone-it-service-desk
```

Docker and Docker Compose were installed on the instance.

The EC2 instance was provisioned using AWS CLI.

---

## 17. AWS Key Pair

The EC2 key pair was created using AWS CLI.

The private key was stored outside the Git repository.

SSH private-key permissions were restricted using:

```bash
chmod 400 ~/Downloads/capstone-it-service-desk-key.pem
```

The private key was not intended to be committed to GitHub.

---

## 18. Security Group

The EC2 security group was configured for the application and administration requirements.

Relevant ports:

| Port | Protocol | Purpose |
|---|---|---|
| 22 | TCP | SSH administration / deployment |
| 80 | TCP | HTTP application access |
| 443 | TCP | HTTPS-ready web access |

PostgreSQL port 5432 is not published publicly by Docker Compose.

### Security Consideration

For production, SSH access should be restricted to trusted sources or replaced with a managed mechanism such as AWS Systems Manager where appropriate.

---

## 19. EC2 Deployment

The application repository was available on EC2 at:

```text
/home/ubuntu/capstone-it-service-desk
```

Deployment commands included:

```bash
cd /home/ubuntu/capstone-it-service-desk
docker compose up -d --build
docker compose ps
```

The deployment consists of:

```text
frontend
backend
db
```

The final container state was verified using:

```bash
docker compose ps
```

---

## 20. Continuous Deployment

CD is implemented in:

```text
.github/workflows/cd.yml
```

CD is triggered by:

```yaml
push:
  branches: ["main"]
```

The workflow:

1. Checks out the repository on the GitHub Actions runner.
2. Connects to EC2 using SSH.
3. Changes to the application directory.
4. Pulls the latest `main` branch.
5. Rebuilds and starts Docker Compose services.
6. Displays container status.
7. Runs the API health check.

The deployment uses GitHub Secrets:

```text
EC2_HOST
EC2_USER
EC2_SSH_KEY
```

Secret values are not stored directly in the workflow file.

---

## 21. CD Deployment Command

The deployment process executed on EC2 is equivalent to:

```bash
cd /home/ubuntu/capstone-it-service-desk
git pull origin main
docker compose down
docker compose up -d --build
docker compose ps
curl http://localhost/api/health
```

For this capstone, `docker compose down` followed by `up -d --build` provides a predictable redeployment process.

For a production environment, a rolling or controlled deployment strategy could reduce downtime.

---

## 22. Production Database / 502 Troubleshooting

During the initial EC2 deployment, the application returned:

```text
502 Bad Gateway
```

### Investigation

First, container status was checked:

```bash
docker compose ps
```

The backend container was repeatedly restarting.

Backend logs were then inspected:

```bash
docker compose logs backend --tail=100
```

The logs showed a SQLAlchemy/psycopg2 PostgreSQL connection error in which the hostname was parsed incorrectly.

### Root Cause

A special character in the PostgreSQL password conflicted with the PostgreSQL connection URI syntax.

The connection string used the database password directly inside a URI.

### Resolution

The production database credential was changed to a URL-safe value and the Docker database/application resources were recreated.

After the correction:

- PostgreSQL connection succeeded.
- Backend startup succeeded.
- Nginx could reach the backend.
- The 502 response was eliminated.
- `/api/health` returned `healthy`.

### Lesson

Database passwords used inside URI-style connection strings must be handled carefully. URI-reserved characters should be URL-encoded when they are part of a password, or a URL-safe credential can be used.

---

## 23. CD SSH Connectivity Troubleshooting

The initial CD deployment could not establish SSH connectivity to EC2.

### Root Cause

SSH access had initially been restricted to the developer workstation's public IP.

GitHub-hosted Actions runners do not originate from the developer's workstation IP, so the runner could not reach port 22.

### Investigation

The security-group rule was reviewed and TCP connectivity was tested using:

```bash
nc -vz -w 5 <EC2-PUBLIC-IP> 22
```

After correcting the SSH access configuration, TCP connectivity succeeded and the GitHub Actions deployment completed successfully.

### Production Improvement

A production implementation should avoid broad public SSH access where possible. AWS Systems Manager or another managed deployment/access mechanism can reduce the need for publicly accessible SSH.

---

## 24. Final Application Validation

Final validation included:

### Container status

```bash
docker compose ps
```

### Local EC2 health check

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

### Public application

The application was successfully accessed through the EC2 public address during the deployment demonstration.

Because EC2 public IP addresses can change, the public address is intentionally not treated as a permanent application URL in this document.

---

## 25. Security Considerations

The following practices were applied:

- Production `.env` files are excluded from Git.
- EC2 private `.pem` keys are excluded from Git.
- Generic `.key` files are excluded from Git.
- GitHub Actions deployment credentials are stored as GitHub Secrets.
- PostgreSQL is not publicly exposed through Docker port publishing.
- The application uses a private Docker service-to-service database connection.
- SSH private-key file permissions were restricted.

### Recommended production improvements

For a larger production deployment, the following could be added:

- AWS Secrets Manager or SSM Parameter Store
- HTTPS with a domain name
- AWS RDS for managed PostgreSQL
- Container vulnerability scanning
- Centralized logs and monitoring
- Automated database backups
- Least-privilege IAM
- Managed deployment/access through AWS Systems Manager
- Controlled or rolling deployments

These are future improvements and are not claimed as implemented features of the current capstone.

---

## 26. Limitations

The current implementation is intentionally sized for a capstone demonstration.

Known limitations include:

1. Deployment uses SSH from GitHub Actions.
2. The EC2 deployment uses a single server.
3. PostgreSQL runs as a container rather than a managed database service.
4. The CD workflow recreates the Compose services and can introduce short downtime.
5. The frontend CI step is validation rather than a full browser-based automated test.
6. The application does not implement a full enterprise authentication/authorization system.
7. Production monitoring and centralized logging are not implemented.

These limitations provide clear opportunities for future improvement.

---

## 27. Future Enhancements

Potential improvements include:

- HTTPS and DNS using a domain name.
- AWS Application Load Balancer.
- AWS RDS PostgreSQL.
- AWS Secrets Manager.
- AWS Systems Manager for deployment/access.
- Docker image vulnerability scanning with Trivy.
- Centralized application and infrastructure logging.
- Monitoring and alerting.
- Automated database backups.
- Blue-green or rolling deployment.
- Role-based authentication and authorization.
- Expanded API and frontend test coverage.

---

## 28. Screenshot Evidence

All evidence is stored under:

```text
docs/screenshots/
```

### Project Setup and Local Application

1. `01_project_setup.png`
2. `02_docker_compose.png`
3. `03_environment_config.png`
4. `04.1_docker_engine_running.png`
5. `04_docker_compose_validation.png`
6. `05_docker_build_success_container_build.png`
7. `06_containers_running.png`
8. `07_application_home.png`
9. `08_api_health_check.png`
10. `09_ticket_created.png`
11. `10_database_table_structure.png`
12. `11_database_ticket_record.png`

### Git and GitHub

13. `12_git_staging_files.png`
14. `13_git_initial_commit.png`
15. `14_git_remote_configured.png`
16. `15_git_push_success.png`

### CI/CD

17. `16_ci_cd_pipeline_failed.png`
18. `16a_ci_pipeline_running_after_fix.png`
19. `17_ci_pipeline_success.png`
20. `17a_ci_pipeline_success.png`
21. `18_cd_pipeline_failed.png`

### AWS / EC2 Provisioning

22. `19_aws_cli_authentication.png`
23. `20_ec2_key_pair_created.png`
24. `21_security_group_rules.png`
25. `22_ubuntu_ami_lookup.png`
26. `23_ec2_instance_created.png`
27. `24_ec2_running_public_ip.png`
28. `25_ec2_ssh_docker_verification.png`
29. `25_ec2_ssh_login_success.png`
30. `26_ec2_git_clone_project.png`
31. `27_ec2_environment_configuration.png`

### EC2 Deployment and Troubleshooting

32. `28_ec2_docker_compose_deployment.png`
33. `29_ec2_container_status.png`
34. `30_ec2_application_live.png`
35. `31_ec2_backend_issue_resolution.png`
36. `31_ec2_backend_restart_issue.png`
37. `32_ec2_public_health_check.png`
38. `33_github_actions_cd_success.png`


---

## 29. Evidence Interpretation

The screenshots demonstrate the project lifecycle in sequence:

```text
Project setup
    ↓
Docker configuration
    ↓
Local container build
    ↓
Application validation
    ↓
Database validation
    ↓
Git/GitHub
    ↓
CI failure
    ↓
CI correction
    ↓
CI success
    ↓
CD failure
    ↓
AWS CLI provisioning
    ↓
EC2 deployment
    ↓
Backend troubleshooting
    ↓
Public health check
    ↓
Successful CD
```

The failure screenshots are intentionally retained because they demonstrate troubleshooting and root-cause resolution rather than only showing the final successful state.

---

## 30. Repository Structure

```text
capstone-it-service-desk/
|
+-- .github/
|   +-- workflows/
|       +-- ci.yml
|       +-- cd.yml
|
+-- backend/
|   +-- app.py
|   +-- models.py
|   +-- Dockerfile
|   +-- requirements.txt
|   +-- requirements-dev.txt
|
+-- frontend/
|   +-- index.html
|   +-- package.json
|
+-- nginx/
|   +-- nginx.conf
|
+-- docs/
|   +-- capstone-submission.md
|   +-- IT-Service-Desk-Capstone-Documentation.docx
|   +-- submission-plan.md
|   +-- userdata.sh
|   +-- screenshots/
|
+-- docker-compose.yml
+-- .env.example
+-- .gitignore
+-- README.md
```

---

## 31. EC2 User Data

The repository includes:

```text
docs/userdata.sh
```

The script installs the required server software:

- Docker
- Docker Compose v2
- Git

It also enables and starts Docker and adds the `ubuntu` user to the Docker group.

The script contains no production credentials.

---

## 32. Project Verification Summary

| Area | Status |
|---|---|
| Application development | Complete |
| Flask backend | Complete |
| PostgreSQL integration | Complete |
| Docker containerization | Complete |
| Docker Compose | Complete |
| Backend automated tests | Complete |
| Git/GitHub | Complete |
| GitHub Actions CI | Complete |
| AWS EC2 deployment | Complete |
| GitHub Actions CD | Complete |
| Nginx reverse proxy | Complete |
| Application health check | Complete |
| Production troubleshooting evidence | Complete |
| Documentation | Complete after final cleanup |

---

## 33. Conclusion

The IT Service Desk capstone demonstrates an end-to-end DevOps workflow rather than only an application build.

The project covers:

- Application development
- REST API implementation
- PostgreSQL persistence
- Docker containerization
- Docker Compose orchestration
- Automated backend testing
- Git/GitHub source control
- GitHub Actions CI
- AWS EC2 provisioning
- GitHub Actions CD
- SSH-based deployment
- Nginx reverse proxying
- Application health validation
- Production troubleshooting
- Root-cause analysis
- Security considerations

The project also demonstrates practical DevOps troubleshooting through real CI, database/backend and deployment connectivity failures followed by documented corrective actions.

**Project Status: COMPLETE**

---

## 34. Viva Preparation

The following areas should be understood before the project evaluation:

1. Explain the application architecture.
2. Explain Docker image vs container.
3. Explain Docker Compose service networking.
4. Explain Flask, Gunicorn and WSGI.
5. Explain PostgreSQL and SQLAlchemy.
6. Explain Nginx reverse proxying.
7. Explain CI vs CD.
8. Explain the GitHub Actions workflows line-by-line.
9. Explain AWS EC2, VPC, subnet and security groups.
10. Explain SSH and GitHub Secrets.
11. Explain the CI failure and `PYTHONPATH` correction.
12. Explain the PostgreSQL connection/502 incident.
13. Explain the CD SSH connectivity failure.
14. Explain how the final health check proves application availability.
15. Explain what you would change for a production-scale deployment.
