import flet as ft

GOLD = "#d4c5a0"
GOLD_DIM = "#a09880"
DARK_BG = "#000000"
BTN_BG = "#1a1a1a"


class TimerView:
    def __init__(self):
        self._built = False
        self.display = ft.Text(
            value="00:00:00",
            size=72,
            color=GOLD,
            font_family="Courier New",
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER,
        )
        self.total_label = ft.Text(
            value="",
            size=16,
            color=GOLD_DIM,
            font_family="Georgia",
            text_align=ft.TextAlign.CENTER,
        )
        self.hour_field = ft.TextField(
            value="0",
            width=80,
            height=60,
            text_align=ft.TextAlign.CENTER,
            text_style=ft.TextStyle(size=28, color=GOLD),
            keyboard_type=ft.KeyboardType.NUMBER,
            border_color=GOLD,
            focused_border_color=GOLD,
            cursor_color=GOLD,
            bgcolor=DARK_BG,
            border_radius=10,
            label="H",
            label_style=ft.TextStyle(color=GOLD_DIM),
        )
        self.min_field = ft.TextField(
            value="5",
            width=80,
            height=60,
            text_align=ft.TextAlign.CENTER,
            text_style=ft.TextStyle(size=28, color=GOLD),
            keyboard_type=ft.KeyboardType.NUMBER,
            border_color=GOLD,
            focused_border_color=GOLD,
            cursor_color=GOLD,
            bgcolor=DARK_BG,
            border_radius=10,
            label="M",
            label_style=ft.TextStyle(color=GOLD_DIM),
        )
        self.sec_field = ft.TextField(
            value="0",
            width=80,
            height=60,
            text_align=ft.TextAlign.CENTER,
            text_style=ft.TextStyle(size=28, color=GOLD),
            keyboard_type=ft.KeyboardType.NUMBER,
            border_color=GOLD,
            focused_border_color=GOLD,
            cursor_color=GOLD,
            bgcolor=DARK_BG,
            border_radius=10,
            label="S",
            label_style=ft.TextStyle(color=GOLD_DIM),
        )
        self.btn_stop = self._make_btn(ft.Icons.STOP, "Stop")
        self.btn_play = self._make_btn(ft.Icons.PLAY_ARROW, "Play")
        self.btn_reset = self._make_btn(ft.Icons.REFRESH, "Reset")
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
                ft.Image(
                    src="assets/Hourglass.png",
                    width=160,
                    height=160,
                    fit=ft.BoxFit.CONTAIN,
                ),
                ft.Container(height=20),
                self.display,
                self.total_label,
                ft.Container(height=13),
                ft.Row(
                    controls=[self.hour_field, self.min_field, self.sec_field],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=15,
                ),
                ft.Container(expand=True),
                ft.Row(
                    controls=[self.btn_stop, self.btn_play, self.btn_reset],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.START,
            expand=True,
        )
        self._built = True
        return self._container
