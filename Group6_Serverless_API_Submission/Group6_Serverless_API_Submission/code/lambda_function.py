import json
import boto3
import uuid
from decimal import Decimal

# Connect to DynamoDB table. The table name and partition key must match AWS exactly.
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("STUDENT")


class DecimalEncoder(json.JSONEncoder):
    """Convert DynamoDB Decimal values into JSON-compatible numbers."""
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)


def response(status_code, body):
    """Return a standard API Gateway HTTP response."""
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body, cls=DecimalEncoder)
    }


def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")

    try:
        if method == "GET":
            result = table.scan()
            return response(200, {
                "message": "Students retrieved successfully",
                "students": result.get("Items", [])
            })

        elif method == "POST":
            body = json.loads(event.get("body", "{}"))
            student = {
                "ID": str(uuid.uuid4()),
                "name": body.get("name"),
                "programme": body.get("programme"),
                "level": body.get("level"),
                "course": body.get("course")
            }
            table.put_item(Item=student)
            return response(201, {
                "message": "Student added successfully",
                "student": student
            })

        elif method == "PUT":
            body = json.loads(event.get("body", "{}"))
            student_id = body.get("ID")
            if not student_id:
                return response(400, {"message": "Student ID is required"})

            table.update_item(
                Key={"ID": student_id},
                UpdateExpression="SET #n = :name, programme = :programme, #l = :level, course = :course",
                ExpressionAttributeNames={"#n": "name", "#l": "level"},
                ExpressionAttributeValues={
                    ":name": body.get("name"),
                    ":programme": body.get("programme"),
                    ":level": body.get("level"),
                    ":course": body.get("course")
                }
            )
            return response(200, {
                "message": "Student updated successfully",
                "updated_ID": student_id
            })

        elif method == "DELETE":
            body = json.loads(event.get("body", "{}"))
            student_id = body.get("ID")
            if not student_id:
                return response(400, {"message": "Student ID is required"})

            table.delete_item(Key={"ID": student_id})
            return response(200, {
                "message": "Student deleted successfully",
                "deleted_ID": student_id
            })

        return response(405, {"message": "Method not allowed"})

    except Exception as e:
        return response(500, {
            "message": "Internal server error",
            "error": str(e)
        })
