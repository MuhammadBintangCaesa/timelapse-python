import tkinter as tk
import time
from datetime import datetime, timedelta

class DigitalTimelapseClock:
    def __init__(self, root, start_str="04:20:00", end_str="19:50:00", speed=10):
        self.root = root
        self.root.title("Timelapse Jam Digital — 10x/15x")
        self.root.configure(bg="#0b0f1a")

        self.start = datetime.strptime(start_str, "%H:%M:%S")
        self.end = datetime.strptime(end_str, "%H:%M:%S")
        self.sim = self.start

       
        self.speed = speed
        self.running = True

        
        self.time_label = tk.Label(
            root,
            text=self.sim.strftime("%H:%M:%S"),
            font=("Times New Roman", 120, "bold"),
            fg="#e6f0ff",
            bg="#0b0f1a"
        )
        self.time_label.pack(padx=20, pady=20)

        self.info_label = tk.Label(
            root,
            text=self._info_text(),
            font=("Courier New", 14),
            fg="#9fb3c8",
            bg="#0b0f1a"
        )
        self.info_label.pack(pady=(0, 10))

        self.help_label = tk.Label(
            root,
            text="SPACE: pause/play   Press Z: 10x   press X: 15x   Q: quit",
            font=("ds_digital" , 12),
            fg="#5f7a96",
            bg="#0b0f1a"
        )
        self.help_label.pack(pady=(0, 10))

     
        root.bind("<space>", self.toggle)
        root.bind("z", lambda e: self.set_speed(10))
        root.bind("x", lambda e: self.set_speed(15))
        root.bind("q", lambda e: root.destroy())
        root.bind("Q", lambda e: root.destroy())

     
        self._last = time.perf_counter()
        self._tick()

    def _info_text(self):
        return f"Range: {self.start.strftime('%H:%M:%S')} → {self.end.strftime('%H:%M:%S')}   Speed: {self.speed}x   Status: {'RUNNING' if self.running else 'PAUSED'}"

    def toggle(self, event=None):
        self.running = not self.running
        self.info_label.config(text=self._info_text())
        
        self._last = time.perf_counter()

    def set_speed(self, s):
        self.speed = s
        self.info_label.config(text=self._info_text())
        self._last = time.perf_counter()

    def _tick(self):
        now = time.perf_counter()
        dt_real = now - self._last
        self._last = now

        if self.running and self.sim < self.end:
            
            dt_sim = dt_real * self.speed
            self.sim += timedelta(seconds=dt_sim)
            if self.sim > self.end:
                self.sim = self.end


        self.time_label.config(text=self.sim.strftime("%H:%M:%S"))


        if self.sim >= self.end and self.running:
            self.running = False
            self.info_label.config(text=self._info_text())

        self.root.after(16, self._tick)


if __name__ == "__main__":
    root = tk.Tk()
    app = DigitalTimelapseClock(root, start_str="04:20:00", end_str="19:50:00", speed=10)
    root.mainloop()


        