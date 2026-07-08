import asyncio
import flet as ft

from model.timer_model import TimerModel
from view.timer_view import TimerView


class TimerController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.active = True
        self.model = TimerModel()
        self.view = TimerView()

        self.view.btn_stop.on_click = self._on_stop
        self.view.btn_play.on_click = self._on_play
        self.view.btn_reset.on_click = self._on_reset

    def _on_stop(self, e):
        self.model.pause()
        self._update_display()

    def _on_play(self, e):
        if self.model.is_finished or self.model.total_seconds == 0:
            h = int(self.view.hour_field.value or "0")
            m = int(self.view.min_field.value or "0")
            s = int(self.view.sec_field.value or "0")
            if h + m + s > 0:
                self.model.start(h, m, s)
        else:
            self.model.resume()
        self._update_display()

    def _on_reset(self, e):
        self.model.reset()
        self._update_display()

    def _update_display(self):
        self.view.display.value = self.model.display
        if self.model.total_seconds > 0:
            self.view.total_label.value = self.model.total_display
        else:
            self.view.total_label.value = ""

        if self.model.is_finished:
            self.view.display.color = "#ff4444"
        else:
            self.view.display.color = "#d4c5a0"
        self.page.update()

    async def start(self):
        while True:
            if self.model.is_running:
                self.model.tick()
                if self.active:
                    self._update_display()
            await asyncio.sleep(1)
