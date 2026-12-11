# Asteroids Arcade Game

A classic 2D arcade-style Asteroids game built in Python with `pygame`, demonstrating object-oriented game architecture, 2D vector physics, circular collision detection, sprite group management, and dynamic asteroid splitting.

## Features

- **Classic Arcade Gameplay:** Pilot a triangular ship across a 1280x720 playfield, fire projectiles with cooldown control, and dodge or destroy incoming asteroids.
- **Dynamic Asteroid Splitting:** Shooting large or medium asteroids splits them into two smaller, faster-moving fragments diverging at randomized angles until they are completely destroyed.
- **Object-Oriented Entity Hierarchy:** Shared `CircleShape` base class inheriting from `pygame.sprite.Sprite` provides unified position, velocity, and radius-based collision detection for the player, shots, and asteroids.
- **Delta-Time Game Loop:** Frame-rate independent physics and movement locked at 60 FPS using `pygame.time.Clock`.
- **Event & State Logging:** Built-in `logger.py` records gameplay state and collision events (`player_hit`, `asteroid_shot`).

## Controls

| Key | Action |
| :--- | :--- |
| `W` | Move forward |
| `S` | Move backward |
| `A` | Rotate counter-clockwise |
| `D` | Rotate clockwise |
| `Space` | Fire projectile |

## Project Structure

```text
.
├── main.py             # Game initialization, sprite groups, main 60 FPS loop, and collision checks
├── circleshape.py      # Base Sprite class with position, velocity, radius, and collision detection
├── player.py           # Player ship rendering, rotation, movement, and shooting cooldown
├── asteroid.py         # Asteroid rendering, movement, and recursive splitting behavior
├── asteroidfield.py    # Edge spawner generating asteroids at configurable intervals
├── shot.py             # Projectile sprite class
├── constants.py        # Screen dimensions, speeds, radii, and spawn rate constants
├── logger.py           # Game state and event logger
└── pyproject.toml
```

## Getting Started

### Prerequisites

- Python 3.13+
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`

### Installation & Run

```bash
git clone https://github.com/Nims001/asteroid_project_bootdev.git
cd asteroid_project_bootdev

# Install dependencies and launch the game
uv sync
uv run main.py
```

Or using `pip`:

```bash
pip install pygame==2.6.1
python3 main.py
```

## Tech Stack

- **Language:** Python 3.13
- **Game Engine:** Pygame 2.6.1
