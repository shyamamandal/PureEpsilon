# PureEpsilon/utils.py

import matplotlib.pyplot as plt

def plot_bar(data_dict, title="", xlabel="hkl", ylabel="Value", color="skyblue"):
    """
    Create a simple bar plot from a dictionary of hkl → value.

    Args:
        data_dict (dict): {hkl: value}
        title (str): Plot title
        xlabel (str)
        ylabel (str)
        color (str)
    """
    hkls = list(data_dict.keys())
    values = list(data_dict.values())

    plt.figure(figsize=(8,5))
    plt.bar(hkls, values, color=color)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def compare_predicted_vs_dft(dft_dict, predicted_dict, title="Predicted vs DFT"):
    """
    Scatter plot comparing predicted vs DFT values.

    Args:
        dft_dict (dict): {hkl: value} from DFT
        predicted_dict (dict): {hkl: value} predicted
        title (str)
    """
    hkls = list(dft_dict.keys())
    dft_values = [dft_dict[h] for h in hkls if h in predicted_dict]
    pred_values = [predicted_dict[h] for h in hkls if h in predicted_dict]

    plt.figure(figsize=(6,6))
    plt.scatter(dft_values, pred_values, color='orange')
    plt.plot([min(dft_values), max(dft_values)],
             [min(dft_values), max(dft_values)],
             'k--', label="y=x")
    plt.xlabel("DFT Values")
    plt.ylabel("Predicted Values")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()


def normalize_dict(data_dict):
    """
    Normalize the values of a dictionary to 0-1.

    Args:
        data_dict (dict): {key: value}

    Returns:
        dict: {key: normalized_value}
    """
    values = list(data_dict.values())
    min_val, max_val = min(values), max(values)
    if max_val == min_val:
        return {k: 0.0 for k in data_dict}
    return {k: (v - min_val)/(max_val - min_val) for k,v in data_dict.items()}
