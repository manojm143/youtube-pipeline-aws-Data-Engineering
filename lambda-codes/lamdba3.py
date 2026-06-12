import json
import os
import logging
from datetime import datetime, timezone
from urllib.parse import unquote_plus

import boto3
import awswrangler as wr
import pandas as pd

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment Variables
SILVER_BUCKET = os.environ["S3_BUCKET_SILVER"]
GLUE_DB = os.environ["GLUE_DB_SILVER"]
GLUE_TABLE = os.environ.get(
    "GLUE_TABLE_VIDEO",
    "clean_video_statistics"
)

SILVER_PATH = f"s3://{SILVER_BUCKET}/youtube/video_statistics/"

s3_client = boto3.client("s3")


def read_json_from_s3(bucket, key):
    response = s3_client.get_object(
        Bucket=bucket,
        Key=key
    )

    content = response["Body"].read().decode("utf-8")
    return json.loads(content)


def transform_video_data(raw_data, key):

    records = []

    items = raw_data.get("items", [])

    for item in items:

        snippet = item.get("snippet", {})
        statistics = item.get("statistics", {})
        content = item.get("contentDetails", {})

        records.append({
            "video_id": item.get("id"),

            "published_at":
                snippet.get("publishedAt"),

            "channel_id":
                snippet.get("channelId"),

            "channel_title":
                snippet.get("channelTitle"),

            "title":
                snippet.get("title"),

            "category_id":
                snippet.get("categoryId"),

            "view_count":
                statistics.get("viewCount"),

            "like_count":
                statistics.get("likeCount"),

            "comment_count":
                statistics.get("commentCount"),

            "duration":
                content.get("duration"),

            "definition":
                content.get("definition"),

            "_source_file":
                key,

            "_ingestion_timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()
        })

    return pd.DataFrame(records)


def lambda_handler(event, context):

    processed = []
    errors = []

    records = event.get("Records", [])

    for record in records:

        try:

            bucket = record["s3"]["bucket"]["name"]

            key = unquote_plus(
                record["s3"]["object"]["key"]
            )

            logger.info(
                f"Processing s3://{bucket}/{key}"
            )

            raw_data = read_json_from_s3(
                bucket,
                key
            )

            df = transform_video_data(
                raw_data,
                key
            )

            if df.empty:
                raise ValueError(
                    "No video records found"
                )

            region = "unknown"
            date = "unknown"

            for part in key.split("/"):

                if part.startswith("region="):
                    region = part.split("=")[1]

                if part.startswith("date="):
                    date = part.split("=")[1]

            df["region"] = region
            df["date"] = date

            logger.info(
                f"Rows: {len(df)}"
            )

            wr.s3.to_parquet(
                df=df,
                path=SILVER_PATH,
                dataset=True,
                database=GLUE_DB,
                table=GLUE_TABLE,
                partition_cols=[
                    "region",
                    "date"
                ],
                mode="append",
                schema_evolution=True
            )

            processed.append({
                "file": key,
                "rows": len(df)
            })

            logger.info(
                f"Successfully processed {key}"
            )

        except Exception as e:

            logger.error(
                str(e),
                exc_info=True
            )

            errors.append({
                "file": key,
                "error": str(e)
            })

    return {
        "statusCode": 200,
        "processed": processed,
        "errors": errors
    }