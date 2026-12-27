# L inear s o l v e r
def my_linfit(x, y):
    """
    Fits a linear model y = ax + b to data points (x, y)
    using the derived formulas for least squares.
    """
    N = len(x)
    if N < 2:
        return 0, 0  # Not enough points for a line

    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_x_sq = np.sum(x ** 2)
    sum_xy = np.sum(x * y)

    denominator = N * sum_x_sq - sum_x ** 2
    if denominator == 0:
        return 0, sum_y / N if N > 0 else 0  # Handle vertical line case or single point

    a = (N * sum_xy - sum_x * sum_y) / denominator
    b = (sum_y - a * sum_x) / N

    return a, b


# Main
if __name__ == '__main__':
    import matplotlib.pyplot as plt
    import numpy as np

    print("Click with the left mouse button to add points.")
    print("Click with the right mouse button to stop and plot.")

    points = []

    fig, ax = plt.subplots()
    ax.set_title("Click to add points and fit a line")


    # Event handler for mouse clicks
    def on_click(event):
        if event.button == 1:  # Left click
            points.append((event.xdata, event.ydata))
            ax.plot(event.xdata, event.ydata, 'kx')
            fig.canvas.draw()
        elif event.button == 3:  # Right click
            plt.disconnect(cid)
            if len(points) > 1:
                x_data = np.array([p[0] for p in points])
                y_data = np.array([p[1] for p in points])

                a, b = my_linfit(x_data, y_data)

                # Plot the fitted line
                x_fit = np.array([min(x_data), max(x_data)])
                y_fit = a * x_fit + b
                ax.plot(x_fit, y_fit, 'r-')

                ax.set_title(f"My fit: a={a:.4f} and b={b:.4f}")
                print(f"My fit: a={a:.4f} and b={b:.4f}")
                fig.canvas.draw()
            else:
                print("Not enough points to fit a line.")


    cid = fig.canvas.mpl_connect('button_press_event', on_click)

    plt.show()