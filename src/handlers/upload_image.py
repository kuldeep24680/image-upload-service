import base64
import uuid
from datetime import datetime

from src.services.s3_service import upload_file
from src.services.dynamodb_service import save_metadata
from src.utils.response import response

def handler(event, context):
    try:
        body = event["body"]
        if event.get("isBase64Encoded"):
            body = base64.b64decode(body)

        file_bytes = body  # simplified for assignment
        content_type = event["headers"].get("content-type", "image/jpeg")
        user_id = body["user_id"]
        # user_id = event["queryStringParameters"]["user_id"]

        image_id = str(uuid.uuid4())
        s3_key = f"images/{image_id}"

        upload_file(file_bytes, s3_key, content_type)

        metadata = {
            "image_id": image_id,
            "user_id": user_id,
            "s3_key": s3_key,
            "created_at": datetime.utcnow().isoformat(),
            "is_deleted": False
        }

        save_metadata(metadata)

        return response(201, {"image_id": image_id})

    except Exception as e:
        return response(500, {"error": str(e)})
