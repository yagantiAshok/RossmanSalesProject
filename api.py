

from fastapi import FastAPI
from project.pipeline.prediction_pipeline import CustomerInformation,sales_model
from functools import cache
from pydantic import BaseModel,Field
from typing import Literal
from project.logging import logger


class SalesData(BaseModel):
    Store: int = Field(gt=0)
    DayOfWeek: int = Field(gt=0)
    Customers: int = Field(gt=0)
    Open : Literal[0,1]
    Promo :Literal[0,1]
    StateHoliday : Literal[0,1]
    SchoolHoliday: Literal[0,1]
    year: int = Field(gt=2010 , le=2016)
    month: int = Field(gt=1 , le=12)
    date: int = Field(gt=1 , le=31)

@cache
def get_model():
    return sales_model()

app = FastAPI(title="Sales Model Prediction")

@app.get("/")
def home():
    return "welcome to sales prediction"

@app.post("/predict")
def predict(sales:SalesData):
    
    logger.info(f"User data succesfully passed the pydantic validation")
    data = sales.model_dump()
    # create an object to convert this dictinary data into dataframe 
    information = CustomerInformation(**data)
    dataframe = information.convert_to_dataframe()
    model = get_model()
    prediction = model.predict(data=dataframe)
    
    
    return {"prediction": prediction}
    

