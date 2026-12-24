<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/977eabba-cc98-4a04-abb3-43decb180733" /><img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/332343fd-5938-4515-b2d5-6e8b9391bcbd" /># Mini E-commerce Application — Docker & AWS Deployment

## Project Overview

This project demonstrates the containerization and deployment of a Flask-based Mini E-commerce application using Docker, Docker Compose, and AWS EC2.

The application uses a MySQL database for persistent storage, Flask for backend application logic, and Nginx as a reverse proxy.

## Architecture

```text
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
```

### Services

| Service | Technology | Purpose |
|---|---|---|
| Frontend | Nginx | Reverse proxy and HTTP entry point |
| Backend | Python / Flask | Application logic |
| Database | MySQL 8.0 | Persistent application data |

All containers communicate through a dedicated Docker network.

## Application Features

- Product listing
- Add products to cart
- Shopping cart
- Checkout
- Admin page
- Product management

## Technologies Used

- Linux / Ubuntu
- Docker
- Docker Compose
- Python
- Flask
- MySQL 8.0
- Nginx
- AWS EC2
- Git and GitHub

## Docker Implementation

### Backend

- Created a Dockerfile for the Flask application.
- Installed Python dependencies inside the image.
- Configured Flask to listen on `0.0.0.0:5000`.

### Frontend

- Configured Nginx as a reverse proxy.
- Forwarded application requests to the Flask backend.

### Database

- Used the official MySQL 8.0 image.
- Configured environment variables.
- Created a persistent Docker volume for database storage.
- Configured a MySQL health check.

### Docker Compose

Docker Compose manages all three services.

Implemented:
- Custom Docker network.
- Persistent database volume.
- Service dependencies.
- MySQL health check.
- Container restart policies (`unless-stopped`).

## AWS EC2 Deployment

The application was deployed on an AWS EC2 instance.

**Deployment configuration:**
- Region: `ap-south-1`
- Instance type: `t3.small`
- Operating system: Amazon Linux
- Public HTTP access: Port `80`

### Security Group

| Port | Purpose | Access |
|---|---|---|
| 22 | SSH | Restricted to administrator IP |
| 80 | HTTP | Public |
| 3306 | MySQL | Not publicly exposed |
| 5000 | Flask | Not publicly exposed |

## Deployment Commands

### 1. Clone the repository

```bash
git clone -b devops/containerization https://github.com/samyogeshtandel7890-dotcom/e-commerce-devops.git
cd e-commerce-devops
```

### 2. Configure environment variables

Create a `.env` file using the required database and application variables:

```env
DB_HOST=mysql
DB_NAME=<database_name>
DB_USER=<database_user>
DB_PASSWORD=<database_password>
SECRET_KEY=<application_secret>

MYSQL_DATABASE=<database_name>
MYSQL_USER=<database_user>
MYSQL_PASSWORD=<database_password>
MYSQL_ROOT_PASSWORD=<root_password>
```

Do not commit `.env` to GitHub.

### 3. Create Docker resources

```bash
docker network create ecommerce-network
docker volume create ecommerce-db-data
```

### 4. Build and start services

```bash
docker compose up -d --build
```

### 5. Verify containers

```bash
docker compose ps
```

### 6. View logs

```bash
docker compose logs
```

### 7. Stop services

```bash
docker compose down
```

The database volume is external and is preserved when the containers are stopped or removed.

## Verification

The deployment was verified by:

- Confirming all three containers were running.
- Confirming the MySQL health check passed.
- Testing the application through the EC2 public HTTP endpoint.
- Testing product listing, cart, checkout, and admin functionality.
- Verifying container restart policies.

## Learning Outcomes

Through this project, I gained practical experience in:

- Containerizing an existing application.
- Writing and configuring Dockerfiles.
- Managing multi-container applications using Docker Compose.
- Configuring container networking.
- Managing persistent database storage.
- Implementing health checks and restart policies.
- Deploying containerized applications on AWS EC2.
- Configuring AWS security groups and application access.
- Troubleshooting deployment and application issues.

## Repository

GitHub: https://github.com/samyogeshtandel7890-dotcom/e-commerce-devops

Branch: `devops/containerization`

---

**Project:** Mini E-commerce — Docker, AWS and Real-World DevOps Deployment
# Mini E-commerce Website

A simple Mini E-commerce Website built using Python Flask and MySQL with HTML, CSS, and JavaScript frontend.

## Features
- Product listing with details
- Add to cart functionality
- Cart view and checkout process
- Admin panel to add, edit, delete products
- Simple order history tracking

## Tech Stack
- Backend: Flask (Python)
- Database: MySQL
- Frontend: HTML, CSS, JavaScript

## Setup Instructions

1. Install Python packages:

2. Setup MySQL database:
- Run the `schema.sql` script to create `ecommerce` database and tables.

3. Run the Flask app:
python app.py

4. Visit [http://localhost:5000](http://localhost:5000) in your browser.

## Usage

- Visit `/` to see products
- Add products to cart and checkout
- Admin page at `/admin` to manage products

## Deployment Notes
- Set environment variables for security:
  - `SECRET_KEY` (Flask secret key)
  - `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` (MySQL config)
- Never use debug mode in production.
- Use a production server (e.g., Gunicorn/Waitress + Nginx/Apache).
- Install dependencies from `requirements.txt` (see below).

## Creating requirements.txt
Run this command to generate requirements:
```
pip freeze > requirements.txt
```
## Application Screenshots
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/2cc6d160-9838-4498-a5e8-3eac2a85e9e9" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/46245e60-bc22-4b43-9199-0ba52a634d4b" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/19c2b243-c49e-4021-a1b5-02f05851dccf" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/c97277a2-c7ec-47e2-b378-8ce823536c29" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/6640b1f8-3be3-45ff-8d79-db0c86ab68f2" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/7f3a9a23-7561-4707-a444-db3f328b93a3" />

---

Feel free to customize and extend this project!

<!-- Dummy comment for commit target (2/6) -->


