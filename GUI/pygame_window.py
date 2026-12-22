"""Live animated window for the traffic game.

Run from the project folder:  python GUI/pygame_window.py
"""
import pygame

import theme
from panels import (Button, describe_choice, draw_numbers, draw_payoff_matrix, draw_text,
                    draw_waiting_chart)
from road_view import draw_network
from traffic_rounds import LiveSimulation, RushHourSwitch, available_agents

from src.game import build_game

WINDOW_SIZE = (1280, 720)
RANDOM_SEED = 1
ROUND_SECONDS = [3.0, 1.6, 0.8, 0.35, 0.1]  # one entry per speed, slowest first


class TrafficWindow:
    def __init__(self):
        self.agents = available_agents()
        self.agent_index = 0
        self.rush_hour = RushHourSwitch()
        self.speed_index = 1
        self.is_playing = False
        self.restart()
        self.buttons = self.make_buttons()

    def restart(self):
        """Start again from round 1 with the selected agent and the same random seed."""
        agent_class = self.agents[self.agent_index][1]
        self.simulation = LiveSimulation(agent_class, RANDOM_SEED, self.rush_hour)
        self.record = None
        self.progress = 1.0  # 1.0 means the current round has finished

    def make_buttons(self):
        buttons = []
        left = 12
        for agent_index, (agent_name, _) in enumerate(self.agents):
            label = f"{agent_index + 1}  {agent_name}"
            buttons.append(Button(left, 640, 168, label, ("agent", agent_index)))
            left += 176

        controls = [
            ("Play / Pause (Space)", "play", 210),
            ("Next round (Right)", "step", 190),
            ("Restart (R)", "restart", 130),
            ("Rush hour (H)", "rush", 160),
            ("Slower (Down)", "slower", 150),
            ("Faster (Up)", "faster", 130),
        ]
        left = 12
        for label, command_name, width in controls:
            buttons.append(Button(left, 678, width, label, (command_name, None)))
            left += width + 8
        return buttons

    def run_command(self, command):
        command_name, value = command
        if command_name == "agent" and value < len(self.agents):
            self.agent_index = value
            self.restart()
        elif command_name == "play":
            self.is_playing = not self.is_playing
        elif command_name == "step":
            self.is_playing = False
            self.start_round()
        elif command_name == "restart":
            self.is_playing = False
            self.restart()
        elif command_name == "rush":
            self.rush_hour.is_on = not self.rush_hour.is_on
        elif command_name == "slower":
            self.speed_index = max(0, self.speed_index - 1)
        elif command_name == "faster":
            self.speed_index = min(len(ROUND_SECONDS) - 1, self.speed_index + 1)

    def handle_key(self, key):
        key_commands = {
            pygame.K_SPACE: "play",
            pygame.K_RIGHT: "step",
            pygame.K_r: "restart",
            pygame.K_h: "rush",
            pygame.K_DOWN: "slower",
            pygame.K_UP: "faster",
        }
        if key in key_commands:
            self.run_command((key_commands[key], None))
        elif pygame.K_1 <= key <= pygame.K_9:
            self.run_command(("agent", key - pygame.K_1))

    def handle_click(self, position):
        for button in self.buttons:
            if button.area.collidepoint(position):
                self.run_command(button.command)

    def start_round(self):
        self.record = self.simulation.play_round()
        self.progress = 0.0

    def update(self, elapsed_seconds):
        if self.progress < 1.0:
            self.progress += elapsed_seconds / ROUND_SECONDS[self.speed_index]
            self.progress = min(self.progress, 1.0)
        elif self.is_playing:
            self.start_round()

    def draw_header(self, surface, fonts):
        draw_text(surface, fonts["huge"], "Smart Traffic Control", (16, 16))
        round_number = len(self.simulation.records)
        demand_name = "normal traffic"
        if self.rush_hour.is_on:
            demand_name = "RUSH HOUR (more east-west cars)"
        state_name = "playing"
        if not self.is_playing:
            state_name = "paused"
        status = f"Round {round_number}   |   {demand_name}   |   {state_name}"
        draw_text(surface, fonts["normal"], status, (1264, 24), anchor="topright")

    def draw(self, surface, fonts):
        agent_name, agent_class = self.agents[self.agent_index]
        surface.fill(theme.BACKGROUND)

        # Cars drive during the first 70% of a round, then new cars arrive.
        drive_progress = 0.0
        arrive_progress = 0.0
        if self.record is not None:
            drive_progress = min(1.0, self.progress / 0.7)
            arrive_progress = max(0.0, (self.progress - 0.7) / 0.3)
        draw_network(surface, fonts, self.record, self.simulation.environment.queues,
                     drive_progress, arrive_progress)
        self.draw_header(surface, fonts)

        chosen_actions = None
        if self.record is None:
            queues_a, queues_b = self.simulation.environment.queues
            payoff_game = build_game(queues_a, queues_b)
        else:
            payoff_game = self.record.payoff_game
            chosen_actions = self.record.actions
        note = describe_choice(agent_name, agent_class, payoff_game)
        draw_payoff_matrix(surface, fonts, payoff_game, chosen_actions, note)
        draw_numbers(surface, fonts, self.simulation, self.record)
        draw_waiting_chart(surface, fonts, self.simulation.waiting_history(), agent_name)

        for button in self.buttons:
            is_selected = button.command == ("agent", self.agent_index)
            if button.command[0] == "rush":
                is_selected = self.rush_hour.is_on
            button.draw(surface, fonts["small"], is_selected)


def load_fonts():
    return {
        "small": pygame.font.SysFont("segoeui", 15),
        "normal": pygame.font.SysFont("segoeui", 18),
        "large": pygame.font.SysFont("segoeui", 22, bold=True),
        "huge": pygame.font.SysFont("segoeui", 28, bold=True),
    }


def main():
    pygame.init()
    pygame.display.set_caption("Smart Traffic Control")
    surface = pygame.display.set_mode(WINDOW_SIZE, pygame.SCALED | pygame.RESIZABLE)
    fonts = load_fonts()
    window = TrafficWindow()
    clock = pygame.time.Clock()

    is_running = True
    while is_running:
        elapsed_seconds = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                is_running = False
            elif event.type == pygame.KEYDOWN:
                window.handle_key(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                window.handle_click(event.pos)
        window.update(elapsed_seconds)
        window.draw(surface, fonts)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()
