import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hero_kit import MATERIAL_ORDER, anchor, bake_isolated, finish_hero
from hero_towers import build_tower_parts
from hero_tower_housing import build_housing_parts


def main():
    output = sys.argv[sys.argv.index('--') + 1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    materials = [bpy.data.materials.new(name) for name in MATERIAL_ORDER]
    for material in materials:
        material.use_nodes = True
    built = {part.name: finish_hero(part, scene.collection, materials)
             for part in (*build_tower_parts(), *build_housing_parts())}
    for name, ob in built.items():
        height = 1.1 if 'terrace' in name else 4
        anchor(ob, 'collision_main', scene.collection, (0, 0, height / 2), (2, 2, height / 2))
    bake_isolated(scene, scene.collection, built, materials[0], 'tower-parts-lightmap', 0.5,
                  ground_for=lambda name: 'shop' in name or 'lobby' in name)
    bpy.ops.wm.save_as_mainfile(filepath=output, compress=True)


main()
