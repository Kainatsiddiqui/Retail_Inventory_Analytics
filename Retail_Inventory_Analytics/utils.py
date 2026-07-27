import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("Images", exist_ok=True)

# Function to save the plot in a folder
def save_plot(filename):
    plt.tight_layout()
    plt.savefig(
        os.path.join("Images", filename),
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

# Defining the color & font sizes for the charts
PRIMARY = "#4C72B0"
TITLE_SIZE = 15
LABEL_SIZE = 10
TICK_SIZE = 8

# Function to format chart
def format_chart(title, xlabel, ylabel, rotation=0):
    plt.title(title, fontsize=TITLE_SIZE)
    plt.xlabel(xlabel, fontsize=LABEL_SIZE)
    plt.ylabel(ylabel, fontsize=LABEL_SIZE)
    plt.xticks(rotation=rotation, ha="center", fontsize=TICK_SIZE)
    plt.yticks(fontsize=TICK_SIZE)

def add_bar_labels(ax, orientation="vertical", decimals=0):
    if orientation == "vertical":
        for bar in ax.patches:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.{decimals}f}",
                ha="center",
                va="bottom",
                fontsize=6
            )

    elif orientation == "horizontal":
        for bar in ax.patches:
            width = bar.get_width()
            ax.text(
                width,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.{decimals}f}",
                va="center",
                ha="left",
                fontsize=6
            )

# Common Function for barh Plot 
def plot_barh(x, y, title, xlabel, ylabel, filename, rotation=0, decimals=0):
    fig, ax = plt.subplots(figsize=(10,5))
    ax.barh(
        y=x,
        width = y,
        color=PRIMARY,
        edgecolor = 'black',
        linewidth = 1
    )
    format_chart(title, xlabel, ylabel, rotation)
    add_bar_labels(ax, "horizontal", decimals)
    save_plot(filename)

# Common Function for bar Plot 
def plot_bar(x, y, title, xlabel, ylabel, filename, rotation=0, decimals=0):
    fig, ax = plt.subplots(figsize=(10,5))
    ax.bar(
        x=x,
        height = y,
        color=PRIMARY,
        edgecolor = 'black',
        linewidth = 1
    )
    format_chart(title, xlabel, ylabel, rotation)
    add_bar_labels(ax, "vertical", decimals)
    save_plot(filename)

# Common Function for Pivot Plot 
def plot_pivot(df, index, columns, values, title, xlabel, ylabel, filename, rotation=0):
    fig, ax = plt.subplots(figsize=(10,5))
    df_pivot = df.pivot(
        index=index,
        columns=columns,
        values=values
    )
    df_pivot.plot(
        kind="bar",
        ax=ax
    )
    format_chart(title, xlabel, ylabel, rotation)
    save_plot(filename)

# Common Function for Regplot Graph 
def plot_regplot(df, x, y, title, xlabel, ylabel, filename, figsize=(10,5), rotation=0):
    correlation = df[x].corr(df[y])
    print(f"Correlation: {correlation:.2f}")
    plt.figure(figsize=figsize)
    ax = sns.regplot(
        data=df,
        x=x,
        y=y,
        color = PRIMARY,
        scatter_kws={"alpha": 0.2, "s": 8},
        line_kws={"color": "red", "linewidth": 2}    
    )
    format_chart(title, xlabel, ylabel, rotation)
    save_plot(filename)

# Common Function for Histogram
def plot_hist(df, x, title, xlabel, ylabel, filename):
    fig,ax = plt.subplots(figsize=(10,5))
    ax = sns.histplot(
        data=df,
        x=x,
        kde=True,
        color = PRIMARY,
        bins=30
    )
    format_chart(title, xlabel, ylabel)
    save_plot(filename)

# Common Function to read the query and return the Data Frame
def return_df(query, conn):
    df = pd.read_sql(query, conn)
    return df
