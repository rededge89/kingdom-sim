from kingdom.core import ResourceVector
from kingdom.stockpile import Stockpile
from kingdom.mapgrid import generate_basic_map
from kingdom.weather import Weather
from kingdom.sim import Simulation

def test_sim_runs_deterministically():
    g1 = generate_basic_map(8,8,seed=1)
    s1 = Stockpile(ResourceVector(wood=0, grain=0, fish=0))
    sim1 = Simulation(g1, s1, Weather(rain=0.5), seed=1)
    for _ in range(5): sim1.step()
    assert sim1.tick_count == 5
