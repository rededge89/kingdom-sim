from __future__ import annotations
import pygame as pg
from typing import Tuple
from kingdom.mapgrid import MapGrid
from kingdom.sim import Simulation
from kingdom.core import TileType

COLORS = {
    TileType.FOREST:  (34,139,34),
    TileType.PLAINS:  (189,183,107),
    TileType.RIVER:   (70,130,180),
    TileType.LAKE:    (65,105,225),
    TileType.MOUNTAIN:(112,128,144),
    TileType.HILLS:   (154,205,50),
}

class PygameView:
    def __init__(self, sim:Simulation, tile_size:int=22):
        self.sim = sim
        self.ts = tile_size
        self.w = sim.map.w * self.ts + 260
        self.h = sim.map.h * self.ts
        pg.init()
        self.screen = pg.display.set_mode((self.w, self.h))
        pg.display.set_caption("Kingdom Sim - Pygame Viewer")
        self.font = pg.font.SysFont("consolas", 16)
        self.paused = False

    def draw(self):
        self.screen.fill((10,10,14))
        # tiles
        for y in range(self.sim.map.h):
            for x in range(self.sim.map.w):
                t = self.sim.map.get(x,y)
                rect = pg.Rect(x*self.ts, y*self.ts, self.ts-1, self.ts-1)
                pg.draw.rect(self.screen, COLORS.get(t.type,(200,200,200)), rect)
                # tiny right-edge bar for grain level
                g = min(1.0, t.stock.grain/100.0)
                if g>0:
                    gh = int(g*(self.ts-4))
                    pg.draw.rect(self.screen, (240,220,60),
                                 pg.Rect(rect.right-4, rect.bottom-gh, 3, gh))
        # HUD
        sx = self.sim.map.w*self.ts + 8
        self._text(f"Tick: {self.sim.tick_count}", sx, 12)
        self._text(f"Rain: {self.sim.weather.rain:.2f}", sx, 34)
        self._text(f"Drought: {self.sim.weather.drought_ticks}", sx, 56)
        s = self.sim.stock.current
        self._text("Stockpile:", sx, 92)
        self._text(f" wood {s.wood:7.1f}", sx, 114)
        self._text(f" grain{s.grain:7.1f}", sx, 136)
        self._text(f" fish {s.fish:7.1f}", sx, 158)
        self._text(f"[Space] Pause/Run   [N] Step", sx, self.h-36)
        pg.display.flip()

    def _text(self, msg:str, x:int, y:int):
        self.screen.blit(self.font.render(msg, True, (230,230,230)), (x,y))

    def loop(self):
        clock = pg.time.Clock()
        while True:
            for e in pg.event.get():
                if e.type == pg.QUIT:
                    pg.quit(); return
                if e.type == pg.KEYDOWN:
                    if e.key == pg.K_SPACE: self.paused = not self.paused
                    if e.key == pg.K_n: self.sim.step()
            if not self.paused:
                self.sim.step()
            self.draw()
            clock.tick(10)  # ~10 ticks/sec
