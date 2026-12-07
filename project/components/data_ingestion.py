


from project.logging import logger
from project.DataExtract.mongodb import DataExtraction
from project.entity.config_entity import DataIngestionConfig
from project.entity.artifact_entity import DataIngestionArtifact
import pandas as pd
from project.utils.main_utils import create_directories
from project.constants import MONGODB_COLLECTIION,MONGODB_DATABASE,TRAIN_TEST_SPLIT_RATIO,RANDOM_STATE
from sklearn.model_selection import train_test_split


class DataIngestion:

    def __init__(self,data_ingestion_config:DataIngestionConfig,
                 collection_name = MONGODB_COLLECTIION,
                 data_base_name = MONGODB_DATABASE):

       self.data_ingestion_config = data_ingestion_config
       self.collection_name = collection_name
       self.data_base_name = data_base_name
       self.data_extract = DataExtraction()

    def get_raw_data_from_external_sources(self)->pd.DataFrame:

        data :pd.DataFrame= self.data_extract.Extract_DataFrom_External_Source(collectionname=self.collection_name,databasename=self.data_base_name)
        create_directories([self.data_ingestion_config.data_ingestion_raw_folder])
        data.to_csv(self.data_ingestion_config.data_ingestion_rawdata_filepath,index=False)
        logger.info("Raw Data saved Data Ingestion Raw Artifact Folder")
        return data
    
    def split_data_into_train_test(self):

        data = self.get_raw_data_from_external_sources()
        train , test = train_test_split(data,test_size=TRAIN_TEST_SPLIT_RATIO,random_state=RANDOM_STATE)
        create_directories([self.data_ingestion_config.data_ingestion_rawtraintest_folder])
        train.to_csv(self.data_ingestion_config.data_ingestion_rawtrain_filepath,index=False)
        test.to_csv(self.data_ingestion_config.data_ingestion_rawtest_filepath,index=False)
        logger.info("Both Train Test raw Data splitted")

    def data_ingestion(self):

        self.split_data_into_train_test()
        data_ingestion_artifcat = DataIngestionArtifact(
            test_file_path=self.data_ingestion_config.data_ingestion_rawtest_filepath,
            train_file_path=self.data_ingestion_config.data_ingestion_rawtrain_filepath
        )
        return data_ingestion_artifcat

    



