

from project.external_connections.mongodb_connection import MongoConnection
from project.logging import logger
import pandas as pd

class DataExtraction:

    def __init__(self):
        self.mongo_client = MongoConnection()

    def Extract_DataFrom_External_Source(self,collectionname:str,databasename: str | None = None)->pd.DataFrame:

        if databasename is None:
            collection_name = self.mongo_client.database[collectionname]
        else:
            collection_name = self.mongo_client.client[databasename][collectionname]
        data = list(collection_name.find().limit(10000))
        data = pd.DataFrame(data)
        if len(data)==0:
            raise ValueError(f"No data is present in dataframe {data}")
        data.drop(columns=["_id"],inplace=True)
        logger.info(f"DataFrame shape {data.shape}")
        return data
    


        

