# =============================================================================
# China Clock — Flet MVC Architecture
# =============================================================================
#
# ARCHITECTURE OVERVIEW
# ---------------------
# This app uses the Model-View-Controller (MVC) pattern with 4 views:
#
#   Clock        — Analog clock face with hands (existing)
#   World Clock  — Multiple timezone clocks in a scrollable list
#   Timer        — Countdown timer with user-set hours/minutes/seconds
#   Stopwatch    — Elapsed time tracker with lap recording
#
# Each feature has its own MVC triplet:
#
#   model/       — Data logic (time calculations, state)
#   view/        — UI drawing (Canvas, Text, Buttons)
#   controller/  — Async loop connecting model ↔ view
#
# main.py (this file) — Common entry point:
#   - Creates the Flet page
#   - Sets up NavigationBar at bottom (mobile) or NavigationRail at side (PC)
#   - Swaps content area when user taps a nav destination
#   - Only the active controller's async loop runs
#
# NAVIGATION
# ----------
#   - On narrow screens (< 600px): ft.NavigationBar at bottom (standard mobile)
#   - On wide screens (>= 600px): ft.NavigationRail on left side (desktop)
#   - ft.SafeArea wraps content to avoid notch/status bar on mobile
#
# HOW THE CLOCK FACE IS DRAWN
# ---------------------------
#   See clock_view.py — uses cv.Canvas with polar math for tick marks,
#   numbers, hands, badge, and flag images.
#
# HOW THE HANDS MOVE
# ------------------
#   Every 0.2s (5 FPS), controller.start() runs:
#     1. model.update() — reads datetime.now(), computes angles
#     2. view.update_clock(model) — swaps hand endpoints + text
#     3. canvas.update() — pushes to Flet frontend
#
# FILE STRUCTURE
# --------------
#   src/
#   ├── main.py                      ← You are here
#   ├── model/
#   │   ├── clock_model.py           ← Analog clock data
#   │   ├── world_clock_model.py     ← Multiple timezone data
#   │   ├── timer_model.py           ← Countdown logic
#   │   └── stopwatch_model.py       ← Elapsed time + laps
#   ├── view/
#   │   ├── clock_view.py            ← Canvas clock face
#   │   ├── world_clock_view.py      ← City list + times
#   │   ├── timer_view.py            ← Input fields + countdown
#   │   └── stopwatch_view.py        ← Display + lap list
#   ├── controller/
#   │   ├── clock_controller.py      ← Clock async loop
#   │   ├── world_clock_controller.py← World clock async loop
#   │   ├── timer_controller.py      ← Timer async loop
#   │   └── stopwatch_controller.py  ← Stopwatch async loop
#   └── assets/
#       ├── badge.png                ← National emblem
#       └── flag.png                 ← Chinese flag
#
# =============================================================================

import asyncio
import flet as ft

from controller.clock_controller import ClockController
from controller.timer_controller import TimerController
from controller.stopwatch_controller import StopwatchController
from controller.world_clock_controller import WorldClockController

GOLD = "#d4c5a0"
DARK_BG = "#000000"
NAV_BG = "#1a1a1a"


def main(page: ft.Page):
    page.title = "中华人民共和国"
    page.bgcolor = DARK_BG
    page.padding = 0

    # --- Build all controllers (each owns its model + view) ---
    clock_ctrl = ClockController(page)
    world_clock_ctrl = WorldClockController(page)
    timer_ctrl = TimerController(page)
    stopwatch_ctrl = StopwatchController(page)

    controllers = [clock_ctrl, world_clock_ctrl, timer_ctrl, stopwatch_ctrl]

    # --- Content area that swaps views ---
    content_area = ft.Container(expand=True)

    # --- Track which view is active ---
    active_index = [0]

    def switch_view(index):
        """Swap content and manage controller loops."""
        active_index[0] = index
        for i, ctrl in enumerate(controllers):
            ctrl.active = (i == index)
        views = [
            clock_ctrl.view.canvas,
            world_clock_ctrl.view.build(),
            timer_ctrl.view.build(),
            stopwatch_ctrl.view.build(),
        ]
        content_area.content = ft.SafeArea(
            expand=True,
            content=views[index],
        )
        page.update()

    # --- Navigation change handler ---
    def on_nav_change(e):
        switch_view(e.control.selected_index)

    # --- Bottom NavigationBar (mobile / narrow layout) ---
    page.navigation_bar = ft.NavigationBar(
        selected_index=0,
        bgcolor=NAV_BG,
        indicator_color=GOLD,
        label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_SHOW,
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icons.ACCESS_TIME_OUTLINED,
                selected_icon=ft.Icons.ACCESS_TIME,
                label="Clock",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.LANGUAGE_OUTLINED,
                selected_icon=ft.Icons.LANGUAGE,
                label="World Clock",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.HOURGLASS_TOP_OUTLINED,
                selected_icon=ft.Icons.HOURGLASS_TOP,
                label="Timer",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.TIMER_OUTLINED,
                selected_icon=ft.Icons.TIMER,
                label="Stopwatch",
            ),
        ],
        on_change=on_nav_change,
    )

    # --- Add content area to page first, then set initial view ---
    page.add(content_area)
    switch_view(0)

    # --- Start all controller loops (after page.add so controls exist on page) ---
    for ctrl in controllers:
        asyncio.create_task(ctrl.start())


ft.run(main)
