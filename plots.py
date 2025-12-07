import matplotlib.pyplot as plt

def plot_bar_top10(data, title="Top", xlabel="", ylabel="", color='skyblue', fontsize=10):
    labels, values = zip(*[(name, round(val,1)) for name, val in data])
    
    fig, ax = plt.subplots(figsize=(12,6))
    ax.bar(labels, values, color=color)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=fontsize-1)
    ax.tick_params(axis='y', labelsize=fontsize-1)
    plt.tight_layout()
    return fig

def plot_line(data, title="Liczba premier w czasie", xlabel="Rok", ylabel="Liczba seriali", color='orange', fontsize=10):
    years, counts = zip(*data)
    fig, ax = plt.subplots(figsize=(12,6))
    ax.plot(years, counts, marker='o', color=color)
    ax.set_title(title, fontsize=fontsize+2)
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    plt.xticks(rotation=45, fontsize=fontsize-1)
    plt.yticks(fontsize=fontsize-1)
    ax.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    return fig
