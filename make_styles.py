"""Build ente-light.json and ente-dark.json from positron.json.

Run:  python3 make_styles.py
Only colours, fonts and the start position change. Every layer, filter
and zoom rule stays exactly as in the Positron base so the map keeps
working against the OpenFreeMap tiles.
"""
import json, copy

BASE = json.load(open("positron.json"))

# Kolkata, zoomed to the city.
START = {"center": [88.3639, 22.5726], "zoom": 12.2}

# Ente app palette (mobile/apps/photos/lib/theme/colors.dart)
LIGHT = {
    "background":        "rgb(244,244,244)",   # backgroundColour
    "residential":       "rgb(238,238,238)",
    "park":              "rgb(231,246,233)",   # greenLight
    "wood":              "rgb(222,240,226)",
    "water":             "rgb(212,219,222)",
    "building":          "rgb(236,236,236)",
    "building_outline":  "rgb(226,226,226)",
    "road_minor":        "rgb(255,255,255)",
    "road_major":        "rgb(255,255,255)",
    "road_major_casing": "rgb(221,221,221)",   # strokeSolidFaint
    "motorway":          "rgb(255,255,255)",
    "motorway_casing":   "rgb(210,210,210)",
    "path":              "rgb(230,230,230)",
    "rail":              "rgb(221,221,221)",
    "rail_dash":         "rgb(244,244,244)",
    "boundary":          "rgba(0,0,0,0.18)",
    "text":              "rgb(0,0,0)",         # textBase
    "text_muted":        "rgba(0,0,0,0.6)",    # textMuted
    "text_faint":        "rgba(0,0,0,0.45)",
    "halo":              "rgba(244,244,244,0.9)",
    "water_text":        "rgba(0,0,0,0.4)",
}
DARK = {
    "background":        "rgb(22,22,22)",      # backgroundColour dark
    "residential":       "rgb(27,27,27)",      # backgroundElevated
    "park":              "rgb(27,36,29)",
    "wood":              "rgb(24,31,26)",
    "water":             "rgb(12,12,12)",
    "building":          "rgb(33,33,33)",
    "building_outline":  "rgb(40,40,40)",
    "road_minor":        "rgb(38,38,38)",
    "road_major":        "rgb(50,50,50)",
    "road_major_casing": "rgb(28,28,28)",
    "motorway":          "rgb(62,62,62)",
    "motorway_casing":   "rgb(30,30,30)",
    "path":              "rgb(32,32,32)",
    "rail":              "rgb(42,42,42)",
    "rail_dash":         "rgb(22,22,22)",
    "boundary":          "rgba(255,255,255,0.18)",
    "text":              "rgb(255,255,255)",
    "text_muted":        "rgba(255,255,255,0.7)",
    "text_faint":        "rgba(255,255,255,0.5)",
    "halo":              "rgba(22,22,22,0.9)",
    "water_text":        "rgba(255,255,255,0.4)",
}

# layer id -> (paint key, palette key)
PAINT = {
    "background": [("background-color", "background")],
    "park": [("fill-color", "park")],
    "water": [("fill-color", "water")],
    "landcover_ice_shelf": [("fill-color", "background")],
    "landcover_glacier": [("fill-color", "background")],
    "landuse_residential": [("fill-color", "residential")],
    "landcover_wood": [("fill-color", "wood")],
    "waterway": [("line-color", "water")],
    "building": [("fill-color", "building"), ("fill-outline-color", "building_outline")],
    "tunnel_motorway_casing": [("line-color", "motorway_casing")],
    "tunnel_motorway_inner": [("line-color", "road_minor")],
    "aeroway-taxiway": [("line-color", "road_minor")],
    "aeroway-runway-casing": [("line-color", "road_major_casing")],
    "aeroway-area": [("fill-color", "road_major")],
    "aeroway-runway": [("line-color", "road_major")],
    "road_area_pier": [("fill-color", "background")],
    "road_pier": [("line-color", "background")],
    "highway_path": [("line-color", "path")],
    "highway_minor": [("line-color", "road_minor")],
    "highway_major_casing": [("line-color", "road_major_casing")],
    "highway_major_inner": [("line-color", "road_major")],
    "highway_major_subtle": [("line-color", "road_major_casing")],
    "highway_motorway_casing": [("line-color", "motorway_casing")],
    "highway_motorway_inner": [("line-color", "motorway")],
    "highway_motorway_subtle": [("line-color", "motorway_casing")],
    "highway_motorway_bridge_casing": [("line-color", "motorway_casing")],
    "highway_motorway_bridge_inner": [("line-color", "motorway")],
    "railway_transit": [("line-color", "rail")],
    "railway_transit_dashline": [("line-color", "rail_dash")],
    "railway_service": [("line-color", "rail")],
    "railway_service_dashline": [("line-color", "rail_dash")],
    "railway": [("line-color", "rail")],
    "railway_dashline": [("line-color", "rail_dash")],
    "boundary_3": [("line-color", "boundary")],
    "boundary_2": [("line-color", "boundary")],
    "boundary_disputed": [("line-color", "boundary")],
    "waterway_line_label": [("text-color", "water_text"), ("text-halo-color", "halo")],
    "water_name_point_label": [("text-color", "water_text"), ("text-halo-color", "halo")],
    "water_name_line_label": [("text-color", "water_text"), ("text-halo-color", "halo")],
    "highway-name-path": [("text-color", "text_faint"), ("text-halo-color", "halo")],
    "highway-name-minor": [("text-color", "text_faint"), ("text-halo-color", "halo")],
    "highway-name-major": [("text-color", "text_muted"), ("text-halo-color", "halo")],
    "airport": [("text-color", "text_muted"), ("text-halo-color", "halo")],
    "label_other": [("text-color", "text_muted"), ("text-halo-color", "halo")],
    "label_village": [("text-color", "text_muted"), ("text-halo-color", "halo")],
    "label_town": [("text-color", "text"), ("text-halo-color", "halo")],
    "label_state": [("text-color", "text_muted"), ("text-halo-color", "halo")],
    "label_city": [("text-color", "text"), ("text-halo-color", "halo")],
    "label_city_capital": [("text-color", "text"), ("text-halo-color", "halo")],
    "label_country_3": [("text-color", "text"), ("text-halo-color", "halo")],
    "label_country_2": [("text-color", "text"), ("text-halo-color", "halo")],
    "label_country_1": [("text-color", "text"), ("text-halo-color", "halo")],
}

def build(name, pal):
    s = copy.deepcopy(BASE)
    s["name"] = name
    s.update(START)
    for layer in s["layers"]:
        for key, pkey in PAINT.get(layer["id"], []):
            layer.setdefault("paint", {})[key] = pal[pkey]
        # Positron uses a few hard-coded halo widths that look heavy on a tinted bg
        if layer["type"] == "symbol":
            layer.setdefault("paint", {})["text-halo-width"] = 1.2
    return s

for fname, title, pal in [("ente-light.json", "Ente Light", LIGHT),
                          ("ente-dark.json", "Ente Dark", DARK)]:
    json.dump(build(title, pal), open(fname, "w"), indent=2)
    print("wrote", fname)
