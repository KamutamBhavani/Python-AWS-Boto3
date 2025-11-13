import logging
import boto3
from botocore.exceptions import ClientError
import os

# Configure logging to display errors in console
logging.basicConfig(level=logging.INFO)

def upload_file(file_name, bucket, object_name=None):
    """Upload a file to an S3 bucket."""
    if object_name is None:
        object_name = os.path.basename(file_name)
    
    s3_client = boto3.client('s3')
    try:
        s3_client.upload_file(file_name, bucket, object_name)
        logging.info(f"✅ File '{file_name}' successfully uploaded to bucket '{bucket}' as '{object_name}'.")
    except ClientError as e:
        logging.error(f"❌ Upload failed: {e}")
        return False
    except FileNotFoundError:
        logging.error(f"❌ File not found: {file_name}")
        return False
    return True

# Example usage (replace path and bucket name)
upload_file(
    r"C:\Users\bhava\OneDrive\Documents\MIT.pptx",
    "bhavani-bucket-98678705-96f0-4734-b79e-72dafb771c0c"
)


