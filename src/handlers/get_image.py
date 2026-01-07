from src.services.dynamodb_service import get_image
from src.services.s3_service import generate_presigned_url
from src.utils.response import response

def handler(event, context):
    try:
        path_params = event.get("pathParameters") or {}
        image_id = path_params.get("id")

        item = get_image(image_id)

        if not item or item.get("is_deleted"):
            return response(404, {"error": "image not found"})

        url = generate_presigned_url(item["s3_key"])

        return response(200, {
            "image_id": image_id,
            "download_url": url
        })

    except Exception as e:
        return response(500, {"error": str(e)})
