from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class LiveGraph:
    """
    Displays live RSSI values for the three simulated antennas.
    """

    def __init__(self, parent):
        self.parent = parent

        # Create Matplotlib figure
        self.figure = Figure(
            figsize=(8, 3.5),
            dpi=100
        )

        self.ax = self.figure.add_subplot(111)

        # Embed Matplotlib inside Tkinter/CustomTkinter
        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=parent
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Data history
        self.time_data = []
        self.antenna1_data = []
        self.antenna2_data = []
        self.antenna3_data = []

        self.max_points = 30

        self._configure_graph()

    def _configure_graph(self):
        """
        Configure the initial graph appearance.
        """

        self.ax.set_title(
            "Live RSSI Signal Strength",
            fontsize=13,
            fontweight="bold"
        )

        self.ax.set_xlabel("Measurement")
        self.ax.set_ylabel("RSSI (dBm)")

        self.ax.set_ylim(-90, -30)

        self.ax.grid(
            True,
            alpha=0.3
        )

        self.figure.tight_layout()

    def update(self, counter, rssi_values):
        """
        Add new RSSI measurements to the graph.

        Args:
            counter (int): Measurement number.
            rssi_values (dict): RSSI values from simulator.
        """

        self.time_data.append(counter)

        self.antenna1_data.append(
            rssi_values["Antenna 1"]
        )

        self.antenna2_data.append(
            rssi_values["Antenna 2"]
        )

        self.antenna3_data.append(
            rssi_values["Antenna 3"]
        )

        # Keep only the latest measurements
        if len(self.time_data) > self.max_points:

            self.time_data.pop(0)
            self.antenna1_data.pop(0)
            self.antenna2_data.pop(0)
            self.antenna3_data.pop(0)

        self._redraw()

    def _redraw(self):
        """
        Redraw the graph using the latest measurements.
        """

        self.ax.clear()

        self.ax.plot(
            self.time_data,
            self.antenna1_data,
            label="Antenna 1",
            linewidth=2
        )

        self.ax.plot(
            self.time_data,
            self.antenna2_data,
            label="Antenna 2",
            linewidth=2
        )

        self.ax.plot(
            self.time_data,
            self.antenna3_data,
            label="Antenna 3",
            linewidth=2
        )

        self.ax.set_title(
            "Live RSSI Signal Strength",
            fontsize=13,
            fontweight="bold"
        )

        self.ax.set_xlabel("Measurement")
        self.ax.set_ylabel("RSSI (dBm)")

        self.ax.set_ylim(-90, -30)

        self.ax.grid(
            True,
            alpha=0.3
        )

        self.ax.legend(
            loc="upper right"
        )

        self.figure.tight_layout()

        self.canvas.draw_idle()

    def reset(self):
        """
        Clear all graph data.
        """

        self.time_data.clear()
        self.antenna1_data.clear()
        self.antenna2_data.clear()
        self.antenna3_data.clear()

        self.ax.clear()

        self._configure_graph()

        self.canvas.draw_idle()