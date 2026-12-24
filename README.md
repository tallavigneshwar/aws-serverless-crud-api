# Serverless CRUD REST API on AWS

A serverless REST API that creates, reads, updates and deletes user records using **Amazon API Gateway**, **AWS Lambda** (Python) and **Amazon DynamoDB**, built in the AWS Management Console in the Mumbai region (`ap-south-1`).

## Architecture

```mermaid
flowchart LR
    C[Client] -->|HTTPS| G[API Gateway<br/>REST API] -->|proxy event| L[Lambda<br/>Python] -->|read / write| D[(DynamoDB<br/>users table)]
    L -.->|logs| W[CloudWatch]
```

## Features
- Full CRUD on a single `/users` resource
- Input validation, with `400` and `404` responses
- CORS enabled
- IAM policy limited to four actions on one table
- No servers to manage, with on-demand database capacity

## Project structure
```
aws-serverless-crud-api/
├── README.md
├── lambda_function.py   # Lambda handler
├── iam-policy.json      # DynamoDB permissions for the Lambda role
└── screenshots/
```

## API reference
| Method | Request | Success | Errors |
|---|---|---|---|
| `POST` | `/users` with body `{"id","name","info"}` | `User created` | 400 |
| `GET` | `/users?id={id}` | User record | 400, 404 |
| `PUT` | `/users` with body `{"id","info"}` | `User updated` | 400 |
| `DELETE` | `/users?id={id}` | `User deleted` | 400 |

`POST` overwrites an existing user with the same `id`, and `PUT` creates the user if it does not exist.

## Setup
1. **DynamoDB:** create table `users` with partition key `id` (String) and on-demand capacity.
2. **IAM:** create a Lambda role with `AWSLambdaBasicExecutionRole` and the inline policy in `iam-policy.json`.
3. **Lambda:** create a Python Event Function, attach the role, add `lambda_function.py` and deploy.
4. **API Gateway:** create a REST API with resource `/users`; add `GET`, `POST`, `PUT` and `DELETE` with Lambda proxy integration.
5. Enable CORS, then deploy to stage `dev`.

## Testing (PowerShell)
```powershell
$URL = "https://<api-id>.execute-api.ap-south-1.amazonaws.com/dev/users"

Invoke-RestMethod -Method Post -Uri $URL -ContentType "application/json" -Body '{"id":"123","name":"Alice","info":"Tester"}'
Invoke-RestMethod -Uri "${URL}?id=123"
Invoke-RestMethod -Method Put -Uri $URL -ContentType "application/json" -Body '{"id":"123","info":"Updated info"}'
Invoke-RestMethod -Uri "${URL}?id=123"
Invoke-RestMethod -Method Delete -Uri "${URL}?id=123"
Invoke-RestMethod -Uri "${URL}?id=123"
```

## Output
| Step | Result |
|---|---|
| Create | `User created` |
| Read | `123`, `Alice`, `Tester` |
| Update | `User updated` |
| Read | `123`, `Alice`, `Updated info` |
| Delete | `User deleted` |
| Read | `User not found` (404, expected) |

![API test results](screenshots/05-testing.png)

## Screenshots
### DynamoDB item
![DynamoDB item](screenshots/01-dynamodb.png)

### Lambda function
![Lambda function](screenshots/02-lambda.png)

### IAM policy
![IAM policy](screenshots/03-iam-policy.png)

### API Gateway methods
![API Gateway methods](screenshots/04-api-gateway.png)

## Security and limitations
The API has no authentication, so it is for learning only and should not hold real data.

## Future improvements
- Add authentication with Amazon Cognito or IAM authorization
- Define the infrastructure with AWS SAM or CloudFormation
- Add automated tests

## Cleanup
Delete the API, Lambda function, DynamoDB table and IAM role when finished.

## Author

**Vigneshwar Talla** – **https://github.com/tallavigneshwar**

## License

This project is open source and available under the [MIT License](LICENSE).
