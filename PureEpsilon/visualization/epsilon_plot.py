import matplotlib.pyplot as plt

def scatter_epsilon(data, metal=None, save_path=None):
    labels = list(data.keys())
    values = list(data.values())

    plt.figure()
    plt.scatter(labels, values)

    plt.xlabel("Surface Coordination")
    plt.ylabel("Epsilon (eV)")

    if metal:
        plt.title(f"{metal}: Surface vs Epsilon")

    plt.xticks(rotation=45)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()
