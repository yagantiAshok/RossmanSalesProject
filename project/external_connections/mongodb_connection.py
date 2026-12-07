


from project.logging import logger
import certifi
import pymongo
from project.constants import MONGODB_DATABASE,MONGODB_URI
import os
ca = certifi.where()

class MongoConnection:
    client = None
    def __init__(self,databasename = MONGODB_DATABASE):
            if MongoConnection.client is None :
                mongo_uri = os.getenv(MONGODB_URI)
                if mongo_uri is None:
                    raise ValueError(f"Environment Variable {mongo_uri} is not found")
                client = pymongo.MongoClient(mongo_uri,tlsCAFile=ca)
                MongoConnection.client = client
                client.admin.command("ping")
                logger.info("MongoDb server established")
                database = client[databasename]
            self.client = MongoConnection.client
            self.database = database



  