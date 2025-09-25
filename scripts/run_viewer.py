from kingdom.core import ResourceVector
from kingdom.stockpile import Stockpile
from kingdom.mapgrid import generate_basic_map
from kingdom.weather import Weather
from kingdom.sim import Simulation
from view.pygame_view import PygameView


def main():
    grid = generate_basic_map(24, 16, seed=42)
    stock = Stockpile(ResourceVector(wood=100, grain=40, fish=20))
    sim = Simulation(grid, stock, Weather(rain=0.6), seed=123)
    view = PygameView(sim, tile_size=24)
    view.loop()

if __name__ == "__main__":
    main()
