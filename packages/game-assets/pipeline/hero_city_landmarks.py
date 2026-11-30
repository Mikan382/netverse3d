import json
from math import cos, pi, sin
from pathlib import Path

from hero_kit import HeroPart, smooth_table

PROPORTIONS = json.loads(Path(__file__).with_name('landmark-proportions.json').read_text(encoding='utf-8'))
SHAFT_BASE = PROPORTIONS['shaftBase']
CRESCENT = PROPORTIONS['crescent']
BUNDLED = PROPORTIONS['bundled']


def ellipse(z, cx, cy, rx, ry, segments):
    return [
        (cx + rx * cos(2 * pi * i / segments), cy + ry * sin(2 * pi * i / segments), z)
        for i in range(segments)
    ]


def crescent_section(z):
    columns = [tuple((ring[0], ring[i]) for ring in CRESCENT['profile']) for i in range(1, 5)]
    cx, cy, rx, ry = (smooth_table(column, z) for column in columns)
    return cx, cy, rx, ry


def build_crescent_shaft(low=False):
    part = HeroPart('crescent_shaft_a_low' if low else 'crescent_shaft_a')
    segments = 12 if low else 48
    rings = [ellipse(z - SHAFT_BASE, cx, cy, rx, ry, segments)
             for z, cx, cy, rx, ry in CRESCENT['profile']]
    cx, cy = CRESCENT['roofCenter']
    rx, ry = CRESCENT['roofRadii']
    rings.append([(cx + rx * cos(2 * pi * i / segments),
                   cy + ry * sin(2 * pi * i / segments),
                   CRESCENT['roofMeanHeight'] - SHAFT_BASE - CRESCENT['roofSlope'] * cos(2 * pi * i / segments))
                  for i in range(segments)])
    part.loft(rings, lambda _r, _c: 'wall', levels=0, smooth=True)
    deck_height = CRESCENT['helipadHeight']
    body_cx, _, body_rx, _ = crescent_section(deck_height)
    radius = CRESCENT['helipadDiameter'] / 2
    deck_cx = body_cx + body_rx + CRESCENT['helipadProjection'] - radius
    deck = [(deck_height - CRESCENT['helipadDepth'], radius - 2), (deck_height, radius)]
    part.loft([ellipse(z - SHAFT_BASE, deck_cx, 0, r, r, segments) for z, r in deck],
              lambda _r, _c: 'wall', levels=0, smooth=False)
    if not low:
        for y in (-6, 6):
            part.tube([(body_cx + body_rx - 4, y, deck_height - SHAFT_BASE - 9),
                       (deck_cx + 6, y, deck_height - SHAFT_BASE - CRESCENT['helipadDepth'])],
                      0.6, 'wall', sides=4)
    return part


def build_bundled_shaft(low=False):
    part = HeroPart('bundled_shaft_a_low' if low else 'bundled_shaft_a')
    grid = BUNDLED['grid']
    for row, heights in enumerate(BUNDLED['setbackHeights']):
        for column, height in enumerate(heights):
            if height == 0:
                continue
            x0, x1 = grid[column:column + 2]
            y0, y1 = grid[row:row + 2]
            if low:
                ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
                part.loft([[(x, y, z) for x, y in ring] for z in (0, height - SHAFT_BASE)],
                          lambda _r, _c: 'wall', levels=0, smooth=False)
            else:
                part.slab((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2,
                          0.15, [(0, 0, 'wall'), (height - SHAFT_BASE, 0, 'wall')], corner=1)
    cx, cy = BUNDLED['spireCenter']
    rings = [[(cx - width / 2, cy - width / 2, z - SHAFT_BASE),
              (cx + width / 2, cy - width / 2, z - SHAFT_BASE),
              (cx + width / 2, cy + width / 2, z - SHAFT_BASE),
              (cx - width / 2, cy + width / 2, z - SHAFT_BASE)]
             for z, width in BUNDLED['spire']]
    part.loft(rings, lambda _r, _c: 'wall', levels=0, smooth=False)
    return part


def build_podium(name, width, depth, door_width, corner_radius):
    part = HeroPart(name)
    part.rounded_box((0, -4, 0.18), (width + 14, depth + 16, 0.36), 'floor', radius=0.15)
    part.slab(0, 0, width / 2, depth / 2, corner_radius, [
        (0.34, 0, 'wall'), (4.28, 0, 'wall'), (4.5, 0.2, 'top'),
    ])
    entrance_y = -depth / 2
    part.rounded_box((0, entrance_y + 0.15, 2.39), (door_width, 0.5, 3.1), 'metal', radius=0.12)
    part.rounded_box((0, entrance_y - 1.98, 3.46), (door_width + 2.4, 4.6, 0.54), 'trim', radius=0.12)
    stairs = [(entrance_y - 2.4, 0.35), (entrance_y + 0.1, 0.35), (entrance_y + 0.1, 0.84)]
    for index in reversed(range(3)):
        edge = entrance_y - 2.4 + index * 0.8
        stairs.extend([(edge, 0.52 + index * 0.16), (edge, 0.36 + index * 0.16)])
    stairs.pop()
    stair_half_width = door_width / 2 + 0.8
    part.prism_x(stairs, -stair_half_width, stair_half_width, 'top')
    for x in (-door_width / 2, door_width / 2):
        part.rounded_box((x, entrance_y - 0.12, 2.11), (0.3, 0.35, 2.54), 'metal', radius=0.06)
    part.rounded_box((0, entrance_y - 4.29, 3.48), (door_width + 1.8, 0.09, 0.11), 'strip', radius=0.02)
    return part


def build_landmark_parts():
    return (
        build_crescent_shaft(),
        build_podium('crescent_podium_a', *CRESCENT['podium'], 8, 3.2),
        build_bundled_shaft(),
        build_podium('bundled_podium_a', *BUNDLED['podium'], 10, 0.6),
        build_crescent_shaft(low=True),
        build_bundled_shaft(low=True),
    )
