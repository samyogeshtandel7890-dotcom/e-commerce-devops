Mini E-commerce Application — Docker & AWS Deployment

1. Project Overview

This project demonstrates the containerization and deployment of an existing Flask-based Mini E-commerce application using Docker, Docker Compose, and AWS EC2.

The application uses Flask for backend application logic, MySQL for persistent data storage, and Nginx as a reverse proxy.

The main objective was to take an existing application and perform the DevOps tasks required to containerize, configure, and deploy it on AWS.

2. Architecture

                 Internet
                    |
                    |
              AWS EC2 Instance
                    |
                 Port 80
                    |
              Nginx Container
                    |
               Port 5000
                    |
              Flask Backend
                    |
               MySQL:3306
                    |
             Persistent Volume

Services

Service| Technology| Purpose
Frontend| Nginx| Reverse proxy and HTTP entry point
Backend| Python / Flask| Application logic
Database| MySQL 8.0| Persistent application data

All three containers communicate through a dedicated Docker network.

3. Application Features

- Product listing
- Add products to cart
- Shopping cart
- Checkout
- Admin panel
- Product management
- Order history

4. Technologies Used

- Linux / Amazon Linux
- Docker
- Docker Compose
- Python
- Flask
- MySQL 8.0
- Nginx
- AWS EC2
- Git and GitHub

5. Docker Implementation

Backend

- Created a Dockerfile for the Flask application.
- Installed Python dependencies inside the Docker image.
- Configured Flask to listen on "0.0.0.0:5000".

Frontend

- Configured Nginx as a reverse proxy.
- Forwarded incoming application requests to the Flask backend.

Database

- Used the official MySQL 8.0 Docker image.
- Configured database environment variables.
- Created a persistent Docker volume for database storage.
- Configured a MySQL health check.

Docker Compose

Docker Compose manages all three application services.

Implemented:

- Custom Docker network.
- Persistent database volume.
- Service dependencies.
- MySQL health check.
- Container restart policies ("unless-stopped").

6. AWS EC2 Deployment

The containerized application was deployed on an AWS EC2 instance.

Deployment Configuration

Configuration| Value
Cloud Provider| AWS
Region| ap-south-1
Instance Type| t3.small
Operating System| Amazon Linux
Application Port| 80
Deployment Method| Docker Compose

Security Group Configuration

Port| Purpose| Access
22| SSH| Restricted to administrator IP
80| HTTP| Public
3306| MySQL| Not publicly exposed
5000| Flask| Not publicly exposed

Nginx handles incoming HTTP requests and forwards them to the backend container. MySQL remains accessible only within the Docker network.

7. Deployment Commands

Step 1: Clone the Repository

git clone -b devops/containerization https://github.com/samyogeshtandel7890-dotcom/e-commerce-devops.git

cd e-commerce-devops

Step 2: Configure Environment Variables

Create a ".env" file containing the required application and database configuration.

DB_HOST=mysql
DB_NAME=<database_name>
DB_USER=<database_user>
DB_PASSWORD=<database_password>
SECRET_KEY=<application_secret>

MYSQL_DATABASE=<database_name>
MYSQL_USER=<database_user>
MYSQL_PASSWORD=<database_password>
MYSQL_ROOT_PASSWORD=<root_password>

Important: Never upload ".env" files or actual credentials to GitHub.

Step 3: Create Docker Network and Volume

docker network create ecommerce-network

docker volume create ecommerce-db-data

Step 4: Build and Start Containers

docker compose up -d --build

Step 5: Verify Containers

docker compose ps

Step 6: View Container Logs

docker compose logs

Step 7: Stop Containers

docker compose down

The database volume is external and is preserved when containers are stopped or removed.

8. Deployment Verification

The deployment was verified through the following checks:

- Confirmed all three containers were running.
- Confirmed the MySQL health check reported healthy.
- Verified the application responded through the EC2 public HTTP endpoint.
- Tested product listing and Add to Cart functionality.
- Tested the cart and checkout workflow.
- Tested the admin page and product creation.
- Verified container restart policies.
- Confirmed Nginx successfully forwarded requests to Flask.

9. Learning Outcomes

Through this project, I gained practical experience in:

- Containerizing an existing application.
- Creating and configuring Dockerfiles.
- Managing multi-container applications using Docker Compose.
- Configuring container networking.
- Managing persistent database storage.
- Implementing health checks and restart policies.
- Deploying containerized applications on AWS EC2.
- Configuring AWS security groups and application access.
- Troubleshooting container and application deployment issues.

10. Application Screenshots

Screenshot 1

<img width="100%" alt="Project screenshot 1" src="https://github.com/user-attachments/assets/2cc6d160-9838-4498-a5e8-3eac2a85e9e9" />Screenshot 2

<img width="100%" alt="Project screenshot 2" src="https://github.com/user-attachments/assets/46245e60-bc22-4b43-9199-0ba52a634d4b" />Screenshot 3

<img width="100%" alt="Project screenshot 3" src="https://github.com/user-attachments/assets/19c2b243-c49e-4021-a1b5-02f05851dccf" />Screenshot 4

<img width="100%" alt="Project screenshot 4" src="https://github.com/user-attachments/assets/c97277a2-c7ec-47e2-b378-8ce823536c29" />Screenshot 5

<img width="100%" alt="Project screenshot 5" src="https://github.com/user-attachments/assets/6640b1f8-3be3-45ff-8d79-db0c86ab68f2" />Screenshot 6

<img width="100%" alt="Project screenshot 6" src="https://github.com/user-attachments/assets/7f3a9a23-7561-4707-a444-db3f328b93a3" />11. Repository

GitHub Repository:
https://github.com/samyogeshtandel7890-dotcom/e-commerce-devops

Branch: "devops/containerization"

Project: Mini E-commerce — Docker, AWS and Real-World DevOps Deployment
