import json
from src.handlers.delete_image import handler

def test_delete_image_not_found():
    event = {
        "pathParameters": {"image_id": "non-existing"}
    }

    response = handler(event, None)
    body = json.loads(response["body"])

    assert response["statusCode"] == 404
    assert "error" in body
