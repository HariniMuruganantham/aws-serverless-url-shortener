# 🚀 AWS Serverless URL Shortener

![AWS](https://img.shields.io/badge/AWS-Serverless-orange?logo=amazon-aws)
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![API Gateway](https://img.shields.io/badge/API-Gateway-ff4f8b?logo=amazon-aws)
![Lambda](https://img.shields.io/badge/AWS-Lambda-ff9900?logo=amazon-aws)
![DynamoDB](https://img.shields.io/badge/AWS-DynamoDB-4053d6?logo=amazon-aws)
![S3](https://img.shields.io/badge/AWS-S3-569a31?logo=amazon-aws)
![License](https://img.shields.io/badge/License-MIT-green)


Scalable, serverless URL shortening service built using AWS native services

---

## 🌟 Project Overview

This project demonstrates a **production-ready serverless URL shortener** built entirely using managed AWS services.

The architecture enables:

* Zero server management
* Automatic scaling
* High availability
* Cost-efficient on-demand infrastructure
* Secure public API exposure

The system uses two Lambda functions behind API Gateway and stores URL mappings in DynamoDB.

---

## 🎯 Why Serverless Architecture?

Traditional server-based applications often lead to:

❌ Infrastructure management overhead
❌ Scaling complexity
❌ Idle server costs
❌ Maintenance burden

This architecture solves those problems by:

✅ Using fully managed AWS services
✅ Auto-scaling with no manual intervention
✅ Paying only for usage
✅ Removing server maintenance entirely

---

## 🏗️ Architecture Highlights

* REST API powered by API Gateway
* Two independent Lambda functions (Create + Redirect)
* DynamoDB NoSQL key-value data model
* S3 static website hosting for frontend
* CORS-enabled API
* Secure random short-code generation
* Click tracking with atomic updates

---

## 🧠 Architecture Diagram

![Serverless URL Architecture](docs/architecture/serverless-url.png)

### Architecture Flow

1. User accesses frontend hosted on S3
2. Frontend sends POST request to API Gateway `/shorten`
3. Create Lambda generates short code
4. URL stored in DynamoDB
5. User visits `/{code}`
6. Redirect Lambda retrieves long URL
7. API Gateway returns HTTP 302 redirect

---

## 🔧 AWS Services Used

| Service            | Purpose                          |
| ------------------ | -------------------------------- |
| Amazon VPC         | Default networking layer         |
| Amazon API Gateway | REST API endpoint management     |
| AWS Lambda         | Serverless compute execution     |
| Amazon DynamoDB    | NoSQL URL storage                |
| Amazon S3          | Static website hosting           |
| IAM                | Secure role-based access control |
| CloudWatch         | Logging and monitoring           |

---

## 🗄️ Database Design

**Table Name:** `url-shortener`

| Attribute | Type   | Description   |
| --------- | ------ | ------------- |
| shortCode | String | Primary key   |
| longUrl   | String | Original URL  |
| createdAt | String | ISO timestamp |
| clicks    | Number | Click counter |

**Partition Key:** `shortCode`
**Billing Mode:** On-demand

---

## 🔁 Application Flow

### 🔹 Create Short URL

* User submits long URL
* Lambda validates format
* Secure random 6-character code generated
* Stored in DynamoDB
* Returns short URL

### 🔹 Redirect

* User accesses short link
* Lambda fetches mapping
* Click counter incremented
* Returns HTTP 302 redirect

---

## 🩺 Validation & Reliability

* URL validation using `urllib.parse`
* Collision prevention (retry logic)
* Atomic click counter updates
* Structured error responses
* HTTP status codes aligned with REST standards

---

## 🔐 Security Design

* IAM role-based permissions for Lambda
* DynamoDB not publicly accessible
* API Gateway as controlled public entry point
* CORS configured for frontend
* No hardcoded credentials
* HTTPS-enabled API endpoint

---

## 💰 Cost Optimization

* Lambda pay-per-invocation model
* DynamoDB on-demand billing
* No EC2 instances
* No server maintenance cost
* S3 static hosting (minimal cost)

Free-tier eligible when traffic is low.

---


## 🚀 Outcomes & Benefits

✔ Fully serverless architecture
✔ Horizontally scalable
✔ Production-ready REST API
✔ Secure public access
✔ Clean separation of compute and storage
✔ Real-world AWS deployment experience

This mirrors real-world startup and SaaS microservice backend patterns.

---

## 🧪 API Example

### POST `/shorten`

```bash
curl -X POST https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/shorten \
  -H "Content-Type: application/json" \
  -d '{"url":"https://github.com"}'
```

### GET `/{code}`

```
https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/abc123
```

Returns → HTTP 302 Redirect

---

## 👩‍💻 Author

Harini Muruganantham
Cloud Engineer | DevOps Engineer | AWS

---

## ⭐ If you found this project useful, consider giving the repository a star! ⭐


