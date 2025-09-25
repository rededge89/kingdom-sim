from __future__ import annotations
from dataclasses import dataclass
import random

@dataclass
class Weather:
    rain:float = 0.5
    drought_ticks:int = 0

    def step(self, rng:random.Random)->None:
        # simple mean-reverting noise
        self.rain = max(0.0, min(1.0, self.rain + rng.uniform(-0.1, 0.1)))
        if self.rain < 0.3: self.drought_ticks += 1
        else: self.drought_ticks = 0
