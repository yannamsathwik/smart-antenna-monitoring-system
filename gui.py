import tkinter as tk
from tkinter import messagebox
import random
import time

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class SmartAntennaGUI:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Smart Antenna Monitoring System")
        self.window.geometry("1100x750")
        self.window.configure(bg="#101820")

        self.running = False
        self.start_time = None

        # RSSI values
        self.rssi = [-60.0, -55.0, -65.0]

        # Graph data
        self.times = []
        self.rssi_history = [[], [], []]

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        title = tk.Label(
            self.window,
            text="SMART ANTENNA MONITORING SYSTEM",
            font=("Arial", 24, "bold"),
            fg="#00FFFF",
            bg="#101820"
        )
        title.pack(pady=(15, 2))

        subtitle = tk.Label(
            self.window,
            text="Intelligent RSSI-Based Antenna Selection",
            font=("Arial", 11),
            fg="white",
            bg="#101820"
        )
        subtitle.pack()

        # -------------------------------------------------
        # STATUS AREA
        # -------------------------------------------------

        status_frame = tk.Frame(
            self.window,
            bg="#1B2733",
            bd=1,
            relief="solid"
        )
        status_frame.pack(fill="x", padx=30, pady=15)

        # Time
        time_box = tk.Frame(status_frame, bg="#1B2733")
        time_box.pack(side="left", expand=True, padx=10, pady=10)

        tk.Label(
            time_box,
            text="TIME",
            font=("Arial", 10, "bold"),
            fg="#AAAAAA",
            bg="#1B2733"
        ).pack()

        self.time_label = tk.Label(
            time_box,
            text="--:--:--",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#1B2733"
        )
        self.time_label.pack()

        # Status
        status_box = tk.Frame(status_frame, bg="#1B2733")
        status_box.pack(side="left", expand=True, padx=10, pady=10)

        tk.Label(
            status_box,
            text="STATUS",
            font=("Arial", 10, "bold"),
            fg="#AAAAAA",
            bg="#1B2733"
        ).pack()

        self.status_label = tk.Label(
            status_box,
            text="READY",
            font=("Arial", 14, "bold"),
            fg="#00FF88",
            bg="#1B2733"
        )
        self.status_label.pack()

        # Selected antenna
        selected_box = tk.Frame(status_frame, bg="#1B2733")
        selected_box.pack(side="left", expand=True, padx=10, pady=10)

        tk.Label(
            selected_box,
            text="SELECTED",
            font=("Arial", 10, "bold"),
            fg="#AAAAAA",
            bg="#1B2733"
        ).pack()

        self.selected_label = tk.Label(
            selected_box,
            text="--",
            font=("Arial", 14, "bold"),
            fg="#00FFFF",
            bg="#1B2733"
        )
        self.selected_label.pack()

        # Best RSSI
        best_box = tk.Frame(status_frame, bg="#1B2733")
        best_box.pack(side="left", expand=True, padx=10, pady=10)

        tk.Label(
            best_box,
            text="BEST RSSI",
            font=("Arial", 10, "bold"),
            fg="#AAAAAA",
            bg="#1B2733"
        ).pack()

        self.best_label = tk.Label(
            best_box,
            text="-- dBm",
            font=("Arial", 14, "bold"),
            fg="#00FF88",
            bg="#1B2733"
        )
        self.best_label.pack()

        # Signal quality
        quality_frame = tk.Frame(
            self.window,
            bg="#101820"
        )
        quality_frame.pack()

        tk.Label(
            quality_frame,
            text="SIGNAL QUALITY: ",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#101820"
        ).pack(side="left")

        self.quality_label = tk.Label(
            quality_frame,
            text="--",
            font=("Arial", 12, "bold"),
            fg="#00FFFF",
            bg="#101820"
        )
        self.quality_label.pack(side="left")

        # -------------------------------------------------
        # ANTENNA DISPLAY
        # -------------------------------------------------

        antenna_frame = tk.Frame(
            self.window,
            bg="#101820"
        )
        antenna_frame.pack(fill="x", padx=50, pady=10)

        self.bars = []
        self.value_labels = []

        for i in range(3):

            row = tk.Frame(
                antenna_frame,
                bg="#101820"
            )
            row.pack(fill="x", pady=5)

            tk.Label(
                row,
                text=f"Antenna {i + 1}",
                width=12,
                anchor="w",
                font=("Arial", 11, "bold"),
                fg="white",
                bg="#101820"
            ).pack(side="left")

            bar = tk.Canvas(
                row,
                height=22,
                bg="#263746",
                highlightthickness=0
            )
            bar.pack(side="left", fill="x", expand=True, padx=10)

            self.bars.append(bar)

            value = tk.Label(
                row,
                text="-- dBm",
                width=10,
                font=("Arial", 11, "bold"),
                fg="#00FFFF",
                bg="#101820"
            )
            value.pack(side="right")

            self.value_labels.append(value)

        # -------------------------------------------------
        # GRAPH + LOG
        # -------------------------------------------------

        lower_frame = tk.Frame(
            self.window,
            bg="#101820"
        )
        lower_frame.pack(fill="both", expand=True, padx=30, pady=5)

        # Graph
        graph_frame = tk.Frame(
            lower_frame,
            bg="#101820"
        )
        graph_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            graph_frame,
            text="LIVE RSSI GRAPH",
            font=("Arial", 12, "bold"),
            fg="#00FFFF",
            bg="#101820"
        ).pack()

        self.figure = Figure(
            figsize=(6, 3),
            dpi=90
        )

        self.ax = self.figure.add_subplot(111)

        self.ax.set_title("Live RSSI Graph")
        self.ax.set_xlabel("Time")
        self.ax.set_ylabel("RSSI (dBm)")
        self.ax.set_ylim(-100, -20)
        self.ax.grid(True)

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=graph_frame
        )

        self.canvas.draw()
        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        # Activity log
        log_frame = tk.Frame(
            lower_frame,
            bg="#101820"
        )
        log_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(15, 0)
        )

        tk.Label(
            log_frame,
            text="ACTIVITY LOG",
            font=("Arial", 12, "bold"),
            fg="#00FFFF",
            bg="#101820"
        ).pack()

        self.log = tk.Text(
            log_frame,
            height=10,
            bg="#1B2733",
            fg="white",
            insertbackground="white",
            font=("Consolas", 9)
        )
        self.log.pack(
            fill="both",
            expand=True
        )

        self.add_log("Application initialized.")
        self.add_log("System ready.")

        # -------------------------------------------------
        # BUTTONS
        # -------------------------------------------------

        button_frame = tk.Frame(
            self.window,
            bg="#101820"
        )
        button_frame.pack(pady=12)

        self.start_button = tk.Button(
            button_frame,
            text="▶ START",
            command=self.start_monitoring,
            font=("Arial", 11, "bold"),
            width=14,
            bg="#087F5B",
            fg="white",
            activebackground="#0AAE7A"
        )
        self.start_button.pack(side="left", padx=5)

        self.stop_button = tk.Button(
            button_frame,
            text="■ STOP",
            command=self.stop_monitoring,
            font=("Arial", 11, "bold"),
            width=14,
            bg="#9B2226",
            fg="white",
            activebackground="#C62828",
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=5)

        export_button = tk.Button(
            button_frame,
            text="💾 EXPORT CSV",
            command=self.export_data,
            font=("Arial", 11, "bold"),
            width=16,
            bg="#28527A",
            fg="white"
        )
        export_button.pack(side="left", padx=5)

        reset_button = tk.Button(
            button_frame,
            text="↻ RESET",
            command=self.reset_system,
            font=("Arial", 11, "bold"),
            width=14,
            bg="#555555",
            fg="white"
        )
        reset_button.pack(side="left", padx=5)

    # -----------------------------------------------------
    # LOG
    # -----------------------------------------------------

    def add_log(self, message):

        current_time = time.strftime("%H:%M:%S")

        self.log.insert(
            "end",
            f"[{current_time}] {message}\n"
        )

        self.log.see("end")

    # -----------------------------------------------------
    # START
    # -----------------------------------------------------

    def start_monitoring(self):

        if self.running:
            return

        self.running = True
        self.start_time = time.time()

        self.status_label.config(
            text="RUNNING",
            fg="#00FF88"
        )

        self.start_button.config(
            state="disabled"
        )

        self.stop_button.config(
            state="normal"
        )

        self.add_log("Monitoring started.")

        self.update_system()

    # -----------------------------------------------------
    # STOP
    # -----------------------------------------------------

    def stop_monitoring(self):

        self.running = False

        self.status_label.config(
            text="STOPPED",
            fg="#FF5555"
        )

        self.start_button.config(
            state="normal"
        )

        self.stop_button.config(
            state="disabled"
        )

        self.add_log("Monitoring stopped.")

    # -----------------------------------------------------
    # UPDATE SYSTEM
    # -----------------------------------------------------

    def update_system(self):

        if not self.running:
            return

        # Generate simulated RSSI values
        for i in range(3):

            change = random.uniform(-4, 4)

            self.rssi[i] += change

            # Keep values realistic
            if self.rssi[i] > -35:
                self.rssi[i] = -35

            if self.rssi[i] < -90:
                self.rssi[i] = -90

        # Find strongest signal
        best_index = self.rssi.index(
            max(self.rssi)
        )

        best_rssi = self.rssi[best_index]

        # Update selected antenna
        self.selected_label.config(
            text=f"Antenna {best_index + 1}"
        )

        self.best_label.config(
            text=f"{best_rssi:.1f} dBm"
        )

        # Signal quality
        if best_rssi >= -50:
            quality = "EXCELLENT"

        elif best_rssi >= -60:
            quality = "GOOD"

        elif best_rssi >= -70:
            quality = "FAIR"

        else:
            quality = "WEAK"

        self.quality_label.config(
            text=quality
        )

        # Update antenna bars
        for i in range(3):

            value = self.rssi[i]

            # Convert RSSI to percentage
            percentage = int(
                ((value + 90) / 55) * 100
            )

            percentage = max(
                0,
                min(100, percentage)
            )

            self.bars[i].delete("all")

            width = self.bars[i].winfo_width()

            if width < 10:
                width = 400

            bar_width = int(
                width * percentage / 100
            )

            self.bars[i].create_rectangle(
                0,
                0,
                bar_width,
                22,
                fill="#00A8E8",
                outline=""
            )

            self.value_labels[i].config(
                text=f"{value:.1f} dBm"
            )

        # Save graph data
        elapsed = time.time() - self.start_time

        self.times.append(elapsed)

        for i in range(3):
            self.rssi_history[i].append(
                self.rssi[i]
            )

        # Keep last 60 points
        if len(self.times) > 60:

            self.times = self.times[-60:]

            for i in range(3):
                self.rssi_history[i] = \
                    self.rssi_history[i][-60:]

        # Update graph
        self.ax.clear()

        self.ax.plot(
            self.times,
            self.rssi_history[0],
            label="Antenna 1"
        )

        self.ax.plot(
            self.times,
            self.rssi_history[1],
            label="Antenna 2"
        )

        self.ax.plot(
            self.times,
            self.rssi_history[2],
            label="Antenna 3"
        )

        self.ax.set_title(
            "Live RSSI Graph"
        )

        self.ax.set_xlabel(
            "Time (seconds)"
        )

        self.ax.set_ylabel(
            "RSSI (dBm)"
        )

        self.ax.set_ylim(
            -100,
            -20
        )

        self.ax.grid(True)

        self.ax.legend(
            loc="upper right"
        )

        self.canvas.draw()

        # Update time
        self.time_label.config(
            text=time.strftime("%H:%M:%S")
        )

        # Log periodically
        if len(self.times) % 5 == 0:

            self.add_log(
                f"Antenna {best_index + 1} selected | "
                f"Best RSSI: {best_rssi:.1f} dBm"
            )

        # Run again after 1 second
        self.window.after(
            1000,
            self.update_system
        )

    # -----------------------------------------------------
    # EXPORT
    # -----------------------------------------------------

    def export_data(self):

        try:

            with open(
                "rssi_data.csv",
                "w"
            ) as file:

                file.write(
                    "Time,Antenna1,Antenna2,Antenna3\n"
                )

                for i in range(
                    len(self.times)
                ):

                    file.write(
                        f"{self.times[i]:.1f},"
                        f"{self.rssi_history[0][i]:.2f},"
                        f"{self.rssi_history[1][i]:.2f},"
                        f"{self.rssi_history[2][i]:.2f}\n"
                    )

            self.add_log(
                "RSSI data exported to rssi_data.csv"
            )

            messagebox.showinfo(
                "Export Complete",
                "RSSI data saved as rssi_data.csv"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # -----------------------------------------------------
    # RESET
    # -----------------------------------------------------

    def reset_system(self):

        self.running = False

        self.rssi = [
            -60.0,
            -55.0,
            -65.0
        ]

        self.times.clear()

        self.rssi_history = [
            [],
            [],
            []
        ]

        self.status_label.config(
            text="READY",
            fg="#00FF88"
        )

        self.selected_label.config(
            text="--"
        )

        self.best_label.config(
            text="-- dBm"
        )

        self.quality_label.config(
            text="--"
        )

        for label in self.value_labels:

            label.config(
                text="-- dBm"
            )

        for bar in self.bars:

            bar.delete("all")

        self.ax.clear()

        self.ax.set_title(
            "Live RSSI Graph"
        )

        self.ax.set_xlabel(
            "Time (seconds)"
        )

        self.ax.set_ylabel(
            "RSSI (dBm)"
        )

        self.ax.set_ylim(
            -100,
            -20
        )

        self.ax.grid(True)

        self.canvas.draw()

        self.start_button.config(
            state="normal"
        )

        self.stop_button.config(
            state="disabled"
        )

        self.add_log(
            "System reset."
        )

    # -----------------------------------------------------
    # RUN
    # -----------------------------------------------------

    def run(self):

        self.window.mainloop()