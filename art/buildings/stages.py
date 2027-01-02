"""What the Sisters' buildings do (dow4-factions tools/remake/staged.py, docs/building-doors.md). Metres of the game, the front where units walk out is -y."""
from staged import *

GLASS = ("glass", "gem")
ROUND = rz(180)


def inner(S):
    S.inside("st_wall", (78, 74, 68))
    S.inside("st_floor", (66, 60, 54))


def banks(S, x, y, turn=14, size=1.0, z=0.0):
    for s, n in ((-1, "ca"), (1, "cb")):
        S.candles(T(s * S.m(x), S.m(y), S.K.lo.z + S.m(z)) @ rz(s * turn), name=n, size=size)


def censers(S, *P, L=2.0):
    for i, p in enumerate(P):
        S.censer((S.m(p[0]), S.m(p[1]), S.K.lo.z + S.m(p[2])), L=L, name=f"censer{i}")


def hq(S):
    inner(S)
    S.panes(GLASS)
    S.gate(pointed(6.5, 10.1, 5.0, .25), -12.7, -12.7, -11.6, 1.5, floor=.3, how="swing", seconds=.65, jamb=-12.0, ribs=4)
    banks(S, 6.0, -15.6, size=1.15)
    S.scaffold(14.4, 14.4, 15.5, gap=4.6, out=.9, lift=3.8)
    S.done(n=12, bands=5)


def convent(S):
    S.move(ROUND); inner(S)
    S.panes(GLASS)
    S.gate(pointed(5.0, 7.3, 3.9, .3), -8.25, -7.0, -5.6, 2.6, floor=.35, step=1.1, how="swing", seconds=.6, jamb=-6.0)
    banks(S, 4.6, -9.6, size=.9)
    S.scaffold(7.4, 7.6, 9, gap=3.6)
    S.done()


def bay(S):
    """The engines are taller than the bay: its roof doors open, the gate sinks, a ramp leads down."""
    inner(S)
    S.panes(GLASS)
    m, g = S.m, S.K.lo.z
    S.hatches(m(7.0), m(-5.6), m(5.6), g + m(5.3), g + m(7.4), seconds=.8)
    S.gate(port(7.0, 6.35, 0, .02), -7.4, -7.4, -5.6, 5.6, floor=2.5, seconds=.6, roof=False, top=5.3, ramp=(-7.45, -11.2), ground=False, jamb=-5.9, ribs=4)
    S.ground(m(6.9), g + m(2.52), m(-7.45), m(5.6), m(-11.2), "st_floor")
    banks(S, 5.6, -9.9)
    S.scaffold(12.4, 9.4, 9, gap=4.2, lift=3)
    S.done()


def reliquary(S):
    S.move(ROUND); inner(S)
    S.move(scale(1.18, 1.0, 1.0))
    S.panes(GLASS)
    S.gate(port(4.9, 6.9, 1.2, .3), -10.65, -8.4, -6.2, 2.5, floor=.6, step=1.2, how="swing", seconds=.6, jamb=-6.9)
    banks(S, 4.6, -10.4, size=.9)
    S.scaffold(9.2, 10.6, 9, gap=4)
    S.done()


def plain(x=0, y=0, h=0, candles=None, turn=False, glass=GLASS, **k):
    def fn(S):
        if turn:
            S.move(ROUND)
        S.panes(glass)
        if x:
            S.scaffold(x, y, h, gap=k.pop("gap", 3.2))
        if candles:
            S.candles(T(0, S.m(candles[0]), S.K.lo.z), name="ca", size=candles[1], study=True)
        S.done(**k)
    return fn


MODELS = {"bld_hq": (22, hq), "bld_convent": (15, convent), "bld_mechanised_bay": (10, bay), "bld_reliquary": (15, reliquary), "bld_sanctuary": (12, plain(7.7, 8.6, 7.5)),
          "bld_shrine": (12, plain(4.1, 3.4, 8, candles=(-5.4, .9))), "bld_listening_post": (8, plain()), "bld_listening_post_2": (8, plain()), "bld_listening_post_3": (8, plain()),
          "bld_generator": (8, plain(candles=(-3.0, .6))), "bld_power_node": (8, plain(candles=(-2.7, .6))), "bld_turret_small": (2.0, plain()), "bld_turret_large": (2.4, plain(candles=(-4.3, .6)))}
