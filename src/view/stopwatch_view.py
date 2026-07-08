import flet as ft

GOLD = "#d4c5a0"
GOLD_DIM = "#a09880"
DARK_BG = "#000000"
BTN_BG = "#1a1a1a"


class StopwatchView:
    def __init__(self):
        self._built = False
        self.display = ft.Text(
            value="00:00.00",
            size=72,
            color=GOLD,
            font_family="Courier New",
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER,
        )
        self.btn_stop = self._make_btn(ft.Icons.STOP, "Stop")
        self.btn_play = self._make_btn(ft.Icons.PLAY_ARROW, "Play")
        self.btn_reset = self._make_btn(ft.Icons.REFRESH, "Reset")
        self.btn_lap = self._make_btn(ft.Icons.FLAG, "Lap")
        self.lap_list = ft.ListView(
            expand=True,
            spacing=2,
            height=200,
        )
        self._container = None

    def _make_btn(self, icon, tooltip):
        return ft.IconButton(
            icon=icon,
            icon_color=GOLD,
            icon_size=32,
            tooltip=tooltip,
            bgcolor=BTN_BG,
            width=56,
            height=56,
        )

    def build(self):
        if self._built:
            return self._container

        self._container = ft.Column(
            controls=[
                ft.Container(height=30),
                ft.Text("\u23F1", size=60, text_align=ft.TextAlign.CENTER),
                ft.Container(height=20),
                self.display,
                ft.Container(height=67),
                ft.Row(
                    controls=[self.btn_stop, self.btn_play, self.btn_reset],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                ),
                ft.Container(height=10),
                ft.Row(
                    controls=[self.btn_lap],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Container(height=10),
                self.lap_list,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.START,
            expand=True,
        )
        self._built = True
        return self._container

    def update_laps(self, laps):
        self.lap_list.controls.clear()
        for i, lap_ms in enumerate(reversed(laps), 1):
            num = len(laps) - i + 1
            self.lap_list.controls.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(f"Lap {num}", color=GOLD_DIM, size=14),
                            ft.Text(
                                f"{laps[num - 1] // 60000:02d}:{(laps[num - 1] % 60000) // 1000:02d}.{(laps[num - 1] % 1000) // 10:02d}",
                                color=GOLD,
                                size=14,
                                font_family="Courier New",
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    padding=ft.Padding(left=40, top=4, right=40, bottom=4),
                    bgcolor=BTN_BG,
                    border_radius=8,
                )
            )
