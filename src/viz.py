import matplotlib.pyplot as plt

def bar_sorted(series, title="", xlabel="", ylabel="Count", rotation=45, savepath=None):
    """Simple sorted bar chart using matplotlib only."""
    counts = series.value_counts().sort_values(ascending=False)
    ax = counts.plot(kind="bar")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.xticks(rotation=rotation, ha="right")
    plt.tight_layout()
    if savepath:
        plt.savefig(savepath, dpi=200)
    plt.show()

def hist_plot(series, bins=30, title="", xlabel="", ylabel="Frequency", savepath=None):
    fig, ax = plt.subplots()
    ax.hist(series.dropna(), bins=bins)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.tight_layout()
    if savepath:
        plt.savefig(savepath, dpi=200)
    plt.show()

def scatter_xy(x, y, title="", xlabel="", ylabel="", savepath=None):
    fig, ax = plt.subplots()
    ax.scatter(x, y, alpha=0.4)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.tight_layout()
    if savepath:
        plt.savefig(savepath, dpi=200)
    plt.show()
