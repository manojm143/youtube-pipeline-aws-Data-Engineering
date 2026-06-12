import os
import logging
import boto3
import awswrangler as wr

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment Variables
GLUE_DB_SILVER = os.environ["GLUE_DB_SILVER"]

SILVER_TABLE = os.environ.get(
    "GLUE_TABLE_VIDEO",
    "clean_video_statistics"
)

GLUE_DB_GOLD = os.environ["GLUE_DB_GOLD"]

GLUE_TABLE_GOLD = os.environ.get(
    "GLUE_TABLE_GOLD",
    "region_performance"
)

GOLD_BUCKET = os.environ["S3_BUCKET_GOLD"]

GOLD_PATH = (
    f"s3://{GOLD_BUCKET}/youtube/region_performance/"
)

def lambda_handler(event, context):

    logger.info("Running Gold Layer Aggregation")

    query = f"""
    SELECT
        region,
        SUM(CAST(view_count AS BIGINT)) AS total_views,
        SUM(CAST(like_count AS BIGINT)) AS total_likes,
        SUM(CAST(comment_count AS BIGINT)) AS total_comments,
        COUNT(*) AS total_videos
    FROM {SILVER_TABLE}
    GROUP BY region
    """

    df = wr.athena.read_sql_query(
        sql=query,
        database=GLUE_DB_SILVER
    )

    logger.info(f"Rows returned: {len(df)}")

    wr.s3.to_parquet(
        df=df,
        path=GOLD_PATH,
        dataset=True,
        database=GLUE_DB_GOLD,
        table=GLUE_TABLE_GOLD,
        partition_cols=["region"],
        mode="overwrite",
        schema_evolution=True
    )

    logger.info(
        f"Gold data written to {GOLD_PATH}"
    )

    return {
        "statusCode": 200,
        "rows_processed": len(df),
        "gold_table": GLUE_TABLE_GOLD
    }
#running more aggregations in the Gold layer, e.g. top channels, top videos, region 
import os
import logging
import boto3
import awswrangler as wr

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment Variables
GLUE_DB_SILVER = os.environ["GLUE_DB_SILVER"]

SILVER_TABLE = os.environ.get(
    "GLUE_TABLE_VIDEO",
    "clean_video_statistics"
)

GLUE_DB_GOLD = os.environ["GLUE_DB_GOLD"]

GLUE_TABLE_GOLD = os.environ.get(
    "GLUE_TABLE_GOLD",
    "category_performance"
)

GOLD_BUCKET = os.environ["S3_BUCKET_GOLD"]

GOLD_PATH = (
    f"s3://{GOLD_BUCKET}/youtube/category_performance/"
)

def lambda_handler(event, context):

    logger.info("Running Gold Layer Aggregation")

    query = f"""
    SELECT
    category_id,
    SUM(CAST(view_count AS BIGINT)) AS total_views,
    SUM(CAST(like_count AS BIGINT)) AS total_likes,
    SUM(CAST(comment_count AS BIGINT)) AS total_comments,
    COUNT(*) AS total_videos
    FROM {SILVER_TABLE}
    GROUP BY category_id
    """

    df = wr.athena.read_sql_query(
        sql=query,
        database=GLUE_DB_SILVER
    )

    logger.info(f"Rows returned: {len(df)}")

    wr.s3.to_parquet(
        df=df,
        path=GOLD_PATH,
        dataset=True,
        database=GLUE_DB_GOLD,
        table=GLUE_TABLE_GOLD,
        mode="overwrite",
        schema_evolution=True
    )

    logger.info(
        f"Gold data written to {GOLD_PATH}"
    )

    return {
        "statusCode": 200,
        "rows_processed": len(df),
        "gold_table": GLUE_TABLE_GOLD
    }
import os
import logging
import boto3
import awswrangler as wr

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment Variables
GLUE_DB_SILVER = os.environ["GLUE_DB_SILVER"]

SILVER_TABLE = os.environ.get(
    "GLUE_TABLE_VIDEO",
    "clean_video_statistics"
)

GLUE_DB_GOLD = os.environ["GLUE_DB_GOLD"]

GLUE_TABLE_GOLD = os.environ.get(
    "GLUE_TABLE_GOLD",
    "top_videos"
)

GOLD_BUCKET = os.environ["S3_BUCKET_GOLD"]

GOLD_PATH = (
    f"s3://{GOLD_BUCKET}/youtube/top_videos/"
)

def lambda_handler(event, context):

    logger.info("Running Gold Layer Aggregation")
    query = f"""
SELECT
    title,
    channel_title,
    region,
    CAST(view_count AS BIGINT) AS views,
    CAST(like_count AS BIGINT) AS likes,
    CAST(comment_count AS BIGINT) AS comments
FROM {SILVER_TABLE}
ORDER BY CAST(view_count AS BIGINT) DESC
LIMIT 100
"""



    df = wr.athena.read_sql_query(
        sql=query,
        database=GLUE_DB_SILVER
    )

    logger.info(f"Rows returned: {len(df)}")

    wr.s3.to_parquet(
        df=df,
        path=GOLD_PATH,
        dataset=True,
        database=GLUE_DB_GOLD,
        table=GLUE_TABLE_GOLD,
        partition_cols=["region"],
        mode="overwrite",
        schema_evolution=True
    )

    logger.info(
        f"Gold data written to {GOLD_PATH}"
    )

    return {
        "statusCode": 200,
        "rows_processed": len(df),
        "gold_table": GLUE_TABLE_GOLD
    }
import os
import logging
import boto3
import awswrangler as wr

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment Variables
GLUE_DB_SILVER = os.environ["GLUE_DB_SILVER"]

SILVER_TABLE = os.environ.get(
    "GLUE_TABLE_VIDEO",
    "clean_video_statistics"
)

GLUE_DB_GOLD = os.environ["GLUE_DB_GOLD"]

GLUE_TABLE_GOLD = os.environ.get(
    "GLUE_TABLE_GOLD",
    "top_channels"
)

GOLD_BUCKET = os.environ["S3_BUCKET_GOLD"]

GOLD_PATH = (
    f"s3://{GOLD_BUCKET}/youtube/top_channels/"
)

def lambda_handler(event, context):

    logger.info("Running Gold Layer Aggregation")

    query = f"""
SELECT
    channel_title,
    SUM(CAST(view_count AS BIGINT)) AS total_views,
    SUM(CAST(like_count AS BIGINT)) AS total_likes,
    COUNT(*) AS total_videos
FROM {SILVER_TABLE}
GROUP BY channel_title
ORDER BY total_views DESC
LIMIT 100
"""

    df = wr.athena.read_sql_query(
        sql=query,
        database=GLUE_DB_SILVER
    )

    logger.info(f"Rows returned: {len(df)}")

    wr.s3.to_parquet(
        df=df,
        path=GOLD_PATH,
        dataset=True,
        database=GLUE_DB_GOLD,
        table=GLUE_TABLE_GOLD,
    
        mode="overwrite",
        schema_evolution=True
    )

    logger.info(
        f"Gold data written to {GOLD_PATH}"
    )

    return {
        "statusCode": 200,
        "rows_processed": len(df),
        "gold_table": GLUE_TABLE_GOLD
    }