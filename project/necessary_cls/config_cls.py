

from project.entity.config_entity import (DataIngestionConfig,
                                          DataValidationConfig,
                                          DataTranformationConfig,
                                          ModelTrainingConfig,
                                          ModelEvaluationConfig)

config_dict = {
    "DataIngestionConfig":DataIngestionConfig,
    "DataValidationConfig":DataValidationConfig,
    "DataTranformationConfig":DataTranformationConfig,
    "ModelTrainingConfig":ModelTrainingConfig,
    "ModelEvaluationConfig":ModelEvaluationConfig
}