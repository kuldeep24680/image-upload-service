from src.handlers.list_images import handler

def test_list_images():
    event = {
        "queryStringParameters": {"user_id": "user123"}
    }

    response = handler(event, None)

    assert response["statusCode"] == 200
