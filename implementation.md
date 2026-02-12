Serverless URL Shortener – Implementation Steps (AWS Console)

This document describes the step-by-step implementation of a Serverless URL Shortener architecture using the AWS Management Console.

Region used: us-east-1

Step 1: Create DynamoDB Table

Service: Amazon DynamoDB
Table name: url-shortener
Partition key: shortCode (String)
Billing mode: On-demand

Purpose:

Stores short URL mappings

Provides low-latency key-value access

Automatically scales with traffic

Step 2: Create Lambda Function – Create Short URL

Service: AWS Lambda
Function name: url-shortener-create
Runtime: Python 3.11
Architecture: x86_64
Memory: 256 MB
Timeout: 10 seconds

Permissions:

Create new execution role

Attach policy: AmazonDynamoDBFullAccess

Purpose:

Validates incoming URL

Generates secure random short code

Stores mapping in DynamoDB

Returns JSON response

Step 3: Create Lambda Function – Redirect

Service: AWS Lambda
Function name: url-shortener-redirect
Runtime: Python 3.11
Execution role: Reuse role from previous Lambda

Purpose:

Reads short code from path parameter

Retrieves long URL from DynamoDB

Increments click counter

Returns HTTP 302 redirect

Step 4: Create REST API

Service: Amazon API Gateway
API type: REST API
API name: url-shortener-api
Endpoint type: Regional

Step 5: Configure /shorten Endpoint

Resource path: /shorten
Method: POST
Integration type: Lambda Proxy
Target Lambda: url-shortener-create
CORS: Enabled

Purpose:

Accepts long URL and returns generated short code.

Step 6: Configure /{code} Endpoint

Resource path: /{code}
Method: GET
Integration type: Lambda Proxy
Target Lambda: url-shortener-redirect
CORS: Enabled

Purpose:

Handles redirect requests using dynamic path parameter.

Step 7: Deploy API

Deployment stage: prod

After deployment, API Gateway generates an invoke URL:

https://<api-id>.execute-api.us-east-1.amazonaws.com/prod
Step 8: Create S3 Bucket for Frontend

Service: Amazon S3
Bucket name: url-shortener-<yourname>
Region: us-east-1
Block Public Access: Disabled
Static Website Hosting: Enabled
Index document: index.html

Purpose:

Hosts static frontend for user interaction.

Step 9: Upload Frontend

Upload:

index.html

Update inside HTML:

const API_URL = 'https://<api-id>.execute-api.us-east-1.amazonaws.com/prod';
Step 10: Validation

✔ DynamoDB table exists
✔ Both Lambda functions deployed
✔ API Gateway deployed to prod
✔ CORS enabled
✔ S3 static hosting enabled
✔ Short URL creation works
✔ Redirect returns HTTP 302

Traffic Flow

User enters long URL in frontend.

Frontend sends POST request to /shorten.

Lambda generates short code.

Data stored in DynamoDB.

User accesses /{code}.

Redirect Lambda fetches long URL.

API Gateway returns 302 redirect.

Security and Access Design

Lambda execution role with IAM permissions

DynamoDB not publicly accessible

API Gateway as controlled public entry point

CORS properly configured

HTTPS enabled by default via API Gateway

No hardcoded credentials

Scalability Model

Lambda auto-scales per invocation

DynamoDB scales automatically (On-demand)

API Gateway handles concurrent requests

No EC2 or infrastructure maintenance required

