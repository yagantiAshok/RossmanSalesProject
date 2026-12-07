

from pathlib import Path

MODEL_FILE = Path("D:/AIML_Projects/new_project/project/config/model.yaml")

DATA_SET_NAME = "CreditRisk"
csv_file = ".csv"
TRAIN_TEST_SPLIT_RATIO = 0.3
RANDOM_STATE = 0
SCHEMA_FILEPATH = "D:/AIML_Projects/new_project/project/config/schema.yaml"
TRAINING_CONFIG_FILEPATH = "D:/AIML_Projects/new_project/project/config/training_config.yaml"
MODEL_FILEPATH = "D:/AIML_Projects/new_project/project/config/model.yaml"
MODEL_NAME = "models/linear_regression_model.pkl"

MONGODB_URI  = "credit_risk_mongodb"
MONGODB_DATABASE = "stores_database"
MONGODB_COLLECTIION = "sales"

TARGET_VARIABLE = "Sales"
DATE_COLUMN = "Date"

AWS_ACCESS_KEY_ID = "AWS_ACCESS_KEY_ID"
AWS_SECRET_ACCESS_KEY = "AWS_SECRET_ACCESS_KEY"
REGION_NAME = "ap-southeast-2"



"Data Ingestion related Constants"
DATA_INGESTION_MAIN_FOLDER :str = "DataIngestion"
DATA_INGESTION_RAW_FOLDER :str = "RawData"
DATA_INGESTION_TRAIN_TEST_FOLDER :str = "RawTrainTest"
DATA_INGESTION_RAW_DATA_FILE :str = f"{DATA_SET_NAME}Raw{csv_file}"
DATA_INGESTION_RAW_TRAIN_FILE_PATH :str = f"{DATA_SET_NAME}RawTrain{csv_file}"
DATA_INGESTION_RAW_TEST_FILE_PATH :str = f"{DATA_SET_NAME}RawTest{csv_file}"

"Data validation related Constants"
DATA_VALIDATION_MAIN_FOLDER :str = "DataValidation"
DATA_VALIDATION_SCHEMA_FILE : str = "SCHEMA.txt"

"Data Transformation related constants "
DATA_TRANSFORMATION_MAIN_FOLDER :str = "DataTransformation"
DATA_TRANSFORMATION_TRANSFORMED_FOLDER :str = "Transformed"
DATA_TRANSFORMATION_TRANSFORMED_TRAIN_FILEPATH : str = f"{DATA_SET_NAME}Train.npy"
DATA_TRANSFORMATION_TRANSFORMED_TEST_FILEPATH:str = f"{DATA_SET_NAME}Test.npy"
DATA_TRANSFORMATION_PREPROCESS_OBJECT_FODLER: str = "Preprocessed"
DATA_TRANSFORMATION_PREPROCESS_OBJECT_FILE_PATH :str ="preprocess.pkl"

"Model Training Related Constants"
MODEL_TRAINING_MAIN_FOLDER :str = "ModelTraining"
MODEL_TRAINING_TRAINED_MODELOBJECT_FOLDER :str = "TrainedModel"
MDOEL_TRAINING_TRAINED_MODELOBJECT_FILEPATH :str = "Model_Object.pkl"

"Model Evaluation Ralated constants "
MODEL_EVALUTATION_MAIN_FOLDER : str = "ModelEvaluation"
MODEL_EVALUATION_METRICS_YAMLFILE : str = "ModelMetrics.yaml"

"AWS REALTED VARIABLES"
NEW_S3_BUCKET_OBJECT = "modelv3.pkl"
S3_BUCKET_NAME = "newrosmanprojectbucket"
OLD_S3_BUCKET_OBJECT = "modelv2.pkl"
MODEL_THRESHOLD :float = 0.2
