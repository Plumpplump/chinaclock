import math
import flet as ft
import flet.canvas as cv


GOLD = "#d4c5a0"
GOLD_DIM = "#a09880"


class ClockView:
    def __init__(self):
        self.canvas = cv.Canvas(
            expand=True,
            on_resize=self._on_resize,
        )
        self.width = 0.0
        self.height = 0.0
        self._hand_hour = None
        self._hand_minute = None
        self._hand_second = None
        self._text_time = None
        self._text_date = None

    def _on_resize(self, e):
        self.width = e.width
        self.height = e.height
        self._build_shapes()

    def _cx(self):
        return self.width / 2

    def _cy(self):
        return self.height / 2

    def _radius(self):
        return min(self.width, self.height) / 2 * 0.88

    def _polar(self, angle_deg, r):
        angle_rad = math.radians(angle_deg - 90)
        return self._cx() + r * math.cos(angle_rad), self._cy() + r * math.sin(angle_rad)

    def _build_shapes(self):
        cx, cy = self._cx(), self._cy()
        R = self._radius()
        shapes = []

        stroke_gold = ft.Paint(color=GOLD, stroke_width=max(1, R * 0.012), style=ft.PaintingStyle.STROKE)
        stroke_thin = ft.Paint(color=GOLD, stroke_width=max(0.5, R * 0.006), style=ft.PaintingStyle.STROKE)
        fill_gold = ft.Paint(color=GOLD, style=ft.PaintingStyle.FILL)

        shapes.append(cv.Circle(x=cx, y=cy, radius=R, paint=stroke_gold))
        shapes.append(cv.Circle(x=cx, y=cy, radius=R * 0.97, paint=stroke_thin))

        for i in range(60):
            a = i * 6
            if i % 5 == 0:
                outer = R * 0.93
                inner = R * 0.85
                w = max(1.5, R * 0.015)
            else:
                outer = R * 0.93
                inner = R * 0.89
                w = max(0.5, R * 0.006)
            x1, y1 = self._polar(a, inner)
            x2, y2 = self._polar(a, outer)
            shapes.append(cv.Line(
                x1=x1, y1=y1, x2=x2, y2=y2,
                paint=ft.Paint(color=GOLD, stroke_width=w, stroke_cap=ft.StrokeCap.ROUND),
            ))

        nums = [12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        num_r = R * 0.76
        num_size = max(10, R * 0.11)
        for i, n in enumerate(nums):
            a = i * 30
            x, y = self._polar(a, num_r)
            shapes.append(cv.Text(
                x=x, y=y,
                value=str(n),
                style=ft.TextStyle(
                    size=num_size,
                    color=GOLD,
                    font_family="Georgia",
                ),
                alignment=ft.Alignment.CENTER,
            ))

        badge_size = R * 0.35
        badge_x = cx - badge_size / 2
        badge_y = cy - R * 0.55
        shapes.append(cv.Image(
            x=badge_x, y=badge_y,
            src="assets/badge.png",
            width=badge_size, height=badge_size,
        ))

        flag_w = R * 0.42
        flag_h = flag_w * 0.67
        flag_x = cx - flag_w / 2
        flag_y = cy + R * 0.30
        shapes.append(cv.Image(
            x=flag_x, y=flag_y,
            src="assets/flag.png",
            width=flag_w, height=flag_h,
        ))

        label_size = max(8, R * 0.055)
        shapes.append(cv.Text(
            x=cx, y=cy + R * 0.05,
            value="中华人民共和国",
            style=ft.TextStyle(size=label_size, color=GOLD, font_family="Georgia"),
            alignment=ft.Alignment.CENTER,
        ))

        time_size = max(10, R * 0.07)
        self._text_time = cv.Text(
            x=cx, y=cy + R * 0.12,
            value="00:00:00",
            style=ft.TextStyle(
                size=time_size,
                color=GOLD,
                font_family="Courier New",
            ),
            alignment=ft.Alignment.CENTER,
        )
        shapes.append(self._text_time)

        date_size = max(7, R * 0.042)
        self._text_date = cv.Text(
            x=cx, y=cy + R * 0.19,
            value="",
            style=ft.TextStyle(
                size=date_size,
                color=GOLD_DIM,
                font_family="Georgia",
                italic=True,
            ),
            alignment=ft.Alignment.CENTER,
        )
        shapes.append(self._text_date)

        self._hand_second = cv.Line(
            x1=cx, y1=cy, x2=cx, y2=cy - R * 0.82,
            paint=ft.Paint(color=GOLD, stroke_width=max(0.5, R * 0.004), stroke_cap=ft.StrokeCap.ROUND),
        )
        shapes.append(self._hand_second)

        self._hand_minute = cv.Line(
            x1=cx, y1=cy, x2=cx, y2=cy - R * 0.68,
            paint=ft.Paint(color=GOLD, stroke_width=max(1, R * 0.012), stroke_cap=ft.StrokeCap.ROUND),
        )
        shapes.append(self._hand_minute)

        self._hand_hour = cv.Line(
            x1=cx, y1=cy, x2=cx, y2=cy - R * 0.50,
            paint=ft.Paint(color=GOLD, stroke_width=max(1.5, R * 0.018), stroke_cap=ft.StrokeCap.ROUND),
        )
        shapes.append(self._hand_hour)

        pivot_r = max(2, R * 0.025)
        shapes.append(cv.Circle(x=cx, y=cy, radius=pivot_r, paint=fill_gold))

        self.canvas.shapes = shapes

    def update_clock(self, model):
        if self.width == 0 or self.height == 0:
            return

        cx, cy = self._cx(), self._cy()
        R = self._radius()

        hour_r = R * 0.50
        minute_r = R * 0.68
        second_r = R * 0.82

        ha = math.radians(model.hour_angle - 90)
        ma = math.radians(model.minute_angle - 90)
        sa = math.radians(model.second_angle - 90)

        self._hand_hour.x2 = cx + hour_r * math.cos(ha)
        self._hand_hour.y2 = cy + hour_r * math.sin(ha)
        self._hand_minute.x2 = cx + minute_r * math.cos(ma)
        self._hand_minute.y2 = cy + minute_r * math.sin(ma)
        self._hand_second.x2 = cx + second_r * math.cos(sa)
        self._hand_second.y2 = cy + second_r * math.sin(sa)

        self._text_time.value = model.time_str
        self._text_date.value = model.date_str

        self.canvas.update()
