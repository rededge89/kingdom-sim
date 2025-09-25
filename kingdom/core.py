from __future__ import annotations
from dataclasses import dataclass
from enum import Enum, auto
from typing import Dict

class ResourceId(Enum):
    WOOD=auto(); STONE=auto(); IRON=auto()
    GRAIN=auto(); FISH=auto(); GAME=auto(); FORAGE=auto()
    WATER=auto(); GOLD=auto()

class TileType(Enum):
    FOREST=auto(); PLAINS=auto(); RIVER=auto(); LAKE=auto(); MOUNTAIN=auto(); HILLS=auto()

class JobType(Enum):
    FARMING=auto(); LOGGING=auto(); MINING=auto(); FISHING=auto()
    FORAGING=auto(); BUILDING=auto(); PATROL=auto(); MARKET=auto()

@dataclass
class ResourceVector:
    wood:float=0; stone:float=0; iron:float=0
    grain:float=0; fish:float=0; game:float=0; forage:float=0
    water:float=0; gold:float=0

    def add(self, o:"ResourceVector")->"ResourceVector":
        return ResourceVector(
            self.wood+o.wood, self.stone+o.stone, self.iron+o.iron,
            self.grain+o.grain, self.fish+o.fish, self.game+o.game, self.forage+o.forage,
            self.water+o.water, self.gold+o.gold
        )

    def sub(self, o:"ResourceVector")->"ResourceVector":
        return ResourceVector(
            self.wood-o.wood, self.stone-o.stone, self.iron-o.iron,
            self.grain-o.grain, self.fish-o.fish, self.game-o.game, self.forage-o.forage,
            self.water-o.water, self.gold-o.gold
        )

    def fits_in(self, stock:"ResourceVector")->bool:
        return (self.wood<=stock.wood and self.stone<=stock.stone and self.iron<=stock.iron and
                self.grain<=stock.grain and self.fish<=stock.fish and self.game<=stock.game and
                self.forage<=stock.forage and self.water<=stock.water and self.gold<=stock.gold)

    def as_dict(self)->Dict[str,float]:
        return {
            "wood":self.wood, "stone":self.stone, "iron":self.iron,
            "grain":self.grain, "fish":self.fish, "game":self.game, "forage":self.forage,
            "water":self.water, "gold":self.gold
        }
