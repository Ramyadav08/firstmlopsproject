from src.firstmlopsproject.config.configuration import ConfigurationManager
from src.firstmlopsproject.components.data_transform import DataTransFormation
from src.firstmlopsproject import logger


STAGE_NAME="Data Transformation Stage"

class DataTransformationPipeline:
    def __init__(self):
        pass
    
    def initiate_data_transformation(self):
        config=ConfigurationManager()
        data_transform_config=config.get_data_transformation_config()
        data_transform=DataTransFormation(config=data_transform_config)
        data_transform.train_test_splitting()
        
if __name__=="__main__":
    try:
        logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
        data_transformation_pipeline=DataTransformationPipeline()
        data_transformation_pipeline.initiate_data_transformation()
        logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
        logger.exception(e)
        raise e