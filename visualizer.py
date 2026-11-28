import matplotlib.pyplot as plt

class IrisVisualizer:

    def __init__(self, data):
        self.data = data

    #Plot_histogram
    def plot_histogram(self):

        self.data["sepal length (cm)"].hist(bins=15)

        plt.title("Distribution of Sepal Length")
        plt.xlabel("Sepal Length (cm)")
        plt.ylabel("Frequency")
        plt.show()

    #plot Scatter polt
    def plot_scatter(self):

        species = self.data["species"].unique()

        for flower in species:
            subset = self.data[self.data["species"] == flower]

            plt.scatter(
                subset["petal length (cm)"],
                subset["petal width (cm)"],
                label=flower
            )

        plt.title("Petal Length vs Petal Width")
        plt.xlabel("Petal Length (cm)")
        plt.ylabel("Petal Width (cm)")
        plt.legend()
        plt.show()
