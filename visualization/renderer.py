import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

class Renderer:
    def __init__(self, game):
        self.game = game

        #Load rink image
        self.rink_img = plt.imread("assets/rink.png")

        # Setup figure
        self.fig, self.ax = plt.subplots()

        # Draw rink as background
        self.ax.imshow(self.rink_img, extent = [0, 1165, 0, 699])

        # Remove axes
        self.ax.set_xlim(0, 1165)
        self.ax.set_ylim(0, 699)
        self.ax.axis('off')

        # Scatter plots for players and puck
        self.player_scatter = self.ax.scatter([], [], s=100)
        self.puck_scatter = self.ax.scatter([], [], s=40)
        
    def update(self, frame):
        # Advance game state
        self.game.step()

        # Collect positions
        player_positions = [p.position for p in self.game.players]
        puck_position = self.game.puck.position

        # Convert to arrays
        px = [pos[0] for pos in player_positions]
        py = [pos[1] for pos in player_positions]

        colors = ["blue" if p.team_id == 0 else "red" for p in self.game.players]

        # Update plots
        self.player_scatter.set_offsets(np.c_[px, py])
        self.player_scatter.set_color(colors);

        self.puck_scatter.set_offsets([puck_position])

        return self.player_scatter, self.puck_scatter

    def run(self):
        anim = animation.FuncAnimation(
            self.fig,
            self.update,
            frames=200,
            interval=50,
            blit=True
        )
        plt.show()