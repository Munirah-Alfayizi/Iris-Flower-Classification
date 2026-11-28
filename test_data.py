from data_manager import IrisDataManager
 
# Create object
manager = IrisDataManager()

# Load and explore data
manager.load_data()
manager.explore_data()

# Get features and target
X = manager.get_features()
y = manager.get_target()

print("\nFeatures shape:", X.shape)
print("Target shape:", y.shape)
print("First 5 targets:", y[:5])