# sea_level_predictor.py

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    data = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(data["Year"], data["CSIRO Adjusted Sea Level"])

    # First line of best fit (all data)
    slope, intercept, *_ = linregress(data["Year"], data["CSIRO Adjusted Sea Level"])
    years_all = range(int(data["Year"].min()), 2051)
    line_all = [slope * year + intercept for year in years_all]
    plt.plot(years_all, line_all, color="red")

    # Second line of best fit (from year 2000)
    recent_data = data[data["Year"] >= 2000]
    slope_recent, intercept_recent, *_ = linregress(
        recent_data["Year"], recent_data["CSIRO Adjusted Sea Level"]
    )
    years_recent = range(2000, 2051)
    line_recent = [slope_recent * year + intercept_recent for year in years_recent]
    plt.plot(years_recent, line_recent, color="green")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend(["Best fit all data", "Best fit since 2000"])

    # Save plot and return
    plt.savefig("sea_level_plot.png")
    plt.show()
    return plt

# Only call the function if this file is run directly
if __name__ == "__main__":
    draw_plot()
