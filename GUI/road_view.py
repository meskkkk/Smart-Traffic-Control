"""Pygame drawing of the two intersections, their lights and their queues."""
import pygame

import theme
from traffic_rounds import Queues

from src.game import ACTION_NAMES, EW_GREEN, NS_GREEN

ROAD_Y = 300
ROAD_HALF_WIDTH = 44
INTERSECTION_X = [290, 640]
INTERSECTION_NAMES = ["A", "B"]

CAR_SPACING = 20
CAR_LENGTH = 16
CAR_WIDTH = 11
LANE_OFFSET = 14

MAX_EAST_WEST_DISTANCE = 9 * CAR_SPACING   # 10 cars per lane are drawn
MAX_NORTH_SOUTH_DISTANCE = 7 * CAR_SPACING  # 8 cars per lane are drawn
EXIT_DISTANCE = -(2 * ROAD_HALF_WIDTH + 30)
TRAVEL_DISTANCE = 260


def slot_position(car_index):
    """Return (distance behind the stop line, lane) for a car's place in the queue."""
    row = car_index // 2
    lane = car_index % 2
    return row * CAR_SPACING, lane


def queue_positions(queue_length, cleared, arrivals, drive_progress, arrive_progress):
    """Return (distance, lane) for every car of one queue at this moment of the round."""
    positions = []
    for car_index in range(queue_length):
        distance, lane = slot_position(car_index)
        if car_index < cleared:
            distance -= drive_progress * TRAVEL_DISTANCE
        else:
            end_distance, end_lane = slot_position(car_index - cleared)
            distance += (end_distance - distance) * drive_progress
            lane += (end_lane - lane) * drive_progress
        positions.append((distance, lane))

    if arrive_progress > 0:
        for arrival_index in range(arrivals):
            distance, lane = slot_position(queue_length - cleared + arrival_index)
            distance += (1 - arrive_progress) * 40
            positions.append((distance, lane))
    return positions


def draw_east_west_cars(surface, center_x, positions):
    stop_x = center_x - ROAD_HALF_WIDTH - 12
    for distance, lane in positions:
        if distance > MAX_EAST_WEST_DISTANCE + 1 or distance < EXIT_DISTANCE:
            continue
        x = stop_x - distance
        y = ROAD_Y - LANE_OFFSET + lane * 2 * LANE_OFFSET
        car = pygame.Rect(0, 0, CAR_LENGTH, CAR_WIDTH)
        car.center = (round(x), round(y))
        pygame.draw.rect(surface, theme.CAR, car, border_radius=3)


def draw_north_south_cars(surface, center_x, positions):
    stop_y = ROAD_Y - ROAD_HALF_WIDTH - 12
    for distance, lane in positions:
        if distance > MAX_NORTH_SOUTH_DISTANCE + 1 or distance < EXIT_DISTANCE:
            continue
        x = center_x - LANE_OFFSET + lane * 2 * LANE_OFFSET
        y = stop_y - distance
        car = pygame.Rect(0, 0, CAR_WIDTH, CAR_LENGTH)
        car.center = (round(x), round(y))
        pygame.draw.rect(surface, theme.CAR, car, border_radius=3)


def draw_roads(surface):
    horizontal = pygame.Rect(0, ROAD_Y - ROAD_HALF_WIDTH, 820, 2 * ROAD_HALF_WIDTH)
    pygame.draw.rect(surface, theme.ROAD, horizontal)
    for center_x in INTERSECTION_X:
        vertical = pygame.Rect(center_x - ROAD_HALF_WIDTH, 68, 2 * ROAD_HALF_WIDTH, 408)
        pygame.draw.rect(surface, theme.ROAD, vertical)


def draw_lamp(surface, position, is_green):
    color = theme.RED_LIGHT
    if is_green:
        color = theme.GREEN_LIGHT
    pygame.draw.circle(surface, "#000000", position, 10)
    pygame.draw.circle(surface, color, position, 8)


def draw_lights(surface, fonts, center_x, action):
    """Draw both lamps. With no action yet, every lamp is red."""
    east_west_lamp = (center_x - ROAD_HALF_WIDTH - 10, ROAD_Y + ROAD_HALF_WIDTH + 14)
    north_south_lamp = (center_x + ROAD_HALF_WIDTH + 14, ROAD_Y - ROAD_HALF_WIDTH - 10)
    draw_lamp(surface, east_west_lamp, action == EW_GREEN)
    draw_lamp(surface, north_south_lamp, action == NS_GREEN)

    east_west_label = fonts["small"].render("EW", True, theme.MUTED_TEXT)
    surface.blit(east_west_label, (east_west_lamp[0] - 34, east_west_lamp[1] - 8))
    north_south_label = fonts["small"].render("NS", True, theme.MUTED_TEXT)
    surface.blit(north_south_label, (north_south_lamp[0] + 14, north_south_lamp[1] - 8))


def draw_counts(surface, fonts, player, east_west, north_south, action):
    center_x = INTERSECTION_X[player]

    east_west_text = fonts["large"].render(f"EW {east_west}", True, theme.TEXT)
    east_west_right = center_x - ROAD_HALF_WIDTH - 6
    surface.blit(east_west_text, east_west_text.get_rect(topright=(east_west_right, 366)))

    north_south_text = fonts["large"].render(f"NS {north_south}", True, theme.TEXT)
    north_south_right = center_x - ROAD_HALF_WIDTH - 10
    surface.blit(north_south_text, north_south_text.get_rect(topright=(north_south_right, 100)))

    signal_name = "waiting to start"
    if action is not None:
        signal_name = ACTION_NAMES[action]
    title = f"Intersection {INTERSECTION_NAMES[player]}: {signal_name}"
    title_text = fonts["normal"].render(title, True, theme.TEXT)
    surface.blit(title_text, title_text.get_rect(midtop=(center_x, 482)))


def draw_network(surface, fonts, record, current_queues, drive_progress, arrive_progress):
    """Draw the whole road picture.

    record is None before the first round. current_queues is used only in that case.
    """
    draw_roads(surface)
    for player in [0, 1]:
        if record is None:
            queues = current_queues[player]
            action = None
            cleared_east_west = 0
            cleared_north_south = 0
            arrivals = Queues(0, 0)
        else:
            queues = record.queues_before[player]
            action = record.actions[player]
            cleared_east_west = 0
            cleared_north_south = 0
            if action == EW_GREEN:
                cleared_east_west = record.cleared[player]
            if action == NS_GREEN:
                cleared_north_south = record.cleared[player]
            arrivals = record.arrivals[player]

        center_x = INTERSECTION_X[player]
        east_west_positions = queue_positions(
            queues.east_west, cleared_east_west, arrivals.east_west,
            drive_progress, arrive_progress,
        )
        north_south_positions = queue_positions(
            queues.north_south, cleared_north_south, arrivals.north_south,
            drive_progress, arrive_progress,
        )
        draw_east_west_cars(surface, center_x, east_west_positions)
        draw_north_south_cars(surface, center_x, north_south_positions)
        draw_lights(surface, fonts, center_x, action)

        shown_east_west = round(
            queues.east_west - cleared_east_west * drive_progress
            + arrivals.east_west * arrive_progress
        )
        shown_north_south = round(
            queues.north_south - cleared_north_south * drive_progress
            + arrivals.north_south * arrive_progress
        )
        draw_counts(surface, fonts, player, shown_east_west, shown_north_south, action)
