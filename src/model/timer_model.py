class TimerModel:
    def __init__(self):
        self.total_seconds = 0
        self.remaining_seconds = 0
        self.is_running = False
        self.is_finished = False

    def start(self, hours: int, minutes: int, seconds: int):
        self.total_seconds = hours * 3600 + minutes * 60 + seconds
        self.remaining_seconds = self.total_seconds
        self.is_running = True
        self.is_finished = False

    def pause(self):
        self.is_running = False

    def resume(self):
        if self.remaining_seconds > 0:
            self.is_running = True

    def reset(self):
        self.total_seconds = 0
        self.remaining_seconds = 0
        self.is_running = False
        self.is_finished = False

    def tick(self) -> bool:
        if not self.is_running or self.remaining_seconds <= 0:
            return False
        self.remaining_seconds -= 1
        if self.remaining_seconds <= 0:
            self.remaining_seconds = 0
            self.is_running = False
            self.is_finished = True
        return True

    @property
    def display(self) -> str:
        h = self.remaining_seconds // 3600
        m = (self.remaining_seconds % 3600) // 60
        s = self.remaining_seconds % 60
        return f"{h:02d}:{m:02d}:{s:02d}"

    @property
    def total_display(self) -> str:
        h = self.total_seconds // 3600
        m = (self.total_seconds % 3600) // 60
        s = self.total_seconds % 60
        return f"Total {h:02d}:{m:02d}:{s:02d}"
