import os

AWS_ENDPOINT = os.getenv("AWS_ENDPOINT", None)
REGION = "ap-south-1"

S3_BUCKET = "image-bucket2408"
DYNAMO_TABLE = "images_metadata"
