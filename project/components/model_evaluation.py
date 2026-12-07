

from project.logging import logger
from project.utils.main_utils import write_yaml_file,load_object
import pandas as pd
from project.entity.artifact_entity import (ModelEvaluationartifcat,
                                            DataIngestionArtifact,
                                            ModelTrainingartifcat)
from project.entity.config_entity import ModelEvaluationConfig
from project.constants import TARGET_VARIABLE
from project.constants import DATE_COLUMN
from project.combined_model.Train_preprocess_model import SalesModel
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np

class ModelEvaluation:
    def __init__(self,model_evaluation_config:ModelEvaluationConfig,
                      model_training_artifcat:ModelTrainingartifcat,
                      data_ingestion_artifcat:DataIngestionArtifact):
        self.model_evaluation_config = model_evaluation_config
        self.model_training_artifcat = model_training_artifcat
        self.data_ingestion_artifcat = data_ingestion_artifcat
        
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
    
    def Model_Evaluation(self):
        
        test_data = pd.read_csv(self.data_ingestion_artifcat.test_file_path)
        logger.info("Loaded Test Data For Evaluation")
        
        # extract year ,month ,date from datecolumn
        test_data = self.__convert_date_time__(data=test_data,column=DATE_COLUMN)
        x_test ,actual = test_data.drop(TARGET_VARIABLE,axis = 1), test_data[TARGET_VARIABLE]

        model :SalesModel = load_object(filepath=self.model_training_artifcat.trained_modelobject_filepath)
        
        # predict the test data 
        predicted  = model.predict(x_test)
        
        # Now perform accuracies
            
        model_metrics = {
            "mae": round(float(mean_absolute_error(actual, predicted)), 4),
            "mse": round(float(mean_squared_error(actual,predicted)), 4),
            "rmse": round(float(np.sqrt(mean_squared_error(actual,predicted))), 4),
            "r2score": round(float(r2_score(actual, predicted)), 4),
        }
            
        write_yaml_file(data=model_metrics,filepath=self.model_evaluation_config.model_evaluation_metrics_yamlfile,name="Trained_Model")
        
        logger.info(f"Model Accurcay {model_metrics['r2score']}")
        
        return model_metrics
    
    def perform_modelevaluation(self)->ModelEvaluationartifcat:
        
        metrics = self.Model_Evaluation()
        
        model_evaluation_artifact = ModelEvaluationartifcat(
            mse=metrics["mse"],
            mae=metrics["mae"],
            rmse=metrics["rmse"],
            r2score=metrics["r2score"]
        )
        
        return model_evaluation_artifact
        
        