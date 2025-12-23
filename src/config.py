import os

AWS_ENDPOINT = os.getenv("AWS_ENDPOINT", "http://localhost:4566")
REGION = "ap-south-1"

S3_BUCKET = "image-bucket"
DYNAMO_TABLE = "images"
