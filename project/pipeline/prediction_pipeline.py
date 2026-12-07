


import pandas as pd
from project.combined_model.Train_preprocess_model import SalesModel
from project.AWS.s3_operations import AWSs3Operations
from project.logging import logger
from project.constants import S3_BUCKET_NAME,OLD_S3_BUCKET_OBJECT
from project.AWS.s3_operations import AWSs3Operations

import pandas as pd


class CustomerInformation:
    def __init__(self,
                 Store,
                 DayOfWeek,
                 Customers,
                 Open,
                 Promo,
                 StateHoliday,
                 SchoolHoliday,
                 year,
                 month,
                 date):
        self.Store = Store
        self.DayOfWeek = DayOfWeek
        self.Customers = Customers
        self.Open = Open
        self.Promo = Promo
        self.StateHoliday = StateHoliday
        self.SchoolHoliday = SchoolHoliday
        self.year = year
        self.month = month
        self.date = date

    def convert_to_dataframe(self)->pd.DataFrame:
        data = {
            'Store':          [self.Store],
            'DayOfWeek':      [self.DayOfWeek],
            'Customers':      [self.Customers],
            'Open':           [self.Open],
            'Promo':          [self.Promo],
            'StateHoliday':   [self.StateHoliday],
            'SchoolHoliday':  [self.SchoolHoliday],
            'year':           [self.year],
            'month':          [self.month],
            'date':           [self.date],
        }
        data = pd.DataFrame(data)
        logger.info("user Data converted to Dataframe")
        return data

class sales_model:
    def __init__(self):
        self.buketname = S3_BUCKET_NAME
        self.model_object = OLD_S3_BUCKET_OBJECT
        self.operations = AWSs3Operations()
        logger.info(f"sales_model CREATED at id={hex(id(self))}")
    
    def predict(self,data:pd.DataFrame):
        
        # load the model from aws
        loaded_model:SalesModel = self.operations.load_model(bucket=self.buketname,model_object=self.model_object)
        prediction = loaded_model.predict(data=data)
        logger.info(f"Model prediction is {prediction}")
        return prediction[0]
        
        