import base64
from src.handlers.upload_image import handler

def test_upload_image():
    event = {
        "body": base64.b64encode(b"fake-image-bytes").decode(),
        "isBase64Encoded": True,
        "headers": {"content-type": "image/jpeg"},
        "queryStringParameters": {"user_id": "user123"}
    }

    response = handler(event, None)

    assert response["statusCode"] == 201
    assert "image_id" in response["body"]
