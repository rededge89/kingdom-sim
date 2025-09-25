from __future__ import annotations
from dataclasses import dataclass
from .core import ResourceVector

@dataclass
class Stockpile:
    current:ResourceVector

    def try_reserve(self, cost:ResourceVector)->bool:
        if not cost.fits_in(self.current): return False
        self.current = self.current.sub(cost)
        return True

    def add(self, delta:ResourceVector)->None:
        self.current = self.current.add(delta)
