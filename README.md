[![Build Status](https://dev.azure.com/odluser291717/Ensuring%20Quality%20Releases%20Project/_apis/build/status%2Fajaytalloju.Exploration?branchName=main)](https://dev.azure.com/odluser291717/Ensuring%20Quality%20Releases%20Project/_build/latest?definitionId=1&branchName=main)

Azure DevOps CI/CD Udacity Project 3 – Ensuring Quality Releases

# OVERVIEW

![Pipeline](images/pipeline-overview.png)

In this project, you will build an automated CI/CD pipeline that provisions cloud infrastructure, deploys a sample web application, and runs multiple levels of automated testing to ensure high-quality releases. The workflow integrates modern DevOps practices—Infrastructure as Code, continuous testing, and automated deployments.

- Build an automated CI/CD pipeline for deploying a sample web application to Azure.
- Use **Terraform** to provision Azure infrastructure (App Service, Resource Group, supporting resources, Virtual Machine).
- Implement **Continuous Integration (CI)** to build the application, install dependencies, and validate code quality.
- Automate **Continuous Delivery (CD)** to deploy build artifacts to Azure App Service.
- Run **Selenium UI Tests** to verify user-facing functionality of the deployed application.
- Execute **Postman Integration Tests** to validate API endpoints and backend workflows.
- Perform **JMeter Load Tests** to measure performance, response time, and error rates.

## Setup Notes

- Run the script **`configure-tfstate-storage-account.sh`** to automatically create the backend storage account, container, and keys required for Terraform remote state.
- After running the script, use the output values to update the Terraform backend configuration.
- Modify and update the files **`terraform.tfvars`**, **`main.tf`**, and **`azure-pipelines.yml`** with your own Azure credentials, resource names, and environment-specific settings.

## Project Explanation

- Create a Linux VM in Azure and configure it with all required dependencies.
- Capture the VM as a reusable **custom image** for consistent environment creation.
- Use the captured image in **Terraform** to provision the infrastructure.
- Store the **SSH key pair** securely in Azure DevOps Project Library (Secure Files).
- Set up an **Agent Pool** and create **Environment** in Azure DevOps for managing deployments and approvals.
- Configure CI/CD pipelines to automatically build, deploy, and test the application.
- Run Selenium UI Tests, Postman Integration Tests, and JMeter Load Tests after each deployment.
- Publish test artifacts and logs for quality verification.


# Environment Creation & Deployment

![Azure Pipeline](images/azure-pipeline-success.png)

### Provision stage
![Terraform apply](images/terraform-pipeline.png)

### Build Stage
![Build](images/build-pipeline.png)

### Deploy Stage
![Webapp Running](images/webapp-running.png)

# Automated Testing

### Functional UI Test
![Selenium Test](images/seleniumtest-pipeline.png)

### Integration Tests
- Regression Test
![Regression Test](images/postman-regressiontest-pipeline.png)
- Data Validation Test
![Data Validation Test](images/postman-datavalidationtest-pipeline.png)

### Load Tests
- Endurance Test
![Endurance Test](images/jmeter-endurancetest-pipeline.png)
- Stress Test
![Stress Test](images/jmeter-stresstest-pipeline.png)

# Monitoring & Observability

![Email Alert](images/azure-email-alert.png)

![Alert Metrics](images/azure-rule-metric-graph.png)

![Alert Rule](images/azure-alert-rule.png)

![Selenium Log Analytics](images/azure-log-analytics-custom-log.png)

![Jmeter Endurance Test Report](images/jmter-endurancetest-report.png)

![Jmeter Stress Test Report](images/jmeter-stresstest-report.png)
