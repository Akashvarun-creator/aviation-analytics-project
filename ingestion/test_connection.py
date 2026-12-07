import snowflake.connector

from config.config import (
    SNOWFLAKE_ACCOUNT,
    SNOWFLAKE_USER,
    SNOWFLAKE_PASSWORD,
    SNOWFLAKE_DATABASE,
    SNOWFLAKE_SCHEMA

)

conn = snowflake.connector.connect(
    account=SNOWFLAKE_ACCOUNT,
    user=SNOWFLAKE_USER,
    password=SNOWFLAKE_PASSWORD,
    database=SNOWFLAKE_DATABASE,
    schema=SNOWFLAKE_SCHEMA

)
cursor = conn.cursor()
cursor.execute("""
    SELECT
       'AVIATION ANALYTICS PROJECT'
""")
result = cursor.fetchone()

print("Snowflake Response:",result[0])
cursor.close()
conn.close()