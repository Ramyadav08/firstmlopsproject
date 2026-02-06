from src.firstmlopsproject.components.data_validation import DataValidation
from src.firstmlopsproject import logger
from src.firstmlopsproject.config.configuration import ConfigurationManager

STAGE_NAME="Data Validation Stage"

class DataValidationPipeline:
    def __init__(self):
        pass
    
    def initiate_data_validation(self):
        config=ConfigurationManager()
        data_validation_config=config.get_data_validation_config()
        data_validation=DataValidation(config=data_validation_config)
        data_validation.validate_all_column()
        
    
if __name__=="__main__":
    try:
        logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
        data_validation_pipeline=DataValidationPipeline()
        data_validation_pipeline.initiate_data_validation()
        logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
        logger.exception(e)
        raise e