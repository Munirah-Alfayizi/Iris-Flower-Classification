import tkinter as tk
from data_manager import IrisDataManager
from visualizer import IrisVisualizer
from model_trainer import IrisModelTrainer
from model_evaluator import IrisModelEvaluator
from gui import IrisGUI


class IrisApp:

    def __init__(self):
        self.data_manager = IrisDataManager()
        self.visualizer = None
        self.trainer = IrisModelTrainer()
        self.evaluator = None
        self.model = None
        self.X_test = None
        self.y_test = None

    def run(self):
        data = self.data_manager.load_data()
        self.data_manager.explore_data()

        self.visualizer = IrisVisualizer(data)
        self.visualizer.plot_histogram()
        self.visualizer.plot_scatter()

        X = self.data_manager.get_features()
        y = self.data_manager.get_target()
        self.model, self.X_test, self.y_test = self.trainer.train_model(X, y)

        self.evaluator = IrisModelEvaluator(
            model=self.model,
            X_test=self.X_test,
            y_test=self.y_test,
            target_names=self.data_manager.target_names
        )
        self.evaluator.evaluate_model()

        root = tk.Tk()
        IrisGUI(root, self.evaluator.predict_species)
        root.mainloop()


if __name__ == "__main__":
    app = IrisApp()
    app.run()
