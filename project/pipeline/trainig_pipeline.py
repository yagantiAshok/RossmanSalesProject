


from project.components.data_ingestion import DataIngestion
from project.components.data_validation import DataValidation
from project.components.data_preprocess import DataTransformation
from project.components.model_training import ModelTraining
from project.components.model_evaluation import ModelEvaluation
from project.components.model_pusher import ModelPusher
from project.entity.artifact_entity import (DataIngestionArtifact,
                                            DataValidationartifact,
                                            DataTransformationartifcat,
                                            ModelTrainingartifcat,
                                            ModelEvaluationartifcat)
from project.utils.main_utils import read_yaml_file
from project.necessary_cls.config_cls import config_dict
from project.constants import TRAINING_CONFIG_FILEPATH

class TrainingPipeline:
    def __init__(self,config_file_path = TRAINING_CONFIG_FILEPATH):
        self.config = read_yaml_file(config_file_path)

    def initiate_data_ingestion(self)->DataIngestionArtifact:

        data_ingestion_object = DataIngestion(data_ingestion_config=config_dict[self.config.ConfigDetails.DataIngestionConfig])
        data_ingestion_artifcat = data_ingestion_object.data_ingestion()
        return data_ingestion_artifcat
    
    def initiate_data_validation(self,data_ingestion_artifact:DataIngestionArtifact)->DataValidationartifact:

        data_validation_object = DataValidation(data_validation_config=config_dict[self.config.ConfigDetails.DataValidationConfig],
                                                data_ingestion_artifact=data_ingestion_artifact)
        data_validation_artifact = data_validation_object.perform_data_validation()
        return data_validation_artifact
    def iniitiate_data_transformation(self,data_ingestion_artifact:DataIngestionArtifact)->DataTransformationartifcat:
        
        data_transformation_object = DataTransformation(data_transformation_config=config_dict[self.config.ConfigDetails.DataTranformationConfig],
                                                        data_ingestion_artifcat=data_ingestion_artifact)
        data_transformation_artifcat = data_transformation_object.perform_data_transformation()
        return data_transformation_artifcat
    def initiate_model_training(self,data_transformation_artifact:DataTransformationartifcat)->ModelTrainingartifcat:
        
        model_training_object = ModelTraining(model_training_config=config_dict[self.config.ConfigDetails.ModelTrainingConfig],
                                              data_transformation_artifcat=data_transformation_artifact)
        model_training_artifcat = model_training_object.perform_model_training()
        return model_training_artifcat
    def initiate_model_evaluation(self,data_ingestion_artifcat:DataIngestionArtifact,model_training_artifcat:ModelTrainingartifcat)->ModelEvaluationartifcat:
        
        model_evaluation_object = ModelEvaluation(
            model_evaluation_config=config_dict[self.config.ConfigDetails.ModelEvaluationConfig],
            model_training_artifcat=model_training_artifcat,
            data_ingestion_artifcat=data_ingestion_artifcat
        )
        model_evaluation_artifcat = model_evaluation_object.perform_modelevaluation()
        return  model_evaluation_artifcat
        
    def run_pipeline(self):
        data_ingestion_artifact = self.initiate_data_ingestion()
        data_validation_artifact = self.initiate_data_validation(data_ingestion_artifact=data_ingestion_artifact)
        if not data_validation_artifact.is_schema_success:
            raise ValueError(f"Datavalidation is Not success")
        data_transformation_artifcat = self.iniitiate_data_transformation(data_ingestion_artifact=data_ingestion_artifact)
        model_training_artifcat = self.initiate_model_training(data_transformation_artifact=data_transformation_artifcat)
        model_evaluation_artifcat = self.initiate_model_evaluation(data_ingestion_artifcat=data_ingestion_artifact,model_training_artifcat=model_training_artifcat)
        model_pusher_object = ModelPusher(data_ingestion_artifcat=data_ingestion_artifact,
                                          model_evalutaion_artifcat=model_evaluation_artifcat,
                                          Model_training_artifcat=model_training_artifcat)
        model_pusher_object.push_model()
