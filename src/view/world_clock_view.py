import flet as ft

from model.world_clock_model import CITIES_DEFAULT

GOLD = "#d4c5a0"
GOLD_DIM = "#a09880"
DARK_BG = "#000000"
CARD_BG = "#1a1a1a"


class WorldClockView:
    def __init__(self):
        self._built = False
        self._time_texts = {}
        self._container = None
        self._city_column = None
        self._on_remove = None
        self._on_add = None

    def build(self, on_remove=None, on_add=None):
        if self._built:
            return self._container

        self._on_remove = on_remove
        self._on_add = on_add

        self._city_column = ft.ListView(spacing=8, expand=True)

        for city in CITIES_DEFAULT:
            self._add_city_row(city, "--:--:--")

        add_btn = ft.IconButton(
            icon=ft.Icons.ADD,
            icon_color=GOLD,
            icon_size=28,
            tooltip="Add City",
            bgcolor=CARD_BG,
            on_click=self._on_add,
        )

        self._container = ft.Column(
            controls=[
                ft.Container(height=20),
                ft.Row(
                    controls=[
                        ft.Container(expand=True),
                        ft.Text(
                            "World Clock",
                            size=28,
                            color=GOLD,
                            weight=ft.FontWeight.BOLD,
                        ),
                        add_btn,
                        ft.Container(width=10),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(height=10),
                ft.Container(
                    content=self._city_column,
                    expand=True,
                    padding=ft.Padding(left=20, top=0, right=20, bottom=0),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
        self._built = True
        return self._container

    def _add_city_row(self, city, time_str=None):
        time_text = ft.Text(
            time_str or "--:--:--",
            size=22,
            color=GOLD,
            font_family="Courier New",
            weight=ft.FontWeight.BOLD,
        )
        self._time_texts[city["name"]] = time_text

        card = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text(city["flag"], size=24),
                    ft.Column(
                        controls=[
                            ft.Text(
                                city["name"],
                                size=16,
                                color=GOLD,
                                weight=ft.FontWeight.W_500,
                            ),
                            ft.Text(
                                f"UTC{city['offset']:+g}",
                                size=12,
                                color=GOLD_DIM,
                            ),
                        ],
                        spacing=2,
                    ),
                    time_text,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.Padding(left=16, top=12, right=16, bottom=12),
            bgcolor=CARD_BG,
            border_radius=12,
        )

        dismissible = ft.Dismissible(
            key=city["name"],
            dismiss_direction=ft.DismissDirection.END_TO_START,
            background=ft.Container(bgcolor=DARK_BG),
            secondary_background=ft.Container(
                bgcolor=ft.Colors.RED_900,
                content=ft.Row(
                    controls=[ft.Icon(ft.Icons.DELETE, color=ft.Colors.WHITE, size=28)],
                    alignment=ft.MainAxisAlignment.END,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(left=0, top=0, right=20, bottom=0),
                border_radius=12,
            ),
            on_confirm_dismiss=self._on_confirm_delete,
            on_dismiss=self._on_dismiss,
            content=card,
        )

        self._city_column.controls.append(dismissible)

    def _on_confirm_delete(self, e):
        if self._on_remove:
            self._on_remove(e)

    def _on_dismiss(self, e):
        name = e.control.key
        e.control.parent.controls.remove(e.control)
        self._time_texts.pop(name, None)
        e.control.parent.update()

    def rebuild_cities(self, cities):
        self._city_column.controls.clear()
        self._time_texts.clear()
        for city in cities:
            self._add_city_row(city, "--:--:--")

    def update_cities(self, cities, times):
        self._city_column.controls.clear()
        self._time_texts.clear()
        for city in cities:
            time_str = times.get(city["name"])
            self._add_city_row(city, time_str)
