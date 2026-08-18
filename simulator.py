import random


class AntennaSimulator:
    """
    Simulates RSSI measurements from three antennas.

    RSSI is measured in dBm.
    Values closer to 0 represent a stronger signal.
    """

    def __init__(self):
        self.antenna_names = [
            "Antenna 1",
            "Antenna 2",
            "Antenna 3"
        ]

        # Initial simulated RSSI values
        self.rssi = {
            "Antenna 1": -60.0,
            "Antenna 2": -50.0,
            "Antenna 3": -70.0
        }

    def update(self):
        """
        Generate a new RSSI value for each antenna.

        Returns:
            dict: antenna name -> RSSI value
        """

        for antenna in self.antenna_names:

            # Small random signal variation
            change = random.uniform(-3.0, 3.0)

            self.rssi[antenna] += change

            # Keep RSSI inside a realistic simulation range
            self.rssi[antenna] = max(
                -90.0,
                min(-30.0, self.rssi[antenna])
            )

        return self.get_values()

    def get_values(self):
        """
        Return the current RSSI values.
        """

        return self.rssi.copy()

    def get_best_antenna(self):
        """
        Select the antenna with the strongest RSSI.

        Example:
            -40 dBm is stronger than -65 dBm.

        Returns:
            tuple: (antenna name, RSSI value)
        """

        best_antenna = max(
            self.rssi,
            key=self.rssi.get
        )

        return (
            best_antenna,
            self.rssi[best_antenna]
        )

    def reset(self):
        """
        Reset all antennas to their initial values.
        """

        self.rssi = {
            "Antenna 1": -60.0,
            "Antenna 2": -50.0,
            "Antenna 3": -70.0
        }