import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Import the utility function we just created
from mabe_kaggle.utils.config_loader import load_config

def run_training_pipeline(config_path: str = "config/params.yaml"):
    """
    Executes the full training pipeline using parameters loaded from the config file.
    """
    print("--- Starting ML Training Pipeline ---")
    
    # 1. Load Configuration
    config = load_config(config_path)
    if not config:
        print("Pipeline aborted due to configuration loading error.")
        return

    # 2. Simulate Data Loading (using config parameters)
    processed_path = config.get('data', {}).get('processed_data_path', 'data/03_processed/default.csv')
    print(f"Attempting to load data from: {processed_path}")
    
    # --- Dummy Data Simulation ---
    # In a real scenario, you would use pandas.read_csv(processed_path)
    data = pd.DataFrame({
        'feature_1': range(100),
        'feature_2': [i % 5 for i in range(100)],
        'target': [i % 2 for i in range(100)],
        'video_id': [1] * 100 # Example column to drop
    })
    # --- End Dummy Data Simulation ---
    
    # 3. Apply Feature/Data Preparation (using config parameters)
    columns_to_drop = config.get('data', {}).get('drop_columns', [])
    data = data.drop(columns=columns_to_drop, errors='ignore')
    
    X = data.drop(columns=['target'])
    y = data['target']
    
    val_split = config.get('training', {}).get('validation_split', 0.2)
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=val_split, random_state=config['model']['random_state']
    )
    print(f"Data split into Training ({len(X_train)} samples) and Validation ({len(X_val)} samples).")
    
    # 4. Initialize and Train Model (using config parameters)
    model_config = config.get('model', {})
    print(f"Training model: {model_config.get('name', 'N/A')}")
    
    clf = RandomForestClassifier(
        n_estimators=model_config.get('n_estimators'),
        max_depth=model_config.get('max_depth'),
        random_state=model_config.get('random_state')
    )
    
    clf.fit(X_train, y_train)
    print("Model training complete.")
    
    # 5. Evaluate Model
    score = clf.score(X_val, y_val)
    print(f"Validation Accuracy: {score:.4f}")
    
    # In a real app, you would save the trained model to the 'models/' folder here.
    print("--- Pipeline Finished ---")

if __name__ == "__main__":
    # You can easily change the config file path if you have multiple configs (e.g., prod vs dev)
    run_training_pipeline() 
