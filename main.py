from src.firstmlopsproject import logger
from src.firstmlopsproject.pipelines.data_ingestion_pipeline import DataIngestionPipeline
from src.firstmlopsproject.pipelines.data_validation_pipeline import DataValidationPipeline
from src.firstmlopsproject.pipelines.data_transform_pipeline import DataTransformationPipeline
from src.firstmlopsproject.pipelines.data_training_pipeline import DataTrainingPipeline
from src.firstmlopsproject.pipelines.data_evaluation_pipeline import DataEvaluationPipeline

STAGE_NAME="Data Ingestion Stage"

try:
    logger.info(f">>>>>> {STAGE_NAME} started <<<<<")
    data_ingestion=DataIngestionPipeline()
    data_ingestion.initiate_data_ingestion()
    logger.info(f">>>>>> {STAGE_NAME} completed <<<<<\n\nx==========x")   
except Exception as e:
    logger.exception(e)
    raise e
    

STAGE_NAME="Data Validation Stage"

try:
    logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
    data_validation_pipeline=DataValidationPipeline()
    data_validation_pipeline.initiate_data_validation()
    logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Data Transformation Stage"
try:
    logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
    data_transformation_pipeline=DataTransformationPipeline()
    data_transformation_pipeline.initiate_data_transformation()
    logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e
    
    
STAGE_NAME="Model Training Stage"

try:
    logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
    data_training_pipeline=DataTrainingPipeline()
    data_training_pipeline.initiate_data_training()
    logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model Evaluation Stage"
try:
    logger.info(f">>>>>> Stage {STAGE_NAME} started <<<<<<")
    data_evaluation_pipeline=DataEvaluationPipeline()
    data_evaluation_pipeline.initiate_data_evaluation()
    logger.info(f">>>>>> Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e