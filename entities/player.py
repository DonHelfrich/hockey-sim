import numpy as np

class Player:
    def __init__(self, id, x, y, team_id):
        self.id = id
        self.team_id = team_id

        self.position = np.array([x, y])
        self.velocity = np.random.uniform(-2, 2, size=2)

    def move(self):
        self.position += self.velocity

        # Add slight randomness (not full chaos)
        self.velocity += np.random.uniform(-0.5, 0.5, size=2)

        # Clamp speed
        speed = np.linalg.norm(self.velocity)
        max_speed = 5
        if speed > max_speed:
            self.velocity = (self.velocity / speed) * max_speed