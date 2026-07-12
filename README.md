# AWS Serverless Employee Data Validation Pipeline

## Project Overview

This project demonstrates a complete AWS serverless data processing pipeline built using AWS Lambda, Amazon S3, Amazon DynamoDB, Amazon SNS, and Amazon CloudWatch.

Whenever a JSON employee file is uploaded to an Amazon S3 bucket, an AWS Lambda function is automatically triggered. The function validates the uploaded JSON file, stores valid employee records in DynamoDB, sends an email notification using Amazon SNS, and writes execution logs to CloudWatch.

This project demonstrates event-driven architecture using AWS services without managing any servers.

---

## Architecture

```
                 Upload Employee JSON
                         │
                         ▼
                  Amazon S3 Bucket
                         │
          (Object Created Event Trigger)
                         │
                         ▼
                  AWS Lambda Function
                         │
         ┌───────────────┼─────────────────┐
         │               │                 │
         ▼               ▼                 ▼
 Validate JSON     Store Record      Send Email
                   DynamoDB             SNS
                         │
                         ▼
                 CloudWatch Logs
```

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- Amazon CloudWatch
- IAM Roles and Policies

---

## Features

- Event-driven architecture
- Automatic Lambda trigger on S3 upload
- Reads JSON files from S3
- Validates employee data
- Detects missing fields
- Stores valid records in DynamoDB
- Sends email notification using SNS
- Logs every execution in CloudWatch
- Error handling for invalid JSON files

---

## Employee JSON Format

```json
{
    "employee_id": 101,
    "name": "Varshini",
    "department": "Quality Assurance",
    "designation": "QA Engineer",
    "salary": 45000,
    "email": "varshini@example.com"
}
```

---

## Validation Rules

The Lambda function checks whether the uploaded JSON contains the following mandatory fields:

- employee_id
- name
- department
- designation
- salary
- email

If any field is missing:

- Employee data is rejected.
- Record is not stored in DynamoDB.
- Missing fields are logged in CloudWatch.

---

## Project Workflow

### Step 1

Upload an employee JSON file into the S3 bucket.

↓

### Step 2

S3 ObjectCreated event triggers AWS Lambda.

↓

### Step 3

Lambda downloads the uploaded JSON file.

↓

### Step 4

Lambda validates all required fields.

↓

### Step 5

If JSON is valid:

- Store employee record in DynamoDB
- Send email notification using SNS
- Log success in CloudWatch

↓

### Step 6

If JSON is invalid:

- Display missing fields
- Return validation error
- Log failure in CloudWatch

---

## Example CloudWatch Output

### Valid Employee

```
Bucket : wordcounterlambda
File : employee.json

========== EMPLOYEE DETAILS ==========
Employee ID : 101
Name : Varshini
Department : Quality Assurance
Designation : QA Engineer
Salary : 45000
Email : varshini@example.com
======================================

Employee stored successfully in DynamoDB

SNS Email Notification Sent
```

---

### Invalid Employee

```
Bucket : wordcounterlambda
File : missing.json

Invalid Employee File

Missing Fields:

department
designation
salary
email
```

---

## Project Structure

```
AWS-Employee-Validation/

│
├── lambda_function.py
├── sample-files/
│   ├── employee.json
│   ├── missing.json
│   └── invalid.json
│
├── screenshots/
│   ├── s3-trigger.png
│   ├── lambda-console.png
│   ├── dynamodb-table.png
│   ├── sns-email.png
│   ├── cloudwatch-logs.png
│
└── README.md
```

---

## Skills Demonstrated

- AWS Lambda
- Amazon S3
- DynamoDB
- SNS
- CloudWatch
- Event-driven architecture
- Serverless Computing
- Python (boto3)
- JSON Processing
- Error Handling
- IAM Permissions
- Cloud Monitoring

---

## Learning Outcomes

Through this project I learned:

- Creating event-driven serverless applications
- Working with S3 Event Notifications
- Reading objects from Amazon S3 using boto3
- Parsing and validating JSON in Python
- Writing items into DynamoDB
- Sending notifications with Amazon SNS
- Monitoring Lambda execution using CloudWatch Logs
- Debugging Lambda functions and handling exceptions
- Configuring IAM roles and permissions

---

## Future Improvements

- Validate email format using regular expressions
- Validate salary data type
- Store rejected records in a separate S3 bucket
- Add Dead Letter Queue (DLQ)
- Add CloudWatch alarms for Lambda failures
- Deploy infrastructure using AWS CloudFormation or Terraform
- Integrate API Gateway for REST API access

---

## Author

**Varshini Nidagundi**

Aspiring Cloud / DevOps Engineer

Skills:
- AWS
- Python
- Linux
- Git
- Networking
- SQL
