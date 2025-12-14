import matplotlib.pyplot as plt
import pandas as pd

# wykres słupkowy top 10
def plot_bar_top10(data, title="", xlabel="", ylabel="", color="skyblue", fontsize=12):
    names, values = zip(*data)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(names, values, color=color)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.tick_params(axis='x', rotation=45)
    return fig

# wykres liniowy
def plot_line(data, title="", xlabel="", ylabel="", color="orange", fontsize=12):
    x, y = zip(*data)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x, y, marker='o', color=color)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.grid(True, alpha=0.3)
    return fig

# wykres punktowy 
def plot_scatter(df, title="", xlabel="", ylabel="", color="dodgerblue", fontsize=12):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df.iloc[:, 0], df.iloc[:, 1], color=color)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.grid(True, alpha=0.3)
    return fig

# wykres area (stacked area chart) dla trendów gatunkowych
def plot_area(df, title="", xlabel="", ylabel="", fontsize=12):
    fig, ax = plt.subplots(figsize=(12, 6))
    df.plot.area(ax=ax)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.legend(loc='upper left', fontsize=fontsize-2)
    return fig
