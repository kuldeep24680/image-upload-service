import boto3
from src.config import AWS_ENDPOINT, REGION, S3_BUCKET

s3 = boto3.client(
    "s3",
    endpoint_url=AWS_ENDPOINT,
    region_name=REGION,
)

def upload_file(file_bytes: bytes, key: str, content_type: str):
    s3.put_object(
        Bucket=S3_BUCKET,
        Key=key,
        Body=file_bytes,
        ContentType=content_type
    )


def generate_presigned_url(key: str, expires_in=3600):
    return s3.generate_presigned_url(
        ClientMethod="get_object",
        Params={
            "Bucket": S3_BUCKET,
            "Key": key
        },
        ExpiresIn=expires_in
    )


def delete_file(key: str):
    s3.delete_object(
        Bucket=S3_BUCKET,
        Key=key
    )