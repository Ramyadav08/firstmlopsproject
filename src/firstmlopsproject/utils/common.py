import os 
import sys
from src.firstmlopsproject import Logger
import json
import joblib
import yaml
from pathlib import Path
from ensure import ensure_annotations
from box import ConfigBox
from typing import Any
from box.exceptions import BoxValueError

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """Reads a YAML file and returns its contents as a ConfigBox object.

    Args:
        filepath (Path): The path to the YAML file.

    Returns:
        ConfigBox: The contents of the YAML file as a ConfigBox object.
    """
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
            Logger.info(f"YAML file read successfully from: {path_to_yaml}")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError("YAML file is empty or has invalid format")
    except Exception as e:
        raise e 
        
@ensure_annotations
def create_directories(path_to_directories: list[Path]) -> None:
    """Creates directories if they do not exist.

    Args:
        path_to_directories (list[Path]): List of directory paths to create.
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            Logger.info(f"Directory created at: {path}")
        
        
@ensure_annotations
def save_json(path: Path, data: dict[str, Any]) -> None:
    """Saves a dictionary as a JSON file.

    Args:
        path (Path): The path where the JSON file will be saved.
        data (dict[str, Any]): The dictionary to save as JSON.
    """
    with open(path, "w") as json_file:
        json.dump(data, json_file, indent=4)
    Logger.info(f"JSON file saved at: {path}")
    
@ensure_annotations
def load_json(path: Path) -> dict[str, Any]:
    """Loads a JSON file and returns its contents as a dictionary.

    Args:
        path (Path): The path to the JSON file.

    Returns:
        dict[str, Any]: The contents of the JSON file as a dictionary.
    """
    with open(path, "r") as json_file:
        data = json.load(json_file)
    Logger.info(f"JSON file loaded from: {path}")
    return ConfigBox(data)

@ensure_annotations
def save_bin(file_path: Path, data: Any) -> None:
    """Saves data to a binary file using joblib.

    Args:
        file_path (Path): The path where the binary file will be saved.
        data (Any): The data to save.
    """
    with open(file_path, "wb") as bin_file:
        joblib.dump(data, bin_file)
    Logger.info(f"Binary file saved at: {file_path}")
    
@ensure_annotations
def load_bin(file_path: Path) -> Any:
    """Loads data from a binary file using joblib.

    Args:
        file_path (Path): The path to the binary file.

    Returns:
        Any: The data loaded from the binary file.
    """
    with open(file_path, "rb") as bin_file:
        data = joblib.load(bin_file)
    Logger.info(f"Binary file loaded from: {file_path}")
    return data