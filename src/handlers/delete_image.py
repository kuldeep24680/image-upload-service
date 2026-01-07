from src.services.dynamodb_service import get_image, soft_delete_image
from src.services.s3_service import delete_file
from src.utils.response import response

def handler(event, context):
    try:
        path_params = event.get("pathParameters") or {}
        image_id = path_params.get("id")

        if not image_id:
            return response(400, {"error": "image_id path parameter missing"})

        item = get_image(image_id)
        if not item or item.get("is_deleted"):
            return response(404, {"error": "image not found"})

        delete_file(item["s3_key"])
        soft_delete_image(image_id)

        return response(200, {"message": "image deleted"})

    except Exception as e:
        return response(500, {"error": str(e)})
