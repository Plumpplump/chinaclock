import asyncio
import flet as ft

from model.clock_model import ClockModel
from view.clock_view import ClockView


class ClockController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.model = ClockModel()
        self.view = ClockView()
        self.page.add(self.view.canvas)

    async def start(self):
        while True:
            self.model.update()
            self.view.update_clock(self.model)
            await asyncio.sleep(0.2)
