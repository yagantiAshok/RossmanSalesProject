

from project.logging import logger
from project.exception_handeling import CustomException
from project.entity.config_entity import DataValidationConfig
from project.entity.artifact_entity import (DataValidationartifact,
                                            DataIngestionArtifact)
import pandas as pd
from project.utils.main_utils import read_yaml_file,create_directories
from project.constants import SCHEMA_FILEPATH


class DataValidation:
    def __init__(self,data_validation_config:DataValidationConfig,
                 data_ingestion_artifact:DataIngestionArtifact,
                 schema_file = SCHEMA_FILEPATH):
        self.data_validation_config = data_validation_config
        self.data_ingestion_artifcat = data_ingestion_artifact
        self.schema = read_yaml_file(schema_file)

    def checking_test_schema(self):

        target = self.schema.target_column.column
        test_data = pd.read_csv(self.data_ingestion_artifcat.test_file_path)
        test_data:pd.DataFrame = test_data.drop(target,axis = 1)

        test_columns = test_data.columns.tolist()
        train_columns = self.schema.training_schema.keys()
        validation_status = True
        erros = []

        "Missing Train columns in Test"
        missing_columns = []
        for column in train_columns:
            if column not in test_columns:
                missing_columns.append(column)
                validation_status = False
        erros.append(f"Missing Train columns in Test {missing_columns}")

        "Missing Test columns in Train"
        missing_columns_test = []
        for column in test_columns:
            if column not in train_columns:
                missing_columns_test.append(column)
        erros.append(f"Missing Train columns in Test {missing_columns_test}")

        "Checking Schema"
        schema_failed_columns = []
        for key,data_type in self.schema.training_schema.items():
            if key in test_columns:
                test_type = str(test_data[key].dtype)
                if test_type!=data_type:
                    validation_status= False
                    schema_failed_columns.append(
                        {"Column":key,
                         "Original_type":data_type,
                         "test_type":test_type}
                    )
        erros.append(f"schema failed columns  {schema_failed_columns}")

        "Checking the nan ratio"
        nan_columns = []
        for column in test_columns:
            nan_ratio = test_data[column].isnull().mean()*100
            if nan_ratio>0:
                nan_columns.append(
                    {"Column":column,
                     "Nan_ratio":nan_ratio}
                )
        erros.append(f"Checking Nan columns {nan_columns}")

        erros.append(f"How many duplicates rwos {test_data.duplicated().sum()}")

        create_directories([self.data_validation_config.data_validation_main_folder])
        with open(self.data_validation_config.data_validation_schema_file_path,"w") as file:
            file.write(f"VALIDATION_STATUS : {validation_status}\n\n")
            for error in erros:
                file.write(f"{error}\n\n")
        logger.info(f"VALIDATION_STATUS: {validation_status}")
        logger.info(f"Errors are : {erros}")

            
        return validation_status

    def perform_data_validation(self)->DataValidationartifact:

        validation  = self.checking_test_schema()
        data_validation_artifact = DataValidationartifact(
            is_schema_success=validation
        )
        return data_validation_artifact

        









