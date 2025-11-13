import boto3
import logging
from botocore.exceptions import ClientError
import uuid

def create_bucket(bucket_name_prefix, region=None):
    """Create an S3 bucket with a unique name. Skip if similar bucket exists."""
    try:
        s3_client = boto3.client('s3', region_name=region)
        
        # Get all existing buckets
        existing_buckets = [b['Name'] for b in s3_client.list_buckets()['Buckets']]
        
        # Check if a bucket already exists that starts with the same prefix
        similar_buckets = [b for b in existing_buckets if bucket_name_prefix.lower() in b]
        
        if similar_buckets:
            print(f"⚠️ A bucket with similar name already exists: {similar_buckets}")
            print("⏩ Skipping creation.")
            return False
        
        # Create a unique name using UUID
        unique_bucket_name = f"{bucket_name_prefix.lower()}-{uuid.uuid4()}"
        
        # Create bucket based on region
        if region is None:
            s3_client.create_bucket(Bucket=unique_bucket_name)
        else:
            location = {'LocationConstraint': region}
            s3_client.create_bucket(
                Bucket=unique_bucket_name,
                CreateBucketConfiguration=location
            )

        print(f"✅ Successfully created bucket: {unique_bucket_name}")
        return True

    except ClientError as e:
        logging.error(e)
        return False


# Run the function
create_bucket("bhavani-bucket", "us-west-1")
