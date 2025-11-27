import os
from snf_conn import cur

cur.execute(" use role sysadmin");
def set_context():
    cur.execute(" create or replace database cortex_analyst_demo");
    cur.execute(" create or replace schema revenue_timeseries");

    cur.execute(""" CREATE WAREHOUSE IF NOT EXISTS cortex_analyst_wh
        WAREHOUSE_SIZE = 'large'
        WAREHOUSE_TYPE = 'standard'
        AUTO_SUSPEND = 60
        AUTO_RESUME = TRUE
        INITIALLY_SUSPENDED = TRUE
    COMMENT = 'warehouse for cortex analyst demo' """);

    cur.execute(" create or replace stage raw_data DIRECTORY = (ENABLE = TRUE) """);

def create_tables():
    cur.execute(""" CREATE OR REPLACE TABLE CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE (
    DATE DATE,
    REVENUE FLOAT,
    COGS FLOAT,
    FORECASTED_REVENUE FLOAT
    ) """);

    cur.execute(""" CREATE OR REPLACE TABLE CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE_BY_PRODUCT (
    DATE DATE,
    PRODUCT_LINE VARCHAR(16777216),
    REVENUE FLOAT,
    COGS FLOAT,
    FORECASTED_REVENUE FLOAT
    ) """);

    cur.execute(""" CREATE OR REPLACE TABLE CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE_BY_REGION (
    DATE DATE,
    SALES_REGION VARCHAR(16777216),
    REVENUE FLOAT,
    COGS FLOAT,
    FORECASTED_REVENUE FLOAT
    ) """);

def upload_stage_files():
    local_file_path=os.path.dirname(os.path.dirname(__file__))+'/cortex-analyst/data/'
    yml_file_path=os.path.dirname(os.path.dirname(__file__))+'/cortex-analyst/'
    productRevenue='daily_revenue_by_product_combined.csv'
    regionRevenue='daily_revenue_by_region_combined.csv'
    combinedRevenue='daily_revenue_combined.csv'
    revenueTimeseries='revenue_timeseries.yaml'
    stage_name = '@raw_data'

    cur.execute(f"PUT file://{local_file_path}{productRevenue} {stage_name} AUTO_COMPRESS=False OVERWRITE=TRUE")
    cur.execute(f"PUT file://{local_file_path}{regionRevenue} {stage_name} AUTO_COMPRESS=False OVERWRITE=TRUE")
    cur.execute(f"PUT file://{local_file_path}{combinedRevenue} {stage_name} AUTO_COMPRESS=False OVERWRITE=TRUE")
    cur.execute(f"PUT file://{yml_file_path}{revenueTimeseries} {stage_name} AUTO_COMPRESS=False OVERWRITE=TRUE")

def load_data():
    cur.execute(""" COPY INTO CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE
    FROM @raw_data
    FILES = ('daily_revenue_combined.csv')
    FILE_FORMAT = (
        TYPE=CSV,
        SKIP_HEADER=1,
        FIELD_DELIMITER=',',
        TRIM_SPACE=FALSE,
        FIELD_OPTIONALLY_ENCLOSED_BY=NONE,
        REPLACE_INVALID_CHARACTERS=TRUE,
        DATE_FORMAT=AUTO,
        TIME_FORMAT=AUTO,
        TIMESTAMP_FORMAT=AUTO
        EMPTY_FIELD_AS_NULL = FALSE
        error_on_column_count_mismatch=false
    )
    ON_ERROR=CONTINUE
    FORCE = TRUE """);

    cur.execute(""" COPY INTO CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE_BY_PRODUCT
    FROM @raw_data
    FILES = ('daily_revenue_by_product_combined.csv')
    FILE_FORMAT = (
        TYPE=CSV,
        SKIP_HEADER=1,
        FIELD_DELIMITER=',',
        TRIM_SPACE=FALSE,
        FIELD_OPTIONALLY_ENCLOSED_BY=NONE,
        REPLACE_INVALID_CHARACTERS=TRUE,
        DATE_FORMAT=AUTO,
        TIME_FORMAT=AUTO,
        TIMESTAMP_FORMAT=AUTO
        EMPTY_FIELD_AS_NULL = FALSE
        error_on_column_count_mismatch=false
    )
    ON_ERROR=CONTINUE
    FORCE = TRUE """);

    cur.execute(""" COPY INTO CORTEX_ANALYST_DEMO.REVENUE_TIMESERIES.DAILY_REVENUE_BY_REGION
    FROM @raw_data
    FILES = ('daily_revenue_by_region_combined.csv')
    FILE_FORMAT = (
        TYPE=CSV,
        SKIP_HEADER=1,
        FIELD_DELIMITER=',',
        TRIM_SPACE=FALSE,
        FIELD_OPTIONALLY_ENCLOSED_BY=NONE,
        REPLACE_INVALID_CHARACTERS=TRUE,
        DATE_FORMAT=AUTO,
        TIME_FORMAT=AUTO,
        TIMESTAMP_FORMAT=AUTO
        EMPTY_FIELD_AS_NULL = FALSE
        error_on_column_count_mismatch=false
    )
    ON_ERROR=CONTINUE
    FORCE = TRUE """);


#set_context()
cur.execute(""" USE warehouse cortex_analyst_wh """);
cur.execute(""" USE cortex_analyst_demo.revenue_timeseries """);
#create_tables()
#upload_stage_files()
load_data()