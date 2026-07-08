import asyncio
import flet as ft

from model.clock_model import ClockModel
from view.clock_view import ClockView


class ClockController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.active = True
        self.model = ClockModel()
        self.view = ClockView()

    async def start(self):
        while True:
            try:
                self.model.update()
                self.view.update_clock(self.model)
                if self.active:
                    self.page.update()
            except Exception:
                pass
            await asyncio.sleep(0.2)
