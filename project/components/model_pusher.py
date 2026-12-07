

from project.logging import logger
from project.AWS.s3_operations import AWSs3Operations
from project.entity.artifact_entity import DataIngestionArtifact,ModelEvaluationartifcat,ModelTrainingartifcat
from sklearn.metrics import r2_score
from project.constants import MODEL_THRESHOLD,S3_BUCKET_NAME,NEW_S3_BUCKET_OBJECT,OLD_S3_BUCKET_OBJECT,DATE_COLUMN,TARGET_VARIABLE
from project.combined_model.Train_preprocess_model import SalesModel
import pandas as pd




class ModelPusher:
    def __init__(self,data_ingestion_artifcat:DataIngestionArtifact,
                      model_evalutaion_artifcat:ModelEvaluationartifcat,
                      Model_training_artifcat:ModelTrainingartifcat):
        self.data_ingestion_artifcat = data_ingestion_artifcat
        self.model_training_artifcat = Model_training_artifcat
        self.model_evaluation_artfcat = model_evalutaion_artifcat
        self.operation = AWSs3Operations()
        
    @staticmethod
    def __convert_date_time__(data:pd.DataFrame,column :str):

        df = data
        if str(df[column].dtype)!="datetime64[ns]":
            df[column] = pd.to_datetime(df[column])
        # now extract date ,month , year 
        df["year"] = df[column].dt.year
        df["month"] = df[column].dt.month
        df["date"]  = df[column].dt.day
        
        # now remove data column
        
        df.drop(column,axis = 1,inplace=True)
        
        return df    
        
    def old_model_evaluation(self):
        
        if  self.operation.is_object_present(object_name=OLD_S3_BUCKET_OBJECT,bucket_name=S3_BUCKET_NAME):
            
            model:SalesModel = self.operation.load_model(bucket=S3_BUCKET_NAME,model_object=OLD_S3_BUCKET_OBJECT)
            data = pd.read_csv(self.data_ingestion_artifcat.test_file_path)
            data =self.__convert_date_time__(data=data,column=DATE_COLUMN)
            x_test,y_true = data.drop(TARGET_VARIABLE,axis = 1), data[TARGET_VARIABLE]
            predictions = model.predict(data=x_test)
            score = r2_score(y_true,predictions)
            return score
        return None
    
    def push_model(self):
        score = self.old_model_evaluation() 
        if score is not None:
            difference = self.model_evaluation_artfcat.r2score - score
            if difference>MODEL_THRESHOLD:
                self.operation.upload_file_to_s3(self.model_training_artifcat.trained_modelobject_filepath,S3_BUCKET_NAME,NEW_S3_BUCKET_OBJECT)
                logger.info(f"Model Difference is {difference} which is greater then Threshold, so new model pushed into s3")
            else:
                return f"new mdoel score  {self.model_evaluation_artfcat.r2score} is not greater then old model {score} "
        self.operation.upload_file_to_s3(self.model_training_artifcat.trained_modelobject_filepath,S3_BUCKET_NAME,NEW_S3_BUCKET_OBJECT)
        logger.info("No Model is present in s3 , so new model is pushed")
    

            
            
            
            
                
        
        
        
        
        
        
        
        
        
        
