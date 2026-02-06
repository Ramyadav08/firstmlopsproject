from src.firstmlopsproject.config.configuration import ConfigurationManager
from src.firstmlopsproject.components.data_transform import DataTransFormation
from src.firstmlopsproject import logger
from pathlib import Path

STAGE_NAME="Data Transformation Stage"

class DataTransformationPipeline:
    def __init__(self):
        pass
    
    def initiate_data_transformation(self):
        try:
            with open(Path("artifacts/data_validation/status.txt"),"r") as f:
                status=f.read().split(" ")[-1]
            if status=="True":    
                config=ConfigurationManager()
                data_transform_config=config.get_data_transformation_config()
                data_transform=DataTransFormation(config=data_transform_config)
                data_transform.train_test_splitting()
            else:
                raise Exception("Data Validation failed. Data Transformation cannot be initiated.")
        except Exception as e:
            logger.exception(e)
            raise e
        
        
