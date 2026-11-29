from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


class IrisModelTrainer:

    def train_model(self, X, y):

        # Split the dataset into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        # Create the Decision Tree model
        model = DecisionTreeClassifier(random_state=42)

        # Train the model
        model.fit(X_train, y_train)

        # Return the trained model and testing data
        return model, X_test, y_test