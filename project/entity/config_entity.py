

import os 
from datetime import datetime
from dataclasses import dataclass
from project.constants import *

# TIME_FOLDER = f"{datetime.now().strftime('%Y-%m-%d %I-%M-%S-%p')}"
TIME_FOLDER = "2026-11-29 09-13-51-AM"
ARTIFACT_FODLER = "Artifacts"
MAIN_ARTIFACT_FOLDER = os.path.join(ARTIFACT_FODLER,TIME_FOLDER)


@dataclass
class TraininingConfiguration:
    artifcat :str = os.path.join("Artifcat",TIME_FOLDER)

artifcat = TraininingConfiguration()


@dataclass
class DataIngestionConfig:
    data_ingestion_main_folder : str = os.path.join(artifcat.artifcat,DATA_INGESTION_MAIN_FOLDER)
    data_ingestion_raw_folder :str = os.path.join(data_ingestion_main_folder,DATA_INGESTION_RAW_FOLDER)
    data_ingestion_rawdata_filepath :str = os.path.join(data_ingestion_raw_folder,DATA_INGESTION_RAW_DATA_FILE)
    data_ingestion_rawtraintest_folder :str = os.path.join(data_ingestion_main_folder,DATA_INGESTION_TRAIN_TEST_FOLDER)
    data_ingestion_rawtrain_filepath :str = os.path.join(data_ingestion_rawtraintest_folder,DATA_INGESTION_RAW_TRAIN_FILE_PATH)
    data_ingestion_rawtest_filepath :str = os.path.join(data_ingestion_rawtraintest_folder,DATA_INGESTION_RAW_TEST_FILE_PATH)

@dataclass
class DataValidationConfig:
    data_validation_main_folder :str = os.path.join(artifcat.artifcat,DATA_VALIDATION_MAIN_FOLDER)
    data_validation_schema_file_path :str = os.path.join(data_validation_main_folder,DATA_VALIDATION_SCHEMA_FILE)

@dataclass
class DataTranformationConfig:
    data_transforomation_main_folder : str  = os.path.join(artifcat.artifcat,DATA_TRANSFORMATION_MAIN_FOLDER)
    data_transformation_transformed_folder :str = os.path.join(data_transforomation_main_folder,DATA_TRANSFORMATION_TRANSFORMED_FOLDER)
    data_transformation_transformed_trainfilepath :str = os.path.join(data_transformation_transformed_folder,DATA_TRANSFORMATION_TRANSFORMED_TRAIN_FILEPATH)
    data_transformation_transformed_testfilepath :str = os.path.join(data_transformation_transformed_folder,DATA_TRANSFORMATION_TRANSFORMED_TEST_FILEPATH)
    data_transformation_preprcoess_object_folder :str = os.path.join(data_transforomation_main_folder,DATA_TRANSFORMATION_PREPROCESS_OBJECT_FODLER)
    data_transformation_preprocess_object_filepath :str = os.path.join(data_transformation_preprcoess_object_folder,DATA_TRANSFORMATION_PREPROCESS_OBJECT_FILE_PATH)

@dataclass
class ModelTrainingConfig:
    model_training_main_folder :str = os.path.join(artifcat.artifcat,MODEL_TRAINING_MAIN_FOLDER)
    model_training_trained_modelobject_folder :str = os.path.join(model_training_main_folder,MODEL_TRAINING_TRAINED_MODELOBJECT_FOLDER)
    model_training_trained_modelobject_filepath :str = os.path.join(model_training_trained_modelobject_folder,MDOEL_TRAINING_TRAINED_MODELOBJECT_FILEPATH)

@dataclass
class ModelEvaluationConfig:
    model_evaluation_main_folder : str = os.path.join(artifcat.artifcat,MODEL_EVALUTATION_MAIN_FOLDER)
    model_evaluation_metrics_yamlfile :str = os.path.join(model_evaluation_main_folder,MODEL_EVALUATION_METRICS_YAMLFILE)
    