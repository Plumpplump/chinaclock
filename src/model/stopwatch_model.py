import time


class StopwatchModel:
    def __init__(self):
        self.elapsed_ms = 0
        self.is_running = False
        self._start_time = 0.0
        self._paused_elapsed = 0
        self.laps = []

    def start(self):
        if not self.is_running:
            self._start_time = time.time()
            self._paused_elapsed = self.elapsed_ms
            self.is_running = True

    def stop(self):
        if self.is_running:
            self.elapsed_ms = self._paused_elapsed + int((time.time() - self._start_time) * 1000)
            self.is_running = False

    def reset(self):
        self.elapsed_ms = 0
        self.is_running = False
        self._start_time = 0.0
        self._paused_elapsed = 0
        self.laps = []

    def lap(self):
        if self.is_running:
            current = self._paused_elapsed + int((time.time() - self._start_time) * 1000)
            self.laps.append(current)

    def tick(self):
        if self.is_running:
            self.elapsed_ms = self._paused_elapsed + int((time.time() - self._start_time) * 1000)

    @property
    def display(self) -> str:
        total = self.elapsed_ms
        minutes = total // 60000
        seconds = (total % 60000) // 1000
        centis = (total % 1000) // 10
        return f"{minutes:02d}:{seconds:02d}.{centis:02d}"

    @staticmethod
    def format_lap(ms: int) -> str:
        minutes = ms // 60000
        seconds = (ms % 60000) // 1000
        centis = (ms % 1000) // 10
        return f"{minutes:02d}:{seconds:02d}.{centis:02d}"
