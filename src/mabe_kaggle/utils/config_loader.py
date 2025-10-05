# src/mabe_kaggle/utils/config_loader.py

import yaml
from pathlib import Path

def load_config(config_path: str = "config/params.yaml") -> dict:
    """
    Loads configuration parameters from a YAML file.

    Args:
        config_path: The path to the YAML configuration file.

    Returns:
        A dictionary containing the configuration data.
    """
    try:
        # Resolve the path relative to the current working directory
        full_path = Path(config_path).resolve()
        
        # Check if the file exists
        if not full_path.exists():
            print(f"ERROR: Configuration file not found at {full_path}")
            return {}
            
        with open(full_path, 'r') as file:
            config = yaml.safe_load(file)
            print(f"Successfully loaded configuration from {config_path}")
            return config
            
    except Exception as e:
        print(f"An error occurred while loading the config file: {e}")
        # Return empty dict or re-raise the error depending on desired strictness
        return {}

# Note: You need to install the PyYAML library for this to work:
# pip install pyyaml
