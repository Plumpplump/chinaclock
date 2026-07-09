import asyncio
import flet as ft

from model.world_clock_model import WorldClockModel, ALL_CITIES
from view.world_clock_view import WorldClockView

GOLD = "#d4c5a0"
GOLD_DIM = "#a09880"
DARK_BG = "#000000"
CARD_BG = "#1a1a1a"

STORAGE_KEY = "chinaclock.world_cities"


class WorldClockController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.active = True
        self.model = WorldClockModel()
        self.view = WorldClockView()
        self._confirm_dialog = self._build_confirm_dialog()
        self._add_dialog = self._build_add_dialog()
        self.view.build(on_remove=self._on_remove, on_add=self._on_add)

    async def _load_cities(self):
        try:
            exists = await self.page.shared_preferences.contains_key(STORAGE_KEY)
            if exists:
                saved_names = await self.page.shared_preferences.get(STORAGE_KEY)
                if saved_names:
                    city_lookup = {c["name"]: c for c in ALL_CITIES}
                    self.model.cities = [
                        city_lookup[name] for name in saved_names if name in city_lookup
                    ]
                    self.view.rebuild_cities(self.model.cities)
                    self.page.update()
        except Exception:
            pass

    async def _save_cities(self):
        try:
            city_names = [c["name"] for c in self.model.cities]
            await self.page.shared_preferences.set(STORAGE_KEY, city_names)
        except Exception:
            pass

    def _build_confirm_dialog(self):
        async def on_yes(e):
            self.page.pop_dialog()
            dismissible = self._confirm_dialog.data
            if dismissible:
                await dismissible.confirm_dismiss(True)
                self.model.remove_city(dismissible.key)
                self.view.rebuild_cities(self.model.cities)
                await self._save_cities()
                self.page.update()

        def on_no(e):
            self.page.pop_dialog()
            dismissible = self._confirm_dialog.data
            if dismissible:
                asyncio.create_task(dismissible.confirm_dismiss(False))

        return ft.AlertDialog(
            modal=True,
            title=ft.Text("Remove City", color=GOLD),
            content=ft.Text("Remove this city from your world clock?", color=GOLD_DIM),
            actions=[
                ft.TextButton("Cancel", on_click=on_no),
                ft.TextButton("Remove", on_click=on_yes),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            bgcolor=CARD_BG,
        )

    def _build_add_dialog(self):
        def on_close(e):
            self.page.pop_dialog()

        return ft.AlertDialog(
            modal=True,
            title=ft.Text("Add City", color=GOLD),
            content=ft.Container(
                content=ft.ListView(
                    controls=[],
                    expand=True,
                    height=400,
                    spacing=4,
                ),
                width=350,
            ),
            actions=[
                ft.TextButton("Done", on_click=on_close),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            bgcolor=CARD_BG,
        )

    def _on_remove(self, e):
        self._confirm_dialog.data = e.control
        self.page.show_dialog(self._confirm_dialog)

    def _on_add(self, e):
        available = self.model.get_available_cities()
        city_list = self._add_dialog.content.content.controls
        city_list.clear()

        for city in available:
            def make_on_tap(c=city):
                async def on_tap(e):
                    self.model.add_city(c)
                    self.view.rebuild_cities(self.model.cities)
                    self.page.pop_dialog()
                    await self._save_cities()
                    self.page.update()
                return on_tap

            row = ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Text(city["flag"], size=20),
                        ft.Text(city["name"], size=14, color=GOLD, expand=True),
                        ft.Text(f"UTC{city['offset']:+g}", size=12, color=GOLD_DIM),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(left=12, top=10, right=12, bottom=10),
                border_radius=8,
                on_click=make_on_tap(),
            )
            city_list.append(row)

        self.page.show_dialog(self._add_dialog)

    async def start(self):
        await self._load_cities()
        while True:
            self.model.update()
            self.view.update_cities(self.model.cities, self.model.times)
            if self.active:
                self.page.update()
            await asyncio.sleep(1)
