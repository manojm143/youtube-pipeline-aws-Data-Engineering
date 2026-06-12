# 🎥 YouTube Trending Analytics Data Pipeline on AWS

## 📌 Project Overview

This project is an end-to-end Data Engineering Pipeline built on AWS that collects YouTube Trending Video data, processes it through a Medallion Architecture (Bronze → Silver → Gold), and generates business-ready analytics for visualization in Amazon QuickSight.

The pipeline automatically ingests trending video data from the YouTube Data API, stores raw data in Amazon S3, transforms it into optimized Parquet datasets, creates analytical aggregates, and provides interactive dashboards.

---

# 🚀 Project Objectives

- Build a scalable cloud-based data pipeline
- Automate YouTube data ingestion
- Implement Bronze, Silver, and Gold layers
- Optimize storage using Parquet format
- Create analytical datasets for reporting
- Build business dashboards using QuickSight
- Demonstrate real-world Data Engineering skills

---

# 🏗️ System Architecture

YouTube Data API
→ EventBridge
→ Lambda Ingestion
→ S3 Bronze Layer
→ Silver Transformation Lambdas
→ S3 Silver Layer (Parquet)
→ AWS Glue Catalog
→ Gold Aggregation Lambda
→ S3 Gold Layer
→ Athena
→ QuickSight

---

# ☁️ AWS Services Used

- Amazon S3
- AWS Lambda
- AWS Glue Data Catalog
- Amazon Athena
- Amazon QuickSight
- Amazon EventBridge
- Amazon SNS
- Amazon CloudWatch
- AWS IAM

---

# 📂 Project Structure

youtube-pipeline-aws/

- architecture-design/
- dashboards-of-results/
- lambda-codes/
  - ingestion_lambda.py
  - silver_video_statistics.py
  - silver_reference_data.py
  - gold_aggregation.py
- picks-of-project-structure-aws/
- README.md

---

# 🥉 Bronze Layer

Purpose: Store raw data exactly as received.

Sources:
- YouTube Trending Videos API
- YouTube Category Reference Data

Format:
- JSON

Example Structure:

youtube/raw_statistics/
youtube/raw_statistics_reference_data/

---

# 🥈 Silver Layer

Purpose: Clean and transform raw JSON into optimized Parquet datasets.

Transformations:
- JSON Flattening
- Schema Standardization
- Metadata Extraction
- Region Extraction
- Date Extraction
- Data Type Casting
- JSON → Parquet Conversion
- Category Deduplication

Output Tables:
- clean_video_statistics
- clean_reference_data

Format:
- Parquet

Benefits:
- Faster Queries
- Lower Storage Cost
- Better Compression

---

# 🥇 Gold Layer

Purpose: Create business-ready analytical datasets.

Tables:
- trending_analytics
- channel_analytics
- category_analytics

Metrics:
- Total Views
- Total Likes
- Total Comments
- Regional Trends
- Channel Performance
- Category Performance

---

# 🔄 End-to-End Workflow

1. EventBridge triggers ingestion Lambda.
2. Lambda fetches YouTube API data.
3. Raw JSON stored in Bronze S3.
4. Silver Lambdas transform JSON to Parquet.
5. Glue Catalog registers metadata.
6. Gold Lambda aggregates business metrics.
7. Athena queries Gold tables.
8. QuickSight builds dashboards.

---

# 📊 Dashboard Metrics

Regional Analysis:
- Views by Region
- Likes by Region
- Comments by Region

Category Analysis:
- Top Categories
- Category-wise Engagement

Channel Analysis:
- Top Channels
- Most Viewed Channels

Trending Analysis:
- Top Trending Videos
- Highest Engagement Videos

Visualizations:
- Donut Charts
- Bar Charts
- KPI Cards
- Trend Charts

---

# 🔐 Security

Implemented using IAM Roles and Policies:
- S3 Access
- Lambda Execution
- Glue Access
- Athena Access
- CloudWatch Logging

---

# ⚡ Performance Optimizations

- Serverless Architecture
- Parquet Storage
- Partitioned Data Lake
- Athena Query Optimization
- Glue Metadata Catalog

---

# 📉 Cost Optimization

- Event-Driven Processing
- Serverless Compute
- S3 Lifecycle Policies
- Athena Pay-per-Query

---

# 🧪 Testing

- API Response Validation
- S3 Upload Verification
- JSON Parsing Validation
- Parquet Generation Validation
- Athena Query Validation
- Dashboard Validation

---

# 🎯 Project Outcomes

✅ Automated Data Ingestion

✅ Bronze Data Lake

✅ Silver Transformation Layer

✅ Gold Analytics Layer

✅ Athena Query Engine

✅ QuickSight Dashboards

✅ End-to-End AWS Data Pipeline

---


---

# 👨‍💻 Author

Manoj Kumar

AWS Data Engineering Project
