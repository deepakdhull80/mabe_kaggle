# MABe (Multi-Agent Behavior) - Kaggle Competition
## Project Overview
This repository houses the solution and experimentation pipeline for the Kaggle Multi-Agent Behavior (MABe) competition. The goal is to classify complex, multi-agent behaviors from video data, utilizing a well-structured machine learning workflow for feature engineering, model training, and reproducible experimentation.

## Setup and Installation
### Prerequisites
You need Python 3.10 or higher installed.

### Installation
This project is configured as a Python package using pyproject.toml. To install it in editable mode (so changes to the src folder are immediately reflected without re-installing), and to include development dependencies like pandas and scikit-learn:

#### Clone the Repository:
```bash
# Clone the repository using HTTPS
git clone 
cd MABe
```



#### Create a Virtual Environment (Recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows, use: .\venv\Scripts\activate
```

#### Install the Package:
(Note: You might need to manually add scikit-learn and pyyaml to your environment if they weren't in your original pyproject.toml dependencies, as they are used in the pipeline example.)
```bash
# Install core dependencies and the project in editable mode
pip install -e .

If you are using PyYAML for config loading, install it:
pip install pyyaml scikit-learn
```

## Project Structure

The project follows a standard machine learning structure to separate reusable code from raw data and exploratory analysis. Below is an overview of the directory structure:

```
MABe/
├── config/
│   └── params.yaml          # Configuration files defining hyperparameters, paths, and feature settings.
├── data/
├── notebooks/                # Jupyter Notebooks for exploratory data analysis (EDA) and model development.
├── src/
│   └── mabe_kaggle/         # Core Python package containing production-ready code modules.
├── models/                  # Storage for trained model files (.pkl, .pth) and checkpoints.
└── test/                    # Unit tests for critical functions (e.g., scoring logic).
```

## Running the ML Pipeline
The main training workflow is orchestrated by pipeline.py, which reads all necessary parameters from config/params.yaml.

##### Execution
To run the full training pipeline from the project root directory:
```bash
python src/mabe_kaggle/pipeline.py
```

##### Configuration
To run experiments with different settings, you can:

1. Modify the values in config/params.yaml.

2. Create a new configuration file (e.g., config/exp_v2.yaml) and pass the path to the script:
```bash
# (Requires modifying pipeline.py to accept and use arguments)
# Example: python src/mabe_kaggle/pipeline.py --config config/exp_v2.yaml
```

The current version of pipeline.py uses a hardcoded path, but extending it to accept command-line arguments is highly recommended for advanced experimentation.

## Testing
To run the unit tests (which currently check the custom evaluation function):

```bash
# You would typically use a test runner like pytest here
pytest test/
```