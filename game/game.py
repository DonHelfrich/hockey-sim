import numpy as np
from entities.player import Player
from entities.puck import Puck


class Game:
    def __init__(self):
        self.players = []
        self.puck = None

        self._initialize_entities()

    def _initialize_entities(self):
        # Center ice
        center_x = 1165 / 2
        center_y = 699 / 2

        positions = self._faceoff_positions()

        self.players = []

        for team_id in [0, 1]:
            for i, (x, y) in enumerate(positions[team_id]):
                player_id = team_id * 5 + i
                self.players.append(Player(player_id, x, y, team_id))

                # Create puck at center
                self.puck = Puck(center_x, center_y)

    def step(self):
        # Temporary: random movement
        for p in self.players:
            p.move()

    def _faceoff_positions(self):
        cx = 1165 / 2
        cy = 699 / 2

        return {
            0: [  # Team 0 (left side)
                (cx - 20, cy),        # Center
                (cx - 60, cy + 80),   # LW
                (cx - 60, cy - 80),   # RW
                (cx - 150, cy + 40),  # LD
                (cx - 150, cy - 40),  # RD
            ],
            1: [  # Team 1 (right side)
                (cx + 20, cy),
                (cx + 60, cy + 80),
                (cx + 60, cy - 80),
                (cx + 150, cy + 40),
                (cx + 150, cy - 40),
            ]
        }