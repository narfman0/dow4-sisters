"""The Sisters' buildings in the pack (dow4-factions tools/remake/addstages_install.py): ids, stages, light and incense. Places: metres, (x, y with the front at -y, z above the ground)."""
INCENSE, STEAM = "4d2f00a6a60954548870237054c90f07", "4aef9b025c3882f49b5894ef8dc2ba56"


def house(x, front, smoke, size=1.0, lamp=40000, reach=18, z=.3, puff=1.6):
    """Incense while something is made; at the gate a breath of it and the light of the candles on the ground."""
    return [{"when": "make", "effect": INCENSE, "colour": "#e6cf9c greys=0.55", "size": size, "at": smoke},
            {"when": "door", "seconds": 1.5, "effect": STEAM, "form": "light=0", "colour": "#e6cf9c greys=0.4", "size": puff, "at": [(x, front, z), (-x, front, z)]},
            {"when": "door", "seconds": 60, "lamp": {"colour": "#ffb060", "power": lamp, "range": reach}, "at": [(0, front - 2.2, 4.5)]}]


both = lambda x, y, z: [(x, y, z), (-x, y, z)]
ID = "bdg_sob_"
SMALL = {"small": True}
B = {"bld_hq": dict(ids=[ID + "hq*"], stages={"pace": [3, .5], "early": .4}, work=house(4.4, -14.6, both(10.9, -10.9, 16.4), 1.2, 60000, 24, puff=2)),
     "bld_convent": dict(ids=[ID + "production1*"], stages={"pace": [3, .5], "early": .5}, work=house(3.4, -8.3, both(2.9, -5.2, 12.2), .8)),
     "bld_mechanised_bay": dict(ids=[ID + "production2*"], stages={"pace": [3, .5], "early": .9}, work=house(4.3, -9.2, both(5.9, 5.2, 9.0), 1.2, 60000, 22, puff=2.2)),
     "bld_reliquary": dict(ids=[ID + "production3*"], stages={"pace": [3, .5], "early": .4}, work=house(3.6, -10.4, both(3.1, -7.0, 14.2), .8)),
     "bld_sanctuary": dict(ids=[ID + "researchcenter*"], stages={"pace": [2, 2]}),
     "bld_shrine": dict(ids=[ID + "redeployment*"], stages={"pace": [2, 1]}),
     "bld_listening_post": dict(ids=[ID + "listeningpost_s1*"], **SMALL), "bld_listening_post_2": dict(ids=[ID + "listeningpost_s2*"], **SMALL),
     "bld_listening_post_3": dict(ids=[ID + "listeningpost_s3*"], **SMALL),
     "bld_generator": dict(ids=[ID + "powergenerator*"], stages={"pace": [2, .4]}, **SMALL), "bld_power_node": dict(ids=[ID + "powernode*"], stages={"pace": [2, .4]}, **SMALL),
     "bld_turret_small": dict(ids=[ID + "turretsmall*"], **SMALL), "bld_turret_large": dict(ids=[ID + "turretlarge*"], **SMALL)}
