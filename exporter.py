import csv
from datetime import datetime
from pathlib import Path


class DataExporter:
    """
    Exports Smart Antenna measurements to a CSV file.
    """

    def __init__(self):
        self.data_folder = Path("data")
        self.data_folder.mkdir(exist_ok=True)

    def export(self, records):
        """
        Export measurement records to a timestamped CSV file.

        Args:
            records (list): List of measurement dictionaries.

        Returns:
            str: Path of the created CSV file.
        """

        if not records:
            return None

        filename = (
            f"antenna_data_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        filepath = self.data_folder / filename

        fieldnames = [
            "time",
            "antenna_1",
            "antenna_2",
            "antenna_3",
            "selected_antenna",
            "best_rssi",
            "signal_quality"
        ]

        with open(
            filepath,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for record in records:
                writer.writerow(record)

        return str(filepath)