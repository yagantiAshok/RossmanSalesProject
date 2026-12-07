

from project.logging import logger
from project.utils.main_utils import read_yaml_file,save_to_numpy,create_directories,save_object
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
import pandas as pd
from datetime import datetime
from project.entity.config_entity import DataTranformationConfig
from project.entity.artifact_entity import DataIngestionArtifact,DataTransformationartifcat
from project.constants import SCHEMA_FILEPATH
import yaml
import numpy as np


class DataTransformation:
    def __init__(self, data_transformation_config:DataTranformationConfig,
                       data_ingestion_artifcat:DataIngestionArtifact,
                       schema_filepath = SCHEMA_FILEPATH):
        self.data_transformation_config = data_transformation_config
        self.data_ingestion_artifcat = data_ingestion_artifcat
        self.schema : yaml = read_yaml_file(schema_filepath)
    
    def preprocess_object(self):
        
        numerical_features = list(self.schema.numerical_features)
        pipe_line = Pipeline(steps=
            [("imputer",SimpleImputer(strategy="median")),
              ("scaling",StandardScaler())]
        )
        
        preprocess = ColumnTransformer(
            [("num",pipe_line,numerical_features)]
        )
        return preprocess
    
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
    
    def transform_test_train_data(self):
        
        # load train test data
        train_data = pd.read_csv(self.data_ingestion_artifcat.train_file_path)
        test_data = pd.read_csv(self.data_ingestion_artifcat.test_file_path)
        logger.info("Both train test data loaded")
        
        # now convert date column into num features
        date_column = self.schema.date_column.column 
        train_data = self.__convert_date_time__(data=train_data,column=date_column)
        test_data = self.__convert_date_time__(data=test_data,column=date_column)
        
        # Now fit the preprocess 
        preprocess = self.preprocess_object()
        fitted_preprocess = preprocess.fit(train_data)
        train_data_tranform = fitted_preprocess.transform(train_data)
        test_data_transform = fitted_preprocess.transform(test_data)
        
        # concatenate target for both train test
        target_column = self.schema.target_column.column
        train_data_tranform_con = np.c_[train_data_tranform,train_data[target_column]]
        test_data_transform_con = np.c_[test_data_transform,test_data[target_column]]
        
        #  now save test train in numpy format 
        create_directories([self.data_transformation_config.data_transformation_transformed_folder])
        save_to_numpy(data=train_data_tranform_con,filepath=self.data_transformation_config.data_transformation_transformed_trainfilepath)
        save_to_numpy(data=test_data_transform_con,filepath=self.data_transformation_config.data_transformation_transformed_testfilepath)
        
        # save preprocess object
        save_object(data=preprocess,filepath=self.data_transformation_config.data_transformation_preprocess_object_filepath)
        
        logger.info("Transformed Train and Test Data and saved as numpy ")
        logger.info("saved preprocess object ")
    def perform_data_transformation(self)->DataTransformationartifcat:
        
        self.transform_test_train_data()
        data_transformation_artifcat = DataTransformationartifcat(
            transform_testfilepath=self.data_transformation_config.data_transformation_transformed_testfilepath,
            transform_trainfilepath = self.data_transformation_config.data_transformation_transformed_trainfilepath,
            preprocess_object=self.data_transformation_config.data_transformation_preprocess_object_filepath
        )
        return data_transformation_artifcat
        
    
        
        
        
        
        
        