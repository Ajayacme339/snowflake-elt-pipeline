# Snowflake ELT Pipeline — People Analytics

An end-to-end **ELT pipeline built on Snowflake** using the **Medallion Architecture** (Bronze → Silver → Gold). Built as part of a 100 Days of AI & Data Engineering challenge (Day 75).

The pipeline ingests employee **absence** and **engagement survey** data from multiple file formats, stages and cleans it, and serves analytics-ready facts and dimensions.

![ELT Pipeline Architecture](elt_pipeline_diagram.png)

## Architecture

| Layer | Purpose | Objects |
|-------|---------|---------|
| **Bronze** | Land raw data as-is | `employee_absence`, `employee_data_json`, `employee_data_parquet` |
| **Silver** | Clean, parse VARIANT, stage into a trusted model | `employee_data_stg` / `dt_employee_data_stg` |
| **Gold** | Business-ready analytics | `dim_employee` (SCD Type 2), `fact_engagement_survey`, `fact_absence` |

## What's Inside

| Notebook | Focus |
|----------|-------|
| `BATCH_LOAD.ipynb` | Batch loading CSV, JSON & Parquet into Bronze via stages + `COPY INTO` (incl. `MATCH_BY_COLUMN_NAME` and `PARSE_JSON` handling) |
| `SNOWPIPE.ipynb` | Continuous ingestion with Snowpipe (`SYSTEM$PIPE_STATUS`, `COPY_HISTORY`) |
| `STREAM_TASK.ipynb` | Change-driven orchestration with Streams + Tasks |
| `DYNAMICTABLE.ipynb` | Declarative incremental pipelines with Dynamic Tables (`TARGET_LAG = '5 minutes'`) |
| `CORE_MODEL_GOLD.ipynb` | SCD Type 2 dimensions + aggregated fact tables |
| `DATA_QUALITY.ipynb` | Data quality checks — manual + DMFs |
| `ELT_MONITORING_TASKS1.ipynb` | Comprehensive logging with task/stream/log tables |

## Key Concepts Demonstrated

- ELT process and its phases
- Medallion Architecture (Bronze / Silver / Gold)
- Batch loading of CSV, JSON & Parquet (stages + `COPY INTO`)
- Continuous ingestion with Snowpipe
- Silver-layer staging from Bronze data
- Gold-layer transformations (facts & dimensions, SCD Type 2)
- Streams and Tasks for orchestration
- Incremental merge with Dynamic Tables
- Comprehensive logging (tasks / streams / log tables)
- Data quality validation — manual checks + Data Metric Functions (DMFs)

## Tech Stack

- **Snowflake** (SQL, Snowpipe, Streams, Tasks, Dynamic Tables, DMFs)
- **Python** (`matplotlib` for the architecture diagram)

## Data

The `data/` folder contains small **sample** employee datasets (absence + engagement survey) in CSV, JSON, and Parquet formats used to drive the pipeline demos.
