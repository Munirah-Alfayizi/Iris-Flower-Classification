import pandas as pd
import numpy as np
from sklearn.datasets import load_iris

class IrisDataManager:
    
    def __init__(self):
        self.data = None
        self.feature_names = None
        self.target_names = None

    # Load Iris Dataset
    def load_data(self):
         iris = load_iris(as_frame=True)
         
         self.data = iris.frame.copy()
         self.feature_names = iris.feature_names
         self.target_names = iris.target_names

         # Add flower species names
         species_map = dict(enumerate(self.target_names))
         self.data["species"] = self.data["target"].map(species_map)

         print("Iris dataset loaded successfully!")
         return self.data

    # Explore Dataset
    def explore_data(self):
        
         if self.data is None:
             self.load_data()

         print("\nFirst 5 Rows:")
         print(self.data.head())

         print("\nDataset Information:")
         self.data.info()

         print("\nStatistical Summary:")
         print(self.data.describe())

         print("\nNumber of Rows and Columns:")
         print(self.data.shape)

         print("\nMissing Values:")
         print(self.data.isnull().sum())

    # Get Features
    def get_features(self):
        
         if self.data is None:
             self.load_data()

         X = self.data[self.feature_names].to_numpy()
         return np.asarray(X)

    # Get Target
    def get_target(self):
        
         if self.data is None:
             self.load_data()

         y = self.data["target"].to_numpy()
         return np.asarray(y)