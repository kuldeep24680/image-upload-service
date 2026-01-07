from src.services.dynamodb_service import query_by_user
from src.utils.response import response

def handler(event, context):
    try:
        params = event.get("queryStringParameters") or {}
        user_id = params.get("user_id")

        # if not user_id:
        #     return response(400, {"error": "user_id is required"})

        limit = int(params.get("limit", 10))
        last_key = params.get("last_key")

        result = query_by_user(
            user_id=user_id,
            limit=limit,
            last_key={"image_id": last_key} if last_key else None
        )

        items = [
            item for item in result.get("Items", [])
            if not item.get("is_deleted", False)
        ]

        return response(200, {
            "items": items,
            "last_key": result.get("LastEvaluatedKey")
        })

    except Exception as e:
        return response(500, {"error": str(e)})
