# Animated window

A live window that shows the project. It uses the real code in `src/`, so its numbers match the simulation.

Run the commands from the project folder (`Smart-Traffic-Control`).

## Live window (Pygame)

```
pip install pygame numpy pandas
python GUI/pygame_window.py
```

| Key | Action |
|---|---|
| Space | Play or pause |
| Right | Play one round |
| 1 to 7 | Choose the agent (restarts from round 1) |
| H | Turn rush hour on or off |
| Up / Down | Faster or slower |
| R | Restart |
| Esc | Close |

The buttons at the bottom do the same things with the mouse.
The Sequential agent appears once `src/sequential_game.py` is written.

In the payoff matrix, a dot marks a pure Nash equilibrium and the box marks what the two signals chose.

## Files

| File | What it does |
|---|---|
| `traffic_rounds.py` | Plays the simulation one round at a time |
| `theme.py` | Colours |
| `pygame_window.py` | The window, its keys and buttons |
| `road_view.py` | Draws the roads, lights and cars in the window |
| `panels.py` | Draws the payoff matrix, numbers and chart in the window |
