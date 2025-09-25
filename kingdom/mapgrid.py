from __future__ import annotations
from dataclasses import dataclass, field
from typing import List
import random
from .core import TileType, ResourceVector

@dataclass
class Tile:
    x:int
    y:int
    type:TileType
    stock:ResourceVector = field(default_factory=ResourceVector)
    K:ResourceVector = field(default_factory=ResourceVector)   # carrying capacity (renewables)
    r:ResourceVector = field(default_factory=ResourceVector)   # base regen rates
    fertility:float = 1.0
    habitat:float = 1.0
    improvements:set[str] = field(default_factory=set)

class MapGrid:
    def __init__(self, w:int, h:int, tiles:List[List[Tile]]):
        self.w, self.h = w, h
        self.tiles = tiles

    def get(self, x:int, y:int)->Tile:
        return self.tiles[y][x]

def generate_basic_map(w:int, h:int, seed:int=0)->MapGrid:
    rng = random.Random(seed)
    tiles:List[List[Tile]] = []
    for y in range(h):
        row:List[Tile] = []
        for x in range(w):
            r = rng.random()
            if r < 0.12: t = TileType.RIVER
            elif r < 0.30: t = TileType.FOREST
            elif r < 0.40: t = TileType.HILLS
            elif r < 0.50: t = TileType.MOUNTAIN
            else: t = TileType.PLAINS
            tile = Tile(x,y,t)
            # seed basic K (capacity) and starting stock
            if t == TileType.FOREST:
                tile.K.wood = 150.0; tile.stock.wood = 70.0; tile.r.wood = 0.08; tile.habitat = 1.1
            elif t == TileType.RIVER:
                tile.K.fish = 120.0; tile.stock.fish = 50.0; tile.r.fish = 0.10
            elif t == TileType.PLAINS:
                tile.K.grain = 100.0; tile.stock.grain = 20.0; tile.r.grain = 0.06; tile.fertility = 1.1
            elif t == TileType.HILLS:
                tile.K.forage = 60.0; tile.stock.forage = 20.0; tile.r.forage = 0.05
            elif t == TileType.MOUNTAIN:
                # non-renewables could be tracked differently; leave stock at 0 for now
                pass
            row.append(tile)
        tiles.append(row)
    return MapGrid(w,h,tiles)
