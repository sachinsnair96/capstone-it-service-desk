# IT Service Desk – Capstone Project Submission

## 1. Executive Summary

The IT Service Desk is a production-oriented, containerized ticket-management application developed as a DevOps capstone project. The project demonstrates the complete delivery lifecycle from local development and Docker-based testing through Git/GitHub, GitHub Actions CI/CD, infrastructure provisioning with Terraform, and deployment to AWS ECS Fargate.

The final production-ready-v2 architecture uses:

- **Frontend:** HTML / JavaScript
- **Reverse proxy/web server:** Nginx
- **Backend:** Python Flask
- **Application server:** Gunicorn
- **Database:** Amazon RDS for PostgreSQL 16
- **ORM/database access:** Flask-SQLAlchemy
- **Containerization:** Docker
- **Container orchestration:** Amazon ECS Fargate
- **Container registry:** Amazon ECR
- **Load balancing:** Application Load Balancer
- **Secrets:** AWS Secrets Manager
- **Logging:** Amazon CloudWatch Logs
- **Infrastructure as Code:** Terraform
- **Networking:** Amazon VPC, public/private subnets, security groups and VPC endpoints
- **Source control:** Git and GitHub
- **CI/CD:** GitHub Actions

The production-ready-v2 deployment was verified in AWS Region `ap-south-1`. The ECS service reached steady state with one desired and one running task, both the backend and Nginx containers reported healthy status, the ALB target was healthy, RDS PostgreSQL was available, and the application/API were successfully tested through the ALB.

The project retains the earlier EC2 deployment history as part of the capstone evidence and troubleshooting narrative, while production-ready-v2 represents the final cloud architecture.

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
5. Manage the local multi-container application with Docker Compose.
6. Implement automated backend testing using pytest.
7. Store and manage source code using Git and GitHub.
8. Implement Continuous Integration using GitHub Actions.
9. Implement Continuous Deployment workflows.
10. Provision AWS infrastructure using Terraform.
11. Deploy the production-ready application to Amazon ECS Fargate.
12. Store container images in Amazon ECR.
13. Place an Application Load Balancer in front of the ECS service.
14. Use Amazon RDS PostgreSQL for managed persistent database storage.
15. Store the production database connection string in AWS Secrets Manager.
16. Send ECS container logs to Amazon CloudWatch Logs.
17. Use private subnets for ECS and RDS resources.
18. Use VPC endpoints for required AWS service connectivity.
19. Verify ALB target health, ECS task health, RDS availability and application API health.
20. Document real deployment failures and their resolution.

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

### 5.1 Production-Ready-v2 AWS Architecture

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
                |                                   |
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

Supporting AWS services:

Amazon ECR
  +-- Backend container image
  +-- Frontend container image

AWS Secrets Manager
  +-- DATABASE_URL

Amazon CloudWatch
  +-- ECS container logs

VPC Endpoints
  +-- ECR API
  +-- ECR Docker
  +-- CloudWatch Logs
  +-- Secrets Manager
  +-- S3
```

### 5.2 Application Request Flow

```text
User
 |
 v
Application Load Balancer :80
 |
 v
ECS Fargate task
 |
 +--> Nginx :80
 |      |
 |      +--> Static frontend
 |      |
 |      +--> /api/* reverse proxy
 |              |
 |              v
 |          Flask / Gunicorn :5000
 |              |
 |              v
 |          SQLAlchemy
 |              |
 |              v
 |          RDS PostgreSQL :5432
 |
 +--> CloudWatch Logs
```

### 5.3 Infrastructure-as-Code Flow

```text
Terraform configuration
        |
        v
AWS VPC / Subnets / Routes
        |
        +--> Security Groups
        +--> VPC Endpoints
        |
        +--> ECR repositories
        +--> RDS PostgreSQL
        +--> Secrets Manager
        +--> CloudWatch Logs
        +--> ECS Cluster
        +--> ECS Task Definition
        +--> ECS Service
        +--> Application Load Balancer
```

### 5.4 DevOps Lifecycle

```text
Developer
    |
    v
Git / GitHub
    |
    +-------------------+
    |                   |
    v                   v
   CI                  CD / Deployment
    |                   |
 pytest                 v
 Docker build       AWS environment
 Frontend validation     |
                         v
                 ECS Fargate / ALB
                         |
                         v
                Application validation
```

---

## 6. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | HTML / JavaScript | User interface |
| Backend | Python / Flask | REST API and application logic |
| Application server | Gunicorn | Production WSGI server |
| ORM | Flask-SQLAlchemy | Database access |
| Database | Amazon RDS PostgreSQL 16 | Managed persistent relational storage |
| Web server | Nginx 1.27-alpine | Static content and reverse proxy |
| Containerization | Docker | Isolated application environments |
| Local orchestration | Docker Compose | Local multi-container application |
| Container orchestration | Amazon ECS Fargate | Serverless container runtime |
| Registry | Amazon ECR | Container image storage |
| Load balancing | Application Load Balancer | Public HTTP entry point |
| Secrets | AWS Secrets Manager | Secure database connection storage |
| Logging | Amazon CloudWatch Logs | ECS container logs |
| Networking | Amazon VPC | Isolated AWS network |
| Infrastructure as Code | Terraform | Repeatable AWS provisioning |
| Testing | pytest | Automated backend tests |
| Version control | Git / GitHub | Source-code management |
| CI/CD | GitHub Actions | Automated validation and delivery |
| AWS Region | ap-south-1 | Deployment region |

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

## 16. AWS Infrastructure – Production-Ready-v2

The final production-ready-v2 infrastructure is provisioned with Terraform in AWS Region:

```text
ap-south-1
```

The deployment contains:

- Amazon VPC
- Public and private subnets across Availability Zones
- Internet Gateway and route tables
- Security groups
- VPC endpoints
- Amazon ECR repositories
- Amazon ECS cluster
- ECS Fargate task definition
- ECS service
- Application Load Balancer
- ALB target group and listener
- Amazon RDS PostgreSQL
- AWS Secrets Manager
- Amazon CloudWatch Log Group

The final Terraform configuration is located under:

```text
terraform/
```

Terraform validation reached a no-change state after deployment, confirming that the deployed AWS resources matched the configuration.

### 16.1 Terraform Structure

The main Terraform configuration is separated into focused files:

```text
terraform/
├── providers.tf
├── variables.tf
├── networking.tf
├── networking_private.tf
├── security.tf
├── endpoints.tf
├── ecr.tf
├── rds.tf
├── secrets.tf
├── iam.tf
├── logging.tf
├── ecs.tf
├── task_definition.tf
├── ecs_service.tf
└── alb.tf
```

Terraform state and generated plan files are excluded from Git through `.gitignore`.

### 16.2 Networking

The application uses public subnets for the ALB and private subnets for ECS and RDS.

The production traffic path is:

```text
Internet
   |
   v
Public ALB
   |
   v
Private ECS Fargate task
   |
   v
Private RDS PostgreSQL
```

AWS service connectivity required by the private workload is supported through VPC endpoints for:

```text
ECR API
ECR Docker
CloudWatch Logs
Secrets Manager
S3
```

### 16.3 Security Groups

The architecture separates traffic by function:

```text
Internet
   |
   | HTTP :80
   v
ALB Security Group
   |
   | Application traffic
   v
ECS Security Group
   |
   | PostgreSQL :5432
   v
RDS Security Group
```

RDS is not publicly accessible.

### 16.4 Amazon ECR

Two ECR repositories are used:

```text
it-service-desk-backend
it-service-desk-frontend
```

The deployed ECS task definition references the versioned `v2` container images.

### 16.5 Amazon RDS PostgreSQL

The final deployment uses:

```text
Engine: PostgreSQL
Version: 16
Instance class: db.t3.micro
Allocated storage: 20 GiB
Storage type: gp3
Storage encryption: enabled
Public accessibility: disabled
Backup retention: 7 days
```

The RDS instance was verified as:

```text
it-service-desk-postgres
Status: available
```

### 16.6 AWS Secrets Manager

The production database connection string is stored in AWS Secrets Manager.

The ECS task definition injects the secret into the backend container as:

```text
DATABASE_URL
```

The repository does not contain the production database password.

### 16.7 Amazon CloudWatch Logs

ECS containers use the AWS Logs driver and send application logs to:

```text
/ecs/it-service-desk
```

Separate log streams were verified for:

```text
backend
nginx
```

### 16.8 ECS Fargate

The ECS cluster is:

```text
it-service-desk-cluster
```

The service is:

```text
it-service-desk-service
```

Final service status:

```text
Status: ACTIVE
Desired: 1
Running: 1
Pending: 0
```

The running task contained:

```text
backend
nginx
```

Both containers reported healthy status.

### 16.9 Application Load Balancer

The ALB is:

```text
it-service-desk-alb
```

The target group is:

```text
it-service-desk-tg
```

The target was verified as:

```text
healthy
```

The ALB public DNS name was:

```text
it-service-desk-alb-1335758492.ap-south-1.elb.amazonaws.com
```

This DNS name is AWS-generated and should not be treated as a permanent custom application URL.

---

## 17. Production-Ready-v2 Deployment Verification

The final deployment was verified using AWS CLI and HTTP requests.

### 17.1 ECS Service

```bash
aws ecs describe-services   --cluster it-service-desk-cluster   --services it-service-desk-service   --region ap-south-1
```

Final state:

```text
Desired: 1
Running: 1
Pending: 0
Status: ACTIVE
```

The ECS service events reported:

```text
deployment completed
steady state
```

### 17.2 ECS Task Health

The running task was verified as:

```text
LastStatus: RUNNING
HealthStatus: HEALTHY
```

Container health:

```text
backend: RUNNING / HEALTHY
nginx:   RUNNING / HEALTHY
```

### 17.3 ALB Target Health

The target group returned:

```text
State: healthy
```

### 17.4 RDS Availability

RDS returned:

```text
Identifier: it-service-desk-postgres
Engine: postgres
Status: available
```

### 17.5 Backend Logs

CloudWatch backend logs showed Gunicorn starting successfully:

```text
Starting gunicorn 23.0.0
Listening at: http://0.0.0.0:5000
Booting worker
```

### 17.6 Application Health

The production ALB was tested with:

```bash
curl -i "http://$ALB_DNS/api/health"
```

Response:

```json
{"service":"ticket-api","status":"healthy"}
```

### 17.7 Ticket Creation

A production API test created a ticket successfully:

```text
HTTP/1.1 201 CREATED
```

The ticket response included:

```text
id: 1
priority: High
status: Open
title: AWS ECS Production Test
```

A subsequent GET request returned the persisted ticket:

```text
GET /api/tickets
HTTP/1.1 200 OK
```

### 17.8 Browser Validation

The frontend was accessed through the ALB and successfully displayed:

- IT Service Desk interface
- Create Ticket form
- Ticket list
- Existing test tickets
- Close Ticket controls

A ticket created through the UI was also displayed successfully.

---

## 18. Production-Ready-v2 Troubleshooting

### 18.1 Backend Database URL / 502 Incident

During the ECS deployment, an earlier task experienced a backend database URL problem.

The investigation used:

```bash
aws ecs describe-tasks
aws logs describe-log-streams
aws logs get-log-events
```

The issue was traced to the database connection URL handling.

The Terraform configuration was corrected so that the production database credential used by the application was URL-safe.

After the correction:

- The secret was updated.
- The ECS task definition consumed the corrected `DATABASE_URL`.
- The backend became healthy.
- The ECS service reached steady state.
- The ALB target became healthy.
- The API returned HTTP 200.
- Ticket creation returned HTTP 201.

This incident is retained in the evidence because it demonstrates real cloud troubleshooting and root-cause resolution.

### 18.2 ECS Service Stabilization

During deployment, ECS drained previous tasks and registered replacement targets.

The service events showed the expected sequence:

```text
deregister old target
start replacement task
register target
deployment completed
steady state
```

The final state was one healthy running task.

---

## 19. Earlier EC2 Deployment and CI/CD History

Before production-ready-v2, the application was successfully deployed to an AWS EC2 environment using Docker Compose and GitHub Actions.

The EC2 deployment remains part of the capstone's historical DevOps progression.

The earlier architecture was:

```text
Internet
   |
   v
Nginx
   |
   v
Flask / Gunicorn
   |
   v
PostgreSQL container
```

The EC2 phase demonstrated:

- AWS CLI provisioning
- EC2 key-pair management
- Security groups
- SSH access
- Docker installation
- Docker Compose deployment
- GitHub Actions CD
- Production troubleshooting
- Public health verification

The project then evolved to production-ready-v2 to demonstrate a more cloud-native architecture using ECS Fargate, ECR, ALB, RDS, Secrets Manager, CloudWatch and Terraform.

### 19.1 Earlier CI Failure

The initial CI execution failed because Python could not locate the backend application module:

```text
ModuleNotFoundError: No module named 'app'
```

The issue was corrected with:

```yaml
env:
  PYTHONPATH: .
```

### 19.2 Earlier CD SSH Failure

The initial EC2 CD workflow could not reach SSH because access had been restricted to the developer workstation's public IP.

GitHub-hosted Actions runners originate from different public IP ranges.

Connectivity was investigated with:

```bash
nc -vz -w 5 <EC2-PUBLIC-IP> 22
```

The access configuration was corrected and the CD workflow subsequently succeeded.

These earlier incidents are preserved as evidence of troubleshooting and operational learning.

---

## 24. Final Application Validation

Final production-ready-v2 validation included:

### ECS Service

```text
ACTIVE
Desired: 1
Running: 1
Pending: 0
```

### ECS Task

```text
RUNNING
HEALTHY
```

### Containers

```text
backend: RUNNING / HEALTHY
nginx:   RUNNING / HEALTHY
```

### ALB Target

```text
healthy
```

### RDS

```text
available
```

### API

```text
GET /api/health
HTTP 200
```

### Ticket Creation

```text
POST /api/tickets
HTTP 201
```

### Ticket Retrieval

```text
GET /api/tickets
HTTP 200
```

### Terraform

Final validation returned:

```text
No changes. Your infrastructure matches the configuration.
```

This combination of infrastructure, container, load-balancer, database and application-level checks provides stronger evidence than relying on a single health check.

---

## 25. Security Considerations

The production-ready-v2 implementation applies the following controls:

- Production credentials are not stored in the repository.
- `.env` files are excluded from Git.
- Private key files are excluded from Git.
- Terraform state files are excluded from Git.
- Terraform plan files are excluded from Git.
- The production database password is generated by Terraform and stored through AWS Secrets Manager.
- ECS receives `DATABASE_URL` through Secrets Manager.
- RDS is not publicly accessible.
- ECS workloads run in private subnets.
- The ALB is the public application entry point.
- Security groups restrict traffic between ALB, ECS and RDS.
- Storage encryption is enabled for RDS.
- CloudWatch is used for container logging.
- VPC endpoints provide private connectivity to required AWS services.

### Recommended additional production controls

For a larger production environment, the following could be added:

- HTTPS using ACM and a custom domain.
- AWS WAF on the Application Load Balancer.
- Multi-AZ RDS deployment.
- ECS service autoscaling.
- Container vulnerability scanning.
- Centralized security monitoring.
- AWS Systems Manager for administrative access.
- More restrictive IAM policies.
- Automated backup and disaster-recovery procedures.
- Blue/green or rolling deployment strategy.
- Application authentication and authorization.

These are recommendations and are not claimed as implemented features unless explicitly demonstrated by the project evidence.

---

## 26. Infrastructure Cost / Capstone Scope

The production-ready-v2 architecture is intentionally sized for a capstone demonstration.

The deployment uses small AWS resources such as:

```text
ECS Fargate
RDS db.t3.micro
20 GiB RDS storage
1 ECS task
1 Application Load Balancer
```

Before leaving the AWS environment running for extended periods, resource usage and AWS billing should be reviewed.

For a real production system, capacity, availability, backup, monitoring and scaling requirements should be sized according to workload.

---

## 27. Limitations

The current implementation is intentionally sized for a capstone demonstration.

Known limitations include:

1. ECS service desired count is currently 1.
2. The ALB uses HTTP rather than HTTPS.
3. A custom DNS name is not configured.
4. RDS is deployed as a single instance rather than a Multi-AZ production configuration.
5. ECS autoscaling is not demonstrated.
6. The application does not implement a full enterprise authentication/authorization system.
7. The frontend validation in CI is not a full browser-based end-to-end test.
8. Production deployment automation is represented separately from the earlier EC2 SSH-based CD workflow.
9. Advanced monitoring and alerting are not implemented.

These limitations provide clear opportunities for future improvement.

---

## 28. Future Enhancements

Potential improvements include:

- HTTPS with ACM and Route 53.
- AWS WAF.
- ECS service autoscaling.
- Multi-AZ RDS.
- Automated database backups and disaster recovery.
- Blue/green or rolling ECS deployments.
- Container vulnerability scanning with Trivy.
- Centralized monitoring and alerting.
- AWS Systems Manager for administration.
- Least-privilege IAM refinement.
- Role-based authentication and authorization.
- Expanded API and frontend test coverage.
- Production dashboards for ECS, ALB and RDS.

---

## 29. Screenshot Evidence

All project and deployment evidence is stored under:

```text
docs/screenshots/
```

### Project Setup and Local Application

1. `01_project_setup.png`
2. `02_docker_compose.png`
3. `03_environment_config.png`
4. `04_docker_compose_validation.png`
5. `04.1_docker_engine_running.png`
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

### AWS / EC2 History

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
32. `28_ec2_docker_compose_deployment.png`
33. `29_ec2_container_status.png`
34. `30_ec2_application_live.png`
35. `31_ec2_backend_issue_resolution.png`
36. `31_ec2_backend_restart_issue.png`
37. `32_ec2_public_health_check.png`
38. `33_github_actions_cd_success.png`

### Production-Ready-v2 Baseline and Application Packaging

39. `34_v2_baseline_repository.png`
40. `35_ecs_nginx_configuration.png`
41. `36_frontend_docker_image_build.png`
42. `37_frontend_container_validation.png`

### Terraform Infrastructure

43. `38_terraform_init.png`
44. `39_terraform_validate.png`
45. `40_terraform_networking_plan.png`
46. `41_terraform_security_groups_plan.png`
47. `42_terraform_ecr_plan.png`
48. `43_backend_docker_image_build.png`
49. `44_secrets_manager_terraform_validation.png`
50. `45_rds_terraform_plan.png`
51. `46_aws_ecs_cluster.main.png`
52. `47_ecs_iam_execution_role_plan.png`
53. `48_cloudwatch_log_group_plan.png`
54. `49_ecs_task_definition_plan.png`
55. `50_secure_secrets_plan.png`
56. `51_ecs_secure_task_definition_plan.png`
57. `52_application_load_balancer_plan.png`
58. `53_ecs_service_plan.png`
59. `54_vpc_endpoints_plan.png`

### ECR and Pre-Deployment Validation

60. `55_ecr_repositories_created.png`
61. `55_ecr_terraform_verified.png`
62. `56_ecr_docker_login.png`
63. `56_ecr_repositories_verified.png`
64. `57_ecr_docker_login.png`
65. `57_ecr_v2_images_verified.png`
66. `58_ecr_v2_images_verified.png`
67. `59_final_terraform_plan.png`
68. `60_pre_deployment_resource_plan.png`
69. `61_security_git_check.png`
70. `62_final_saved_terraform_plan.png`

### IAM and ECS Deployment

71. `63_iam_permission_verification.png`
72. `64_iam_capstone_deployment_permissions.png`
73. `65_post_iam_terraform_plan.png`
74. `66_ecs_service_linked_role_verified.png`
75. `67_ecs_service_final_plan.png`
76. `68_ecs_service_created.png`
77. `69_ecs_service_status.png`
78. `70_ecs_service_events.png`
79. `70_ecs_stopped_task_reason.png`

### Production Application and Troubleshooting

80. `70_frontend_application_success.png`
81. `70_frontend_browser_success.png`
82. `71_ecs_cloudwatch_log_streams.png`
83. `71_frontend_ticket_created.png`
84. `72_backend_database_url_error.png`
85. `72_terraform_no_changes.png`
86. `73_database_url_fix_validation.png`
87. `73_ecs_service_healthy.png`
88. `74_alb_target_healthy.png`
89. `74_database_secret_replacement_plan.png`
90. `75_database_secret_updated.png`
91. `75_rds_available.png`
92. `76_terraform_final_no_changes.png`

The evidence sequence demonstrates the migration from the original application and EC2 workflow to the final Terraform-managed ECS Fargate architecture.

---

## 30. Evidence Interpretation

The screenshots demonstrate the project lifecycle in sequence:

```text
Project setup
    ↓
Docker application
    ↓
Local testing
    ↓
Git/GitHub
    ↓
CI/CD history
    ↓
EC2 deployment
    ↓
Production troubleshooting
    ↓
Production-ready-v2 baseline
    ↓
Terraform networking
    ↓
Security groups
    ↓
ECR
    ↓
RDS
    ↓
Secrets Manager
    ↓
ECS
    ↓
Application Load Balancer
    ↓
VPC endpoints
    ↓
IAM verification
    ↓
ECS service deployment
    ↓
CloudWatch logs
    ↓
Database URL troubleshooting
    ↓
ECS healthy
    ↓
ALB target healthy
    ↓
RDS available
    ↓
Terraform final no changes
    ↓
Application and ticket validation
```

Failure screenshots are intentionally retained because they demonstrate troubleshooting and root-cause resolution rather than only showing the final successful state.

---

## 31. Repository Structure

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
|   +-- nginx.ecs.conf
|
+-- terraform/
|   +-- providers.tf
|   +-- variables.tf
|   +-- networking.tf
|   +-- networking_private.tf
|   +-- security.tf
|   +-- endpoints.tf
|   +-- ecr.tf
|   +-- rds.tf
|   +-- secrets.tf
|   +-- iam.tf
|   +-- logging.tf
|   +-- ecs.tf
|   +-- task_definition.tf
|   +-- ecs_service.tf
|   +-- alb.tf
|
+-- docs/
|   +-- capstone-submission.md
|   +-- IT-Service-Desk-Capstone-Documentation.docx
|   +-- submission-plan.md
|   +-- userdata.sh
|   +-- screenshots/
|
+-- Dockerfile.frontend
+-- docker-compose.yml
+-- .env.example
+-- .gitignore
+-- README.md
```

Terraform state, generated plans and local Terraform working directories are intentionally excluded from source control.

---

## 32. EC2 User Data

The repository includes:

```text
docs/userdata.sh
```

The script installs the required server software for the earlier EC2 deployment:

- Docker
- Docker Compose v2
- Git

It also enables and starts Docker and adds the `ubuntu` user to the Docker group.

The script contains no production credentials.

The EC2 deployment is historical evidence; production-ready-v2 uses ECS Fargate instead.

---

## 33. Project Verification Summary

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
| Earlier EC2 deployment | Complete |
| Earlier GitHub Actions CD | Complete |
| Terraform infrastructure | Complete |
| Amazon ECR | Complete |
| Amazon ECS Fargate | Complete |
| Application Load Balancer | Complete |
| Amazon RDS PostgreSQL | Complete |
| AWS Secrets Manager | Complete |
| CloudWatch Logs | Complete |
| VPC endpoints | Complete |
| ECS health checks | Complete |
| ALB target health | Complete |
| RDS availability validation | Complete |
| Production API health check | Complete |
| Production ticket creation | Complete |
| Production browser validation | Complete |
| Troubleshooting evidence | Complete |
| Documentation | Complete after final cleanup |

---

## 34. Conclusion

The IT Service Desk capstone demonstrates an end-to-end DevOps and cloud deployment workflow.

The project progressed from:

```text
Local Docker application
        ↓
Git / GitHub
        ↓
GitHub Actions CI/CD
        ↓
AWS EC2 deployment
        ↓
Production troubleshooting
        ↓
Terraform infrastructure
        ↓
ECR
        ↓
ECS Fargate
        ↓
Application Load Balancer
        ↓
RDS PostgreSQL
        ↓
Secrets Manager
        ↓
CloudWatch Logs
        ↓
Private VPC networking
        ↓
Production application validation
```

The final production-ready-v2 environment was successfully validated through multiple independent layers:

- Terraform reported no infrastructure drift.
- ECS service was ACTIVE with one running task.
- Backend and Nginx containers were healthy.
- ALB target health was healthy.
- RDS PostgreSQL was available.
- CloudWatch contained backend and Nginx logs.
- `/api/health` returned HTTP 200.
- Ticket creation returned HTTP 201.
- Ticket retrieval returned HTTP 200.
- The frontend successfully displayed the production ticket data.

The project therefore demonstrates not only application development, but also infrastructure automation, cloud networking, container orchestration, secrets management, observability, troubleshooting and production verification.

**Project Status: COMPLETE – PRODUCTION-READY-V2**

---

## 35. Viva Preparation

The following areas should be understood before the project evaluation:

1. Explain the application architecture.
2. Explain Docker image vs container.
3. Explain Docker Compose service networking.
4. Explain Flask, Gunicorn and WSGI.
5. Explain PostgreSQL and SQLAlchemy.
6. Explain Nginx reverse proxying.
7. Explain CI vs CD.
8. Explain the GitHub Actions workflows.
9. Explain Terraform and Infrastructure as Code.
10. Explain AWS VPC, public/private subnets and route tables.
11. Explain security groups and traffic flow.
12. Explain Amazon ECR and why images are stored there.
13. Explain ECS cluster, task definition, task and service.
14. Explain Fargate versus EC2 launch type.
15. Explain the Application Load Balancer and target group.
16. Explain RDS PostgreSQL and why it is private.
17. Explain AWS Secrets Manager and ECS secret injection.
18. Explain CloudWatch container logging.
19. Explain VPC endpoints and private AWS service access.
20. Explain the database URL / 502 troubleshooting incident.
21. Explain the ECS deployment stabilization sequence.
22. Explain how ALB target health is determined.
23. Explain how the final health check proves application availability.
24. Explain how ticket creation proves the application can reach the database.
25. Explain what you would change for a production-scale deployment.

---

## 36. Final Production State

```text
AWS Region
  ap-south-1

ECS Cluster
  it-service-desk-cluster

ECS Service
  it-service-desk-service
  ACTIVE
  Desired: 1
  Running: 1

ECS Task
  RUNNING
  HEALTHY

Containers
  backend   HEALTHY
  nginx     HEALTHY

ALB
  it-service-desk-alb

Target Group
  it-service-desk-tg
  healthy

RDS
  it-service-desk-postgres
  PostgreSQL
  available

CloudWatch
  /ecs/it-service-desk

Secrets Manager
  it-service-desk/database

Terraform
  No changes
  Infrastructure matches configuration

Application
  /api/health -> HTTP 200
  POST /api/tickets -> HTTP 201
  GET /api/tickets -> HTTP 200
```

**Final status: PRODUCTION-READY-V2 VERIFIED**
