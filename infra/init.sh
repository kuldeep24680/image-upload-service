#!/bin/bash
set -e

echo "creating s3 bucket..."
aws --endpoint-url=http://localhost:4566 s3 mb s3://image-bucket

echo "creating dynamodb table..."
aws --endpoint-url=http://localhost:4566 dynamodb create-table \
  --table-name images \
  --attribute-definitions \
    AttributeName=image_id,AttributeType=S \
    AttributeName=user_id,AttributeType=S \
  --key-schema \
    AttributeName=image_id,KeyType=HASH \
  --global-secondary-indexes \
    '[
      {
        "IndexName": "user_id-index",
        "KeySchema": [
          {"AttributeName": "user_id", "KeyType": "HASH"}
        ],
        "Projection": {"ProjectionType": "ALL"},
        "ProvisionedThroughput": {
          "ReadCapacityUnits": 5,
          "WriteCapacityUnits": 5
        }
      }
    ]' \
  --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5
