from __future__ import annotations
import random
from .mapgrid import MapGrid
from .stockpile import Stockpile
from .weather import Weather
from .core import ResourceVector
from .regen import logistic
from .core import TileType
from .production import produce_tick

class Simulation:
    """Deterministic tick-based simulation orchestrator."""
    def __init__(self, grid:MapGrid, stock:Stockpile, weather:Weather, seed:int=0):
        self.map = grid
        self.stock = stock
        self.weather = weather
        self.rng = random.Random(seed)
        self.tick_count = 0

    def step(self)->None:
        self.tick_count += 1
        # 1) Weather
        self.weather.step(self.rng)
        # 2) Production (placeholder – will be replaced by workforce logic)
        produced = produce_tick(self.map, self.weather.rain)
        self.stock.add(produced)
        # 3) Consumption (very simple: people eat 4 grain per tick – placeholder)
        need = ResourceVector(grain=4.0)
        if self.stock.current.grain >= need.grain:
            self.stock.current.grain -= need.grain
        # 4) Regeneration for renewables (per tile)
        for y in range(self.map.h):
            for x in range(self.map.w):
                t = self.map.get(x,y)
                # wood
                if t.K.wood > 0:
                    harvest = 0.0 # no per-tile harvesting yet
                    r_eff = t.r.wood * (0.9 + 0.2*self.weather.rain) * t.habitat
                    t.stock.wood = logistic(t.stock.wood, r_eff, t.K.wood, harvest)
                # fish
                if t.K.fish > 0:
                    harvest = 0.0
                    r_eff = t.r.fish * (0.9 + 0.2*self.weather.rain)
                    t.stock.fish = logistic(t.stock.fish, r_eff, t.K.fish, harvest)
                # grain (represents wild growth / farmland potential)
                if t.K.grain > 0:
                    harvest = 0.0
                    r_eff = t.r.grain * (0.8 + 0.4*self.weather.rain) * t.fertility
                    t.stock.grain = logistic(t.stock.grain, r_eff, t.K.grain, harvest)
