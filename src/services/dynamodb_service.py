import boto3
from src.config import AWS_ENDPOINT, REGION, DYNAMO_TABLE
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource(
    "dynamodb",
    region_name=REGION,
)

table = dynamodb.Table(DYNAMO_TABLE)

def save_metadata(item: dict):
    table.put_item(Item=item)




def query_by_user(user_id: str, limit=10, last_key=None):
    kwargs = {
        "IndexName": "user_id-index",
        "KeyConditionExpression": Key("user_id").eq(user_id),
        "Limit": limit
    }

    if last_key:
        kwargs["ExclusiveStartKey"] = last_key

    response = table.query(**kwargs)
    return response


# def get_image(image_id: str):
#     response = table.get_item(Key={"image_id": image_id})
#     return response.get("Item")

def get_image(image_id):
    response = table.get_item(
        Key={"image_id": str(image_id)}  # ensure STRING
    )
    return response.get("Item")


def soft_delete_image(image_id: str):
    table.update_item(
        Key={"image_id": image_id},
        UpdateExpression="SET is_deleted = :d",
        ExpressionAttributeValues={":d": True}
    )
