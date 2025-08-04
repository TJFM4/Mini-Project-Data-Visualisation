import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv("fcc-forum-pageviews.csv")
df.set_index("date", inplace=True)
df.columns.values[0] = "site visits"

# Clean data
df = df[
    (df["site visits"] >= df["site visits"].quantile(0.025))
    & (df["site visits"] < df["site visits"].quantile(0.975))
]


def draw_line_plot():
    # Draw line plot
    fig = plt.figure(figsize=(12, 6))
    plt.plot(df.index, df["site visits"])
    plt.xlabel("Date")
    plt.xticks(ticks=df.index[::240])
    plt.ylabel("Page Views")
    plt.title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    plt.show()

    # Save image and return fig (don't change this part)
    fig.savefig("line_plot.png")
    return fig


def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    df_bar.index = pd.to_datetime(df_bar.index)
    df_bar["month"] = df_bar.index.month_name()
    df_bar["year"] = df_bar.index.year
    df_bar.set_index("year", inplace=True)
    df_bar = (df_bar.groupby(["year", "month"]).mean()).reset_index()
    print(df_bar)

    # Draw bar plot
    order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]
    plot = sns.catplot(
        data=df_bar,
        x="year",
        y="site visits",
        hue="month",
        hue_order=order,
        kind="bar",
        height=10,
        aspect=0.8,
    )
    plot.set_axis_labels("Years", "Average Page Views")
    plot.fig.suptitle("freeCodeCamp Average Monthly Page Views 5/2016-12/2019")
    plt.show()

    # Save image and return fig (don't change this part)
    plot.savefig("bar_plot.png")
    return plot


draw_bar_plot()


def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box["date"] = pd.to_datetime(df_box["date"])
    df_box["year"] = [d.year for d in df_box["date"]]
    df_box["month"] = [d.strftime("%B") for d in df_box["date"]]

    # Draw box plots (using Seaborn)
    fig = plt.figure(figsize=[36, 12])

    plt.subplot(1, 2, 1)
    sns.boxplot(data=df_box, x="year", y="site visits")
    plt.title("Year-wise Box Plot (Trend)", fontsize=20)
    plt.xlabel("Month", fontsize=16)
    plt.ylabel("Site Visits", fontsize=16)
    plt.xticks(fontsize=10)

    plt.subplot(1, 2, 2)
    order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]
    sns.boxplot(data=df_box, x="month", y="site visits", order=order)
    plt.xlabel("")
    plt.title("Month-wise Box Plot (Seasonality)", fontsize=20)
    plt.xlabel("Month", fontsize=16)
    plt.ylabel("Site Visits", fontsize=16)
    plt.xticks(fontsize=10)

    # Save image and return fig (don't change this part)
    fig.savefig("box_plot.png")
    return fig
