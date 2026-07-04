# =============================================================================
# China Clock — Flet MVC Architecture
# =============================================================================
#
# ARCHITECTURE OVERVIEW
# ---------------------
# This app uses the Model-View-Controller (MVC) pattern:
#
#   Model  (model/clock_model.py)  — Stores time data, calculates hand angles
#   View   (view/clock_view.py)    — Draws the clock face, hands, images, text
#   Controller (controller/clock_controller.py) — Wires Model + View together
#
#   main.py (this file) — Entry point: creates the Flet page, instantiates
#                          the Controller, and kicks off the async update loop.
#
# HOW THE CLOCK FACE IS DRAWN
# ---------------------------
# The View uses Flet's cv.Canvas, which lets you draw shapes procedurally.
# When the window first appears (or is resized), on_resize fires and calls
# _build_shapes(), which builds the entire clock face as a list of shapes:
#
#   1. Two concentric cv.Circle strokes create the gold double-ring border.
#   2. 60 cv.Line tick marks are placed around the ring using polar math:
#        - Every 5th tick (hour mark) is thicker and longer.
#        - The other 55 ticks are thin minute marks.
#      Polar math: for an angle θ (0°=12 o'clock, clockwise),
#        x = cx + r × cos(θ − 90°)
#        y = cy + r × sin(θ − 90°)
#   3. Twelve cv.Text shapes place the numbers 1–12 at the correct
#      positions around the dial using the same polar formula.
#   4. cv.Image shapes render badge.png (emblem) and flag.png (flag).
#   5. cv.Text shapes render "中华人民共和国", the digital time, and date.
#   6. Three cv.Line shapes represent the hour, minute, and second hands.
#      Each hand is a line from the center (cx, cy) to a point calculated
#      from its current angle — see below.
#   7. A small cv.Circle at the center is the pivot dot.
#
# HOW THE HANDS MOVE
# ------------------
# Every 0.2 seconds (5 FPS), the async loop in ClockController.start() runs:
#
#   1. model.update() reads datetime.now() and computes:
#        second_angle = (seconds + ms/1000) × 6     → 0°–360° per minute
#        minute_angle = (minutes + seconds/60) × 6   → 0°–360° per hour
#        hour_angle   = ((hours%12) + minutes/60) × 30 → 0°–360° per 12 hours
#
#   2. view.update_clock(model) swaps only the x2, y2 endpoints of the
#      three hand lines (hour, minute, second) using the polar formula.
#      It also updates the digital time and date text strings.
#
#   3. canvas.update() pushes only the canvas changes to the Flet frontend
#      for rendering (not the entire page — this is efficient).
#
# MODEL ↔ VIEW INTERACTION
# -------------------------
# The Model never knows about the View. It only computes data.
# The View never reads the clock directly — it receives a Model instance
# and pulls the values it needs (angles, strings).
# The Controller owns both and orchestrates the update cycle:
#
#   Controller.start() ─── loop ──→ model.update()
#                                     ↓
#                                  view.update_clock(model)
#                                     ↓
#                                  canvas.update()
#
# FILE STRUCTURE
# --------------
#   src/
#   ├── main.py                      ← You are here
#   ├── model/
#   │   ├── __init__.py
#   │   └── clock_model.py           ← Time data + angle math
#   ├── view/
#   │   ├── __init__.py
#   │   └── clock_view.py            ← Canvas drawing + hand updates
#   ├── controller/
#   │   ├── __init__.py
#   │   └── clock_controller.py      ← Async loop connecting Model & View
#   └── assets/
#       ├── badge.png                ← National emblem image
#       └── flag.png                 ← Chinese flag image
#
# =============================================================================

import asyncio
import flet as ft

from controller.clock_controller import ClockController


def main(page: ft.Page):
    page.title = "中华人民共和国"
    page.bgcolor = "#000000"
    page.padding = 0
    page.window.width = 800
    page.window.height = 800
    page.window.min_width = 400
    page.window.min_height = 400
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    controller = ClockController(page)
    asyncio.create_task(controller.start())


ft.run(main)
