

from dataclasses import dataclass
from sklearn.compose import ColumnTransformer

@dataclass
class DataIngestionArtifact:
    train_file_path : str
    test_file_path : str
@dataclass
class DataValidationartifact:
    is_schema_success: bool
    
@dataclass
class DataTransformationartifcat:
    transform_trainfilepath:str 
    transform_testfilepath:str 
    preprocess_object : ColumnTransformer

@dataclass
class ModelTrainingartifcat:
    trained_modelobject_filepath : str 

@dataclass
class ModelEvaluationartifcat:
    mae : float
    mse : float
    rmse : float 
    r2score : float 
    

    