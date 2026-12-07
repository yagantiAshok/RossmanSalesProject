
import yaml 
from pathlib import Path 
from project.logging import  logger
from project.exception_handeling import CustomException
from box import ConfigBox
import numpy as np
import joblib 
from typing import Any

pathlike = str | Path

def _ensure_parent_dir_(path: pathlike)->None:
    path.parent.mkdir(exist_ok=True,parents=True)

def read_yaml_file(filepath:pathlike)->ConfigBox:
        
        with open(filepath,"r") as file:
            data = yaml.safe_load(file)
            if not isinstance(data,dict):
                raise ValueError(f"Data is not found or type is not Dict. The data is {data}")
            logger.info(f"Yaml Data Loaded from {filepath}")
            return ConfigBox(data)
  
    
def write_yaml_file(filepath:str,data:dict,name : str | None = None)->None:
        
        if not isinstance(data,dict):
              raise ValueError(f"To write into yaml file data must be in dict {data}")
        path = Path(filepath)
        _ensure_parent_dir_(path)
        data = {name:data} if name else data
        with open(path,"a",encoding="utf-8") as file:
            yaml.safe_dump(data,stream=file,default_flow_style=False,sort_keys=False)
            logger.info(f"Saved data into yaml at {filepath}")

def save_to_numpy(filepath:str,data)->None:

        path = Path(filepath)
        if path.suffix!=".npy":
              raise ValueError(f"Expected .npy file extenstion {path}")
        _ensure_parent_dir_(path)
        np.save(file=filepath,arr=data)
        logger.info(f"Numpy data save at {filepath}")

    
def load_numpy_data(filepath:str)->np.ndarray:

        data = np.load(file=filepath)
        logger.info(f"Numpy data loaded from {filepath}")
        return data

def save_object(filepath:str,data:Any)->None:

        path = Path(filepath)
        _ensure_parent_dir_(path)
        joblib.dump(value=data,filename=path)
        logger.info(f"Object saved at {filepath} ")

def load_object(filepath:str)->Any:

        try:
            data = joblib.load(filename=filepath)
            logger.info(f"Object loaded from {filepath}")
            return data
        except AttributeError as e:
              raise e(f"This Object {filepath} class in not present to construct Object") from e

def create_directories(directories:list)->None:

    for directory in directories:
        path = Path(directory)
        path.mkdir(parents=True,exist_ok=True)
        logger.info(f"Directory created at {directory}")


