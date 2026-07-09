import asyncio
import flet as ft

from model.stopwatch_model import StopwatchModel
from view.stopwatch_view import StopwatchView


class StopwatchController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.active = True
        self.model = StopwatchModel()
        self.view = StopwatchView()

        self.view.btn_stop.on_click = self._on_stop
        self.view.btn_play.on_click = self._on_play
        self.view.btn_reset.on_click = self._on_reset
        self.view.btn_lap.on_click = self._on_lap

    def _on_stop(self, e):
        self.model.stop()
        self._update_display()

    def _on_play(self, e):
        self.model.start()
        self._update_display()

    def _on_reset(self, e):
        self.model.reset()
        self._update_display()
        self.view.update_laps([])
        self.page.update()

    def _on_lap(self, e):
        if self.model.is_running:
            self.model.lap()
            self.view.update_laps(self.model.laps)
            self.page.update()

    def _update_display(self):
        self.view.display.value = self.model.display
        self.page.update()

    async def start(self):
        while True:
            if self.model.is_running:
                self.model.tick()
                if self.active:
                    self._update_display()
                await asyncio.sleep(0.05)
            else:
                await asyncio.sleep(0.5)
