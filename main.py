from game.game import Game
from visualization.renderer import Renderer

def main():
    game = Game()
    renderer = Renderer(game)
    renderer.run()


if __name__ == "__main__":
    main()
