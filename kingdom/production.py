from __future__ import annotations
from .core import ResourceVector, TileType
from .mapgrid import MapGrid

def avg_tile_multiplier(grid:MapGrid, t:TileType)->float:
    # tiny helper: "how much of the map is good for this?"
    count = sum(1 for y in range(grid.h) for x in range(grid.w) if grid.get(x,y).type == t)
    return 0.5 + 0.5 * (count / max(1, grid.w*grid.h))

def produce_tick(grid:MapGrid, rain:float)->ResourceVector:
    """Very simple placeholder: production scales with tile mix and weather."""
    forest_mult = avg_tile_multiplier(grid, TileType.FOREST)
    plains_mult = avg_tile_multiplier(grid, TileType.PLAINS)
    river_mult  = avg_tile_multiplier(grid, TileType.RIVER)

    wood = 5.0 * forest_mult * (0.8 + 0.4*rain)
    grain = 6.0 * plains_mult * (0.6 + 0.8*rain)
    fish = 4.0 * river_mult * (0.7 + 0.5*rain)
    return ResourceVector(wood=wood, grain=grain, fish=fish)
