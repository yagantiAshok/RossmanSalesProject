


from project.logging import logger
from project.constants import AWS_ACCESS_KEY_ID,AWS_SECRET_ACCESS_KEY,REGION_NAME
import boto3
import os

class AwsConnection:
    
    def __init__(self,aws_access_key = AWS_ACCESS_KEY_ID,aws_secret_access = AWS_SECRET_ACCESS_KEY,region_name = REGION_NAME):
        
        aws_access_key = os.getenv(aws_access_key)
        aws_secret_access = os.getenv(aws_secret_access)
        if aws_access_key is None:
            raise ValueError(f"aws access key is missing {AWS_ACCESS_KEY_ID}")
        if aws_secret_access is None:
            raise ValueError(f"aws sceret access key is missing {AWS_SECRET_ACCESS_KEY}")
        
        s3_client = boto3.client("s3",
            aws_access_key_id = aws_access_key,
            aws_secret_access_key = aws_secret_access,
            region_name = region_name
        )
        self.client = s3_client
        
        
        
    
        
            
