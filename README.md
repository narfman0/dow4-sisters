# Sisters of Battle for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Sisters of Battle** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** Art for all 36 models has been built once and reviewed (build logs, contact sheets, unit pictures, one in-game showcase that photographed 25 of them). Seven models wait for a rebuild after table fixes; the large turret is untextured until a converter fix; three buildings and four unit models have not been seen in the game yet. Names and sizes follow what is actually drawn. Voices are built but not yet listened to in the game.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Canoness | `unit_spm_phoboscptuniq_default` | Commander of the order (Phobos Captain rules). |
| Confessor | `unit_spm_chaplainuniq_default` | Preacher who drives the faithful on (Chaplain rules). |
| Living Saint | `unit_spm_chflibruniq_default` | Miracle of the battlefield (Chief Librarian rules). |
| Palatine | `unit_spm_termcptuniq_default` | Veteran field commander (Terminator Captain rules). |

## Units

| Sisters of Battle | Space Marines unit it is a twin of |
|---|---|
| Dominion Squad | `unit_spm_infiltrat*` |
| Battle Sister Squad | `unit_spm_intercessor*` |
| Flamer Sisters | `unit_spm_infernus*` |
| Sisters Repentia | `unit_spm_asintercessor*` |
| Seraphim Squad | `unit_spm_asintjumppack*` |
| Celestian Squad | `unit_spm_bladeguard*` |
| Heavy Bolter Retributors | `unit_spm_eliminator*` |
| Melta Retributors | `unit_spm_eradic*` |
| Legatines | `unit_spm_terminator*` |
| Arco-flagellants | `unit_spm_outrider*` |
| Penitent Engine | `unit_spm_dreadnoughtrdm*` |
| Vanguard Penitent Engine | `unit_spm_invictor*` |
| Immolator | `unit_spm_gladiator_reaper*` |
| Exorcist | `unit_spm_gladiator_valiant*` |
| Incarcerator | `unit_spm_repulsorexec*` |
| Archangel | `unit_spm_primarch*` |
| Canoness | `unit_spm_phoboscptuniq*` |
| Confessor | `unit_spm_chaplainuniq*` |
| Living Saint | `unit_spm_chflibruniq*` |
| Palatine | `unit_spm_termcptuniq*` |

## Buildings

| Sisters of Battle | Space Marines building it is a twin of |
|---|---|
| Ecclesiarchal Chapel | `bdg_spm_hq*` |
| Sororitas Convent | `bdg_spm_production1*` |
| Mechanised Bay | `bdg_spm_production2*` |
| Holy Reliquary | `bdg_spm_production3*` |
| Sanctuary | `bdg_spm_researchcenter*` |
| Shrine of the Saint | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Inferno Turret | `bdg_spm_turretsmall*` |
| Heavy Flamer Emplacement | `bdg_spm_turretlarge*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/sob/`.
3. Pick **Sisters of Battle** in the skirmish lobby's faction list.

## Better models, if you own Battlesector

`python better_models.py` replaces 17 of the 23 unit models (Mistress, Legatine, Confessor, Living Saint, Arch Angel, Incarcerator and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector and its Sisters of Battle DLC. It finds both games through
Steam (and offers to open Steam's install window if Battlesector is missing), asks before it does anything, and puts the
models into this pack's `models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models
back. It needs Python 3 and [dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

Nothing of Battlesector is in this repository. Its licence (section 3.4 of the End Users Agreement in its folder) does not
allow copying or reusing its content, so using this is your decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
