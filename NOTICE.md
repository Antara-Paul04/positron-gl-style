# Credits and licences for the modified styles

This repository is a fork of
[openmaptiles/positron-gl-style](https://github.com/openmaptiles/positron-gl-style).
The original files (`style.json`, `icons/`, `LICENSE.md`) are unchanged. `README.md` has one section added at the top that points to this fork's variants. Part of its editing instructions was removed.

## What was added

| File | What it is |
| --- | --- |
| `positron.json` | The Positron style as published by [OpenFreeMap](https://openfreemap.org) ([hyperknot/openfreemap-styles](https://github.com/hyperknot/openfreemap-styles), MIT), itself a fork of this repository's style. Unmodified. |
| `ente-light.json`, `ente-dark.json` | **Modified versions** of `positron.json`. Only colours, text halo width and the starting position were changed. Layers, filters and zoom rules are as in the original. |
| `make_styles.py` | Script that produces the two modified styles from `positron.json`. |
| `index.html`, `server.py` | A local preview page and a small local file server. |
| `previews/` | Screenshots of the two modified styles. Map data © OpenStreetMap contributors, © OpenMapTiles. |

## Licences that apply to the modified styles

- **Style code:** BSD 3-Clause. Copyright (c) 2024 MapTiler.com & OpenMapTiles contributors, Copyright (c) 2015 CartoDB Inc. See `LICENSE.md`.
- **Style design:** CC-BY 4.0. Derived from "CartoDB Basemaps", designed by Stamen and Paul Norman for CartoDB Inc. (CC-BY 3.0). See `LICENSE.md`.
- **OpenFreeMap's build of the style:** MIT, Copyright (c) 2023 Zsolt Ero.
- **Map data:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
- **Tile schema:** © [OpenMapTiles](https://openmaptiles.org/).
- **Fonts:** Noto Sans, SIL Open Font License 1.1.
- **Icons:** Maki, CC0 1.0.

## Attribution needed when a map uses these styles

Shown in the corner of the map:

> © OpenMapTiles © OpenStreetMap contributors

Reachable from the map or app (for example an About or licences screen):

> Map style derived from Positron by OpenMapTiles and CartoDB, design by Stamen and Paul Norman, CC-BY 4.0.

Tiles in the preview come from the OpenFreeMap public instance, which is free
for commercial use, requires the attribution above, and comes with no uptime
guarantee.
