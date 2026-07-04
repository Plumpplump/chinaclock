from datetime import datetime


class ClockModel:
    def __init__(self):
        self.hours = 0
        self.minutes = 0
        self.seconds = 0
        self.milliseconds = 0
        self.hour_angle = 0.0
        self.minute_angle = 0.0
        self.second_angle = 0.0
        self.time_str = "00:00:00"
        self.date_str = ""
        self._last_date_key = None
        self._weekday = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        self._month = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ]

    def update(self):
        now = datetime.now()
        self.hours = now.hour
        self.minutes = now.minute
        self.seconds = now.second
        self.milliseconds = now.microsecond // 1000

        sd = self.seconds + self.milliseconds / 1000
        md = self.minutes + sd / 60
        hd = (self.hours % 12) + md / 60

        self.second_angle = sd * 6
        self.minute_angle = md * 6
        self.hour_angle = hd * 30

        self.time_str = f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

        date_key = (now.year, now.month, now.day)
        if date_key != self._last_date_key:
            self._last_date_key = date_key
            self.date_str = (
                f"{self._weekday[now.weekday()]}, "
                f"{now.day} {self._month[now.month - 1]} {now.year}"
            )
