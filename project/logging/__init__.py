

import logging 
from from_root import from_root
from datetime import datetime
import os 

FILE_FORMAT  = f"{datetime.now().strftime('%Y-%m-%d %I-%M-%S %p')}.log"

folder = os.path.join(from_root(),"LOGGER")
os.makedirs(folder,exist_ok=True)
File_path = os.path.join(folder,FILE_FORMAT)
logger_date_format = '%Y-%m-%d %I-%M-%S %p'
logger_format = "%(asctime)s - %(levelname)s - [ %(name)s - %(filename)s - %(message)s]"

logging.basicConfig(
    level=logging.INFO,
    datefmt=logger_date_format,
    format=logger_format,
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(filename=File_path)
    ]
)

logger = logging.getLogger(__name__)


