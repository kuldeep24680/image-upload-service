# image upload service

service for uploading and managing images similar to instagram backend.
built using aws serverless services and python.

## tech stack
- aws api gateway
- aws lambda (python)
- s3 for image storage
- dynamodb for metadata
- localstack for local development

## setup

### prerequisites
- docker
- python 3.7+
- aws cli
- homebrew (mac)

### start localstack
```bash
docker compose up
