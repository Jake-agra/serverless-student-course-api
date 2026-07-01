# Viva Questions and Answers

1. What is serverless computing?
Serverless computing is a cloud model where the provider manages the servers while developers deploy only the application logic.

2. Why did your group use AWS Lambda?
AWS Lambda allowed us to run the backend function without creating or managing a server.

3. What is the role of API Gateway?
API Gateway exposes the Lambda function as a public HTTP endpoint and routes client requests to Lambda.

4. What is DynamoDB used for?
DynamoDB stores the student records permanently using a NoSQL table.

5. What is CloudWatch used for?
CloudWatch records Lambda invocations, request IDs, duration, memory usage and errors.

6. What data format does the API return?
The API returns JSON responses.

7. What HTTP methods were implemented?
GET, POST, PUT and DELETE.

8. Which deployment was faster: serverless or VM-based?
Serverless was faster because no operating system or web server had to be configured.

9. Which is easier to scale?
Serverless is easier to scale because AWS Lambda automatically scales with incoming requests.

10. What challenge did your group face?
The Lambda function initially referenced the wrong DynamoDB table name. The issue was fixed by changing it to STUDENT.

11. What is the DynamoDB partition key?
The partition key is ID, and its type is String.

12. What was the measured response time?
CloudWatch showed a response duration of about 33 ms during testing.

13. Why is the API endpoint public?
It was made public for demonstration and testing during the cloud computing assignment.

14. What is one limitation of the system?
The project does not include authentication, so future improvements should add API security.

15. What did the group learn?
The group learned how to build, deploy, test and monitor a serverless backend API using AWS services.
