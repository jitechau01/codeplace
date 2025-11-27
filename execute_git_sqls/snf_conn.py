import snowflake.connector
import os

# Connection parameters
SF_ACCOUNT = "YVRTGUV-FDC33384"
SF_USER = "admin"
PRIVATE_KEY_PATH = "/home/cloud/work/env1.0/pythonSnowflakes/rsa_key.p8"  # Absolute path to your private key
PRIVATE_KEY_PASSPHRASE = os.getenv('passphrase')

# Establish the connection
conn = snowflake.connector.connect(
    user=SF_USER,
    account=SF_ACCOUNT,
    private_key_file=PRIVATE_KEY_PATH,
    private_key_file_pwd=PRIVATE_KEY_PASSPHRASE
)

# Create a cursor and execute a query
cur = conn.cursor()

