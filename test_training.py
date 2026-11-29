from data_manager import IrisDataManager
from model_trainer import IrisModelTrainer

# Load the Iris dataset
data_manager = IrisDataManager()

X = data_manager.get_features()
y = data_manager.get_target()

# Create and train the model
trainer = IrisModelTrainer()
model, X_test, y_test = trainer.train_model(X, y)

# Display test results
print("Features:", X.shape)
print("Target:", y.shape)
print("Test Features:", X_test.shape)
print("Test Target:", y_test.shape)

print("Model trained successfully!")