from data_manager import IrisDataManager
from visualizer import IrisVisualizer

#Load Iris dataset
manager = IrisDataManager()
data = manager.load_data()

#Create visualizer object
visualizer = IrisVisualizer(data)

#Display Histogram
visualizer.plot_histogram()

#Display Scatter Plot
visualizer.plot_scatter()
