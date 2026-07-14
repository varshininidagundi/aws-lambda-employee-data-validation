import json
import boto3

# AWS Clients
s3 = boto3.client("s3")
sns = boto3.client("sns")
dynamodb = boto3.resource("dynamodb")

# DynamoDB Table
table = dynamodb.Table("Employees")

# SNS Topic ARN
SNS_TOPIC_ARN = "arn:aws:sns:eu-north-1:<ACCOUNT_ID>:myLambdaNotification"


def validate_employee(employee):
    """
    Validates whether all required employee fields are present.
    Returns a list of missing fields.
    """
    required_fields = [
        "employee_id",
        "name",
        "department",
        "designation",
        "salary",
        "email"
    ]

    missing_fields = []

    for field in required_fields:
        if field not in employee:
            missing_fields.append(field)

    return missing_fields


def lambda_handler(event, context):

    print("========== NEW LAMBDA INVOCATION ==========")

    try:
        # Get bucket and file details from S3 Event
        bucket_name = event["Records"][0]["s3"]["bucket"]["name"]
        file_name = event["Records"][0]["s3"]["object"]["key"]

        print(f"Bucket : {bucket_name}")
        print(f"File   : {file_name}")

        # Read file from S3
        response = s3.get_object(
            Bucket=bucket_name,
            Key=file_name
        )

        file_content = response["Body"].read().decode("utf-8")

        print("File downloaded successfully.")
        print(f"Content Type : {type(file_content)}")

        # Convert JSON string into Python Dictionary
        try:
            employee = json.loads(file_content)

        except json.JSONDecodeError as e:
            print("Invalid JSON format")
            print(e)

            return {
                "statusCode": 400,
                "body": "Invalid JSON format."
            }

        # Validate employee fields
        missing_fields = validate_employee(employee)

        if missing_fields:
            print("Invalid Employee File")
            print("Missing Fields :", missing_fields)

            return {
                "statusCode": 400,
                "body": json.dumps({
                    "message": "Invalid Employee File",
                    "missing_fields": missing_fields
                })
            }

        # Display employee details
        print("\n========== EMPLOYEE DETAILS ==========")
        print(f"Employee ID : {employee['employee_id']}")
        print(f"Name        : {employee['name']}")
        print(f"Department  : {employee['department']}")
        print(f"Designation : {employee['designation']}")
        print(f"Salary      : {employee['salary']}")
        print(f"Email       : {employee['email']}")
        print("======================================")

        # Store employee in DynamoDB
        table.put_item(
            Item={
                "employee_id": employee["employee_id"],
                "name": employee["name"],
                "department": employee["department"],
                "designation": employee["designation"],
                "salary": employee["salary"],
                "email": employee["email"]
            }
        )

        print("Employee stored successfully in DynamoDB.")

        # Send SNS Email Notification
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="New Employee Added",
            Message=f"""
A new employee has been added successfully.

Employee ID : {employee['employee_id']}
Name        : {employee['name']}
Department  : {employee['department']}
Designation : {employee['designation']}
Salary      : {employee['salary']}
Email       : {employee['email']}
"""
        )

        print("SNS Email Notification Sent.")

        return {
            "statusCode": 200,
            "body": json.dumps("Employee processed successfully.")
        }

    except Exception as e:
        print("Unexpected Error:")
        print(str(e))

        return {
            "statusCode": 500,
            "body": json.dumps("Internal Server Error")
        }