


import joblib
from project.logging import logger
from project.external_connections.aws_connection import AwsConnection
import boto3
from project.constants import REGION_NAME
import io
from boto3.exceptions import S3UploadFailedError
from botocore.exceptions import ClientError



class AWSs3Operations:
    def __init__(self):
        aws_connection_objct = AwsConnection()
        self.client: boto3.client = aws_connection_objct.client
        self.loaded_model = None
    
    def is_bucket_present(self,bucket_name):
        
        buckets = self.client.list_buckets()
        is_present = [buc for buc in buckets["Buckets"] if buc["Name"]==bucket_name]
        if len(is_present)==0:
            logger.info(f"No, Bucket {bucket_name} is not present")
            return False
        logger.info(f"Yes, Bucket {bucket_name} is  present")
        return True
    
    def createbucket(self,bucket_name,region=REGION_NAME):
        
        self.client.create_bucket(Bucket = bucket_name,CreateBucketConfiguration = {"LocationConstraint":region})
        logger.info(f"Bucket, {bucket_name} created")
    
    def is_object_present(self, bucket_name,object_name):
        
        if self.is_bucket_present(bucket_name=bucket_name):
            try:
              response = self.client.head_object(Bucket = bucket_name, Key = object_name)
              logger.info(f"Object {object_name} is present in bucket {bucket_name} and content length {response.get('ContentLength')}")
              return True
            except ClientError as e:
                if e.response["Error"]["Code"] == "404":
                    logger.info(f"Object {object_name} is not  present in bucket {bucket_name}")
                    return False
                else:
                    raise
        return False   
    def get_model_object_from_bucket(self,bucket_name,object_name):
        
        if self.is_object_present(bucket_name=bucket_name,object_name=object_name):
            
            information = self.client.get_object(Bucket = bucket_name, Key = object_name)
            response = information.get("Body")
            model_bytes = io.BytesIO(response.read())
            model = joblib.load(model_bytes)
            logger.info(f"Model Loaded From s3 bucket , {object_name}")
            return model
        else:
            return False
    
    def upload_file_to_s3(self,localfolder,bucket_name,virtualfolder):
        
        try:
            self.client.upload_file(localfolder,bucket_name,virtualfolder)
            logger.info(f"Local File uploded to  specified bucket , {bucket_name} ")
        except S3UploadFailedError as e:
            inner = e.__cause__ or e.__context__
            if isinstance(inner,ClientError):
                if inner.response["Error"]["Code"] == "NoSuchBucket":
                    self.createbucket(bucket_name=bucket_name)
                    self.client.upload_file(localfolder,bucket_name,virtualfolder)
                    logger.info(f"Local File uploded to  specified bucket , {bucket_name} ")
                else:
                    raise
            else:
                raise
    
    def load_model(self,bucket,model_object):
        
        if self.loaded_model is None:
            self.loaded_model = self.get_model_object_from_bucket(bucket_name=bucket,object_name=model_object)
        return self.loaded_model
    
        
    

                    
                    
            
        
            
        
        
        
        
    
    
        
        
        
    
        