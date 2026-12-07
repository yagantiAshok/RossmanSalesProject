

# import os 

# file = "dockerfile/file/file1"
# split = os.path.split(file)

# print(split)

# from project.logging import logger
# logger.info("This is for just confirmation")
import yaml
# print(logger.__name__)
from project.constants import MODEL_FILE
import numpy as np
from pathlib import Path

from project.utils.main_utils import (read_yaml_file,write_yaml_file,
                                      load_numpy_data,save_to_numpy,
                                      load_object,save_object,
                                      create_directories)

# class stu:
#     def __init__(self,marks):
#         self.name = "ashok"
#         self.age = "anil"
#         self.marks = marks
# obj1 = stu(100)

# data = read_yaml_file(MODEL_FILE)
# print(data)
# print(data.lr)

# write_yaml_file("checking.yaml",{"AShok":90})
# data = read_yaml_file("checking.yaml")
# print(data)

# save_to_numpy(filepath="numpy.npy",data=np.array([1,2,3]))
# data  = load_numpy_data("numpy.npy")
# print(data)

# # save_object(filepath="object.joblib",data=obj1)
# data = load_object(filepath="object.joblib")
# print(data.__dict__)

# create_directories(["model/v1.0"])
# create_directories(["model/v2.0"])

# name = "sts"
# if name:
#     print("yas")
# else:
#     print("no")

# class stu:
#     def __init__(self,name):
#         self.name = name
#     def greet(self):
#         return f"welcome my dear {self.name}"
    


