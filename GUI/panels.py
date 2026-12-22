"""Pygame side panels: payoff matrix, numbers, waiting-cars chart and buttons."""
import pygame

import theme
from traffic_rounds import MixedNashAgent

from src.game import ACTIONS, EW_GREEN, INTERSECTION_A, INTERSECTION_B
from src.mixed_equilibrium import mixed_nash_equilibrium
from src.pure_equilibrium import pure_nash_equilibria

SHORT_ACTION_NAMES = ["EW", "NS", "HOLD"]

AGENT_NOTES = {
    "Fixed time": "Both signals switch together every round.",
    "Longest queue": "Each signal serves its own longer queue.",
    "Dominance": "Removes dominated actions, then plays safe.",
    "Pure Nash": "Plays the equilibrium that clears the most cars.",
    "Belief learning": "Predicts the neighbour from its past actions.",
    "Sequential": "A moves first and B replies.",
}


def draw_text(surface, font, text, position, color=theme.TEXT, anchor="topleft"):
    rendered = font.render(text, True, color)
    area = rendered.get_rect(**{anchor: position})
    surface.blit(rendered, area)


def describe_choice(agent_name, agent_class, payoff_game):
    """Return one sentence that explains how the current agent decides."""
    if agent_class is not MixedNashAgent:
        return AGENT_NOTES.get(agent_name, "")

    equilibrium = mixed_nash_equilibrium(payoff_game)
    if equilibrium is None:
        return "No mixed equilibrium: serve the longer queue."
    chance_a = equilibrium[INTERSECTION_A][EW_GREEN]
    chance_b = equilibrium[INTERSECTION_B][EW_GREEN]
    return f"Chance of EW green: A {chance_a:.0%}, B {chance_b:.0%}"


def draw_payoff_matrix(surface, fonts, payoff_game, chosen_actions, note):
    left = 838
    top = 68
    panel = pygame.Rect(left, top, 430, 270)
    pygame.draw.rect(surface, theme.PANEL, panel, border_radius=8)
    draw_text(surface, fonts["normal"], "Payoff matrix (A, B): cars cleared", (left + 14, top + 10))
    draw_text(surface, fonts["small"], "B chooses", (left + 250, top + 40), theme.MUTED_TEXT, "midtop")
    draw_text(surface, fonts["small"], "A chooses", (left + 14, top + 62), theme.MUTED_TEXT)

    cell_width = 100
    cell_height = 40
    grid_left = left + 100
    grid_top = top + 82
    for action in ACTIONS:
        column_center = grid_left + action * cell_width + cell_width // 2
        row_center = grid_top + action * cell_height + cell_height // 2
        draw_text(surface, fonts["small"], SHORT_ACTION_NAMES[action],
                  (column_center, grid_top - 20), theme.MUTED_TEXT, "midtop")
        draw_text(surface, fonts["small"], SHORT_ACTION_NAMES[action],
                  (grid_left - 12, row_center), theme.MUTED_TEXT, "midright")

    equilibria = pure_nash_equilibria(payoff_game)
    for action_a in ACTIONS:
        for action_b in ACTIONS:
            cell = pygame.Rect(
                grid_left + action_b * cell_width,
                grid_top + action_a * cell_height,
                cell_width,
                cell_height,
            )
            pygame.draw.rect(surface, theme.GRID, cell, width=1)
            payoff_a = payoff_game.payoffs_a[action_a, action_b]
            payoff_b = payoff_game.payoffs_b[action_a, action_b]
            draw_text(surface, fonts["normal"], f"{payoff_a:.0f}, {payoff_b:.0f}",
                      cell.center, anchor="center")
            if (action_a, action_b) in equilibria:
                pygame.draw.circle(surface, theme.TEXT, (cell.left + 10, cell.top + 10), 3)
            if chosen_actions == [action_a, action_b]:
                pygame.draw.rect(surface, theme.HIGHLIGHT, cell, width=3, border_radius=4)

    draw_text(surface, fonts["small"], "Dot = pure Nash equilibrium.  Box = chosen.",
              (left + 14, top + 212), theme.MUTED_TEXT)
    draw_text(surface, fonts["small"], note, (left + 14, top + 240))


def draw_numbers(surface, fonts, simulation, record):
    cleared = 0
    waiting = 0
    if record is not None:
        cleared = record.cars_cleared()
        waiting = record.cars_waiting()
    tiles = [
        ("Cleared this round", f"{cleared}"),
        ("Waiting now", f"{waiting}"),
        ("Average waiting", f"{simulation.average_waiting():.1f}"),
        ("Signals match", f"{simulation.coordination_rate():.0%}"),
    ]
    for tile_index, (title, value) in enumerate(tiles):
        column = tile_index % 2
        row = tile_index // 2
        tile = pygame.Rect(838 + column * 218, 348 + row * 82, 212, 74)
        pygame.draw.rect(surface, theme.PANEL, tile, border_radius=8)
        draw_text(surface, fonts["small"], title, (tile.left + 12, tile.top + 8), theme.MUTED_TEXT)
        draw_text(surface, fonts["huge"], value, (tile.left + 12, tile.top + 30))


def draw_waiting_chart(surface, fonts, waiting_history, agent_name):
    panel = pygame.Rect(12, 512, 1256, 112)
    pygame.draw.rect(surface, theme.PANEL, panel, border_radius=8)
    draw_text(surface, fonts["small"], f"Cars waiting per round: {agent_name}",
              (panel.left + 12, panel.top + 8), theme.MUTED_TEXT)

    plot = pygame.Rect(panel.left + 56, panel.top + 30, panel.width - 120, 70)
    shown_rounds = max(200, len(waiting_history))
    highest = 60
    if waiting_history:
        highest = max(highest, max(waiting_history))

    for share in [0.0, 0.5, 1.0]:
        y = plot.bottom - share * plot.height
        pygame.draw.line(surface, theme.GRID, (plot.left, y), (plot.right, y))
        draw_text(surface, fonts["small"], f"{highest * share:.0f}", (plot.left - 8, y),
                  theme.MUTED_TEXT, "midright")

    points = []
    for round_index, waiting in enumerate(waiting_history):
        x = plot.left + plot.width * round_index / (shown_rounds - 1)
        y = plot.bottom - plot.height * waiting / highest
        points.append((x, y))
    if len(points) >= 2:
        pygame.draw.lines(surface, theme.BLUE_SERIES, False, points, 2)
    if points:
        pygame.draw.circle(surface, theme.BLUE_SERIES, points[-1], 4)
        draw_text(surface, fonts["small"], f"{waiting_history[-1]}",
                  (points[-1][0] + 8, points[-1][1]), anchor="midleft")


class Button:
    """A clickable rectangle that remembers which command it sends."""

    def __init__(self, left, top, width, label, command):
        self.area = pygame.Rect(left, top, width, 30)
        self.label = label
        self.command = command

    def draw(self, surface, font, is_selected):
        fill_color = theme.PANEL
        text_color = theme.TEXT
        if is_selected:
            fill_color = theme.BLUE_SERIES
            text_color = "#ffffff"
        pygame.draw.rect(surface, fill_color, self.area, border_radius=6)
        pygame.draw.rect(surface, theme.GRID, self.area, width=1, border_radius=6)
        draw_text(surface, font, self.label, self.area.center, text_color, "center")
