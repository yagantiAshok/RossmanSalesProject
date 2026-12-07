

from sklearn.compose import ColumnTransformer
import pandas as pd
from project.logging import logger
import sklearn


class SalesModel:
    def __init__(self,preprocess:ColumnTransformer,
                      trained_model:sklearn.base):
        self.preprocess = preprocess
        self.trained_model = trained_model
        
    def predict(self,data:pd.DataFrame):
        
        logger.info("Entered into predict function in sales Model Class")
        if not isinstance(data,pd.DataFrame):
            raise ValueError("Hey Preprocess we need data in DataFrame")
        transformed_data = self.preprocess.transform(data)
        logger.info("preprocess the user data")
        prediction = self.trained_model.predict(transformed_data)
        logger.info("Model Predicted")
        return prediction
    
        
        
        
        