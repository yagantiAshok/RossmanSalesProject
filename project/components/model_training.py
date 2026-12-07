

from project.logging import logger
from project.utils.main_utils import save_object, read_yaml_file,load_numpy_data,load_object,create_directories
from project.constants import MODEL_FILE
from project.necessary_cls.model_cls import model_dic
from project.entity.config_entity import ModelTrainingConfig
from project.entity.artifact_entity import ModelTrainingartifcat,DataTransformationartifcat
from project.combined_model.Train_preprocess_model import SalesModel

class ModelTraining:
    def __init__(self,model_training_config:ModelTrainingConfig,
                      data_transformation_artifcat:DataTransformationartifcat,
                      modelfile = MODEL_FILE):
        self.model_training_config = model_training_config
        self.data_transformation_artifcat = data_transformation_artifcat
        self.model = read_yaml_file(modelfile)
    
    def Model_Training(self):
        
        # load preprocessed train data using numpy
        train_data = load_numpy_data(filepath=self.data_transformation_artifcat.transform_trainfilepath)
        x_train = train_data[:,:-1]
        y_train = train_data[:,-1]
        
        # get the any model from model.yaml without hardcode
        model_name = model_dic[self.model.ModelName.DecisionTreeRegressor.name]
        params = self.model.ModelName.DecisionTreeRegressor.params
        model = model_name(**params)
        
        # now train the model
        trained_model = model.fit(x_train,y_train)
        
        # Now save this model and preprocess into single object
        # load the object 
        preprocess_object = load_object(filepath=self.data_transformation_artifcat.preprocess_object)
        sales_model_object = SalesModel(
            preprocess=preprocess_object,
            trained_model=trained_model
            
        )
        
        # now save the sales model object
        create_directories([self.model_training_config.model_training_trained_modelobject_folder])
        save_object(data=sales_model_object,filepath=self.model_training_config.model_training_trained_modelobject_filepath)
        logger.info("Successfully completed training and saved the salesmodel object")
    
    def perform_model_training(self)->ModelTrainingartifcat:
        
        self.Model_Training()
        model_training_artifact = ModelTrainingartifcat(
            trained_modelobject_filepath=self.model_training_config.model_training_trained_modelobject_filepath
        )
        return model_training_artifact
    
        
        
        