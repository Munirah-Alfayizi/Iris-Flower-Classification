from sklearn.metrics import accuracy_score

class IrisModelEvaluator:

    def __init__(self, model, X_test, y_test, target_names):
        self.model = model
        self.X_test = X_test
        self.y_test = y_test
        self.target_names = list(target_names)
        self.predictions = None
        self.accuracy = None

    # Evaluate Model
    def evaluate_model(self):

        self.predictions = self.model.predict(self.X_test)

        self.accuracy = accuracy_score(
            self.y_test,
            self.predictions
        )

        print(f"\nModel Accuracy: {self.accuracy * 100:.2f}%")

        return self.accuracy

    # Predict Flower Species
    def predict_species(self, sepal_length, sepal_width,
                        petal_length, petal_width):

        features = [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]]

        prediction = self.model.predict(features)[0]

        if isinstance(prediction, str):
            return prediction.capitalize()

        return str(self.target_names[int(prediction)]).capitalize()
