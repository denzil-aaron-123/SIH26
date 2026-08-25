import matplotlib.pyplot as plt


def plot_signal(
    raw,
    filtered,
    title="CSI Amplitude"
):

    plt.figure(figsize=(12, 5))

    plt.plot(
        raw,
        label="Raw"
    )

    plt.plot(
        filtered,
        label="Filtered"
    )

    plt.xlabel("Time")
    plt.ylabel("Amplitude")

    plt.title(title)

    plt.legend()

    plt.show()