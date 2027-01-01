# Automated Docker Image Build and Push to AWS ECR Using Jenkins CI/CD

## 1. Project Overview

This project automates Docker image building and pushing to Amazon ECR using Jenkins CI/CD.

Amazon EventBridge detects successful ECR image pushes and triggers AWS Lambda. Lambda processes the event and stores execution details in Amazon CloudWatch Logs.

## 2. Architecture

![Project Archhitecture](/images/Architecture.png)

**Workflow:**

GitHub → Jenkins (EC2) → Docker Build → Amazon ECR → EventBridge → Lambda → CloudWatch

## 3. Technologies Used

- AWS EC2
- AWS IAM
- Amazon ECR
- Amazon EventBridge
- AWS Lambda
- Amazon CloudWatch
- Jenkins
- Docker
- Python Flask
- Git and GitHub
- Ubuntu Linux

## 4. Project Implementation (Step by Step)

### Step 1: Create Flask Application

- Develop a Flask web application.
- Create application endpoints:
  - `/` – Home page
  - `/health` – Health check
  - `/version` – Application version

### Step 2: Dockerize the Application

- Create a Dockerfile.
- Build the Docker image.
- Run the container locally.
- Verify application functionality.

![Dockerized the Application](images/Dockerized%20Application.png)

### Step 3: Create Amazon ECR Repository

- Create an ECR repository named `flask-app`.
- Authenticate Docker with Amazon ECR.
- Push the Docker image to ECR.

![Create Amazon ECR](images/Create%20AWS%20ECR.png)

### Step 4: Configure Jenkins CI/CD

- Install Jenkins on an AWS EC2 instance.
- Connect Jenkins with the GitHub repository.
- Configure the Jenkins pipeline using `Jenkinsfile`.
- Automate Docker image building and tagging.
- Push the generated image to Amazon ECR.

![Jenkins Configuration](images/Pipeline-Success.png)

### Step 5: Configure Amazon EventBridge

- Create an EventBridge rule.
- Configure the rule to detect ECR image push events.
- Filter successful push events for the `flask-app` repository.
- Configure AWS Lambda as the target.
![Amazon Eventbridge](images/Eventbrigde%20function.png)

### Step 6: Create AWS Lambda Function

- Create a Lambda function using Python.
- Configure the required IAM permissions.
- Process incoming ECR image push events.
- Extract repository name, image tag, image digest and push status.

### Step 7: Configure CloudWatch

- Monitor Lambda execution.
- View event details in CloudWatch Logs.
- Verify successful processing of ECR push events.

## 5. Project Configuration

| Component | Value |
|---|---|
| AWS Region | ap-south-1 |
| ECR Repository | flask-app |
| Jenkins Job | ECR-CICD |
| EventBridge Rule | Project4-ECR-Push-Rule |
| Lambda Function | ECR-PUSH |
| Git Branch | master |

## 6. Verification

The following workflow was successfully tested:

- Jenkins successfully built the Docker image.

- Docker image was pushed to Amazon ECR.

- EventBridge detected the successful image push.

- Lambda processed the event.

- CloudWatch recorded the execution details.



**Verified image tag:** `6-574efdd`

**Push result:** `SUCCESS`

## 7. Screenshots


1. Jenkins successful pipeline.

![Jenkins pipeline Succesful](images/Pipeline-Success.png)

2. Amazon ECR repository and image.

![Image push to ECR](images/ECR-tags.png)

3. EventBridge rule configuration.

![EventBridge Detected](images/Eventbrigde%20function.png)

4. Lambda function overview.

![Lambda event](images/Lambda%20integration.png)

5. CloudWatch execution logs.

![Cloudwatch Detection](images/Cloudwatch.png)

## 8. Key Learnings

- Docker containerization.
- Jenkins CI/CD automation.
- AWS IAM roles and permissions.
- Amazon ECR integration.
- Event-driven architecture using EventBridge.
- Serverless event processing using Lambda.
- Monitoring using CloudWatch.

