"""Headless-safe sunlit floating dust motes generator for Blender 5.2+."""

from __future__ import annotations

import math
import random
from typing import Any

import bmesh
import bpy


COLLECTION_NAME = "CGI_DustMotes"
MATERIAL_NAME = "CGI_DustMote_Mat"


def _ensure_collection(scene: bpy.types.Scene, name: str) -> bpy.types.Collection:
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        scene.collection.children.link(col)
    elif col.name not in scene.collection.children:
        scene.collection.children.link(col)
    return col


def clear_dust_motes(scene: bpy.types.Scene, params: dict[str, Any] | None = None) -> dict[str, Any]:
    """Remove all objects from the CGI_DustMotes collection."""
    _ = (scene, params)
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col is None:
        return {"removed": 0}
    removed = 0
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
        removed += 1
    bpy.data.collections.remove(col)
    return {"removed": removed}


def _get_or_create_material(emission_strength: float) -> bpy.types.Material:
    mat = bpy.data.materials.get(MATERIAL_NAME)
    if mat is None:
        mat = bpy.data.materials.new(name=MATERIAL_NAME)
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = (1.0, 0.90, 0.72, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.25
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (1.0, 0.84, 0.56, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
        if "Alpha" in bsdf.inputs:
            bsdf.inputs["Alpha"].default_value = 0.65
    return mat


def spawn_dust_motes(scene: bpy.types.Scene, params: dict[str, Any] | None = None) -> dict[str, Any]:
    """Create or replace seeded animated sunlit dust motes inside the saloon volume."""
    cfg = params or {}
    count = max(1, min(500, int(cfg.get("count", 80))))
    size = max(0.002, min(0.1, float(cfg.get("size", 0.014))))
    drift_speed = float(cfg.get("drift_speed", 0.18))
    emission_strength = float(cfg.get("emission_strength", 2.5))
    seed = int(cfg.get("seed", 42))

    clear_dust_motes(scene)
    col = _ensure_collection(scene, COLLECTION_NAME)
    mat = _get_or_create_material(emission_strength)

    # Single shared low-poly icosphere mesh keeps VRAM tiny on GTX 1660 Ti
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    shared_mesh = bpy.data.meshes.new("CGI_DustMote_SharedMesh")
    bm.to_mesh(shared_mesh)
    bm.free()
    shared_mesh.materials.append(mat)

    rng = random.Random(seed)
    f_start = max(1, int(scene.frame_start))
    f_end = max(f_start + 1, int(scene.frame_end))

    for i in range(count):
        x0 = rng.uniform(-2.2, 2.2)
        y0 = rng.uniform(-5.2, 1.8)
        z0 = rng.uniform(0.25, 2.8)
        s = size * rng.uniform(0.55, 1.45)

        obj = bpy.data.objects.new(f"DustMote_{i:03d}", shared_mesh)
        obj.scale = (s, s, s)
        obj.location = (x0, y0, z0)
        col.objects.link(obj)

        obj.keyframe_insert(data_path="location", frame=f_start)
        swirl_x = x0 + math.sin(i * 1.7) * drift_speed * 0.6
        swirl_y = y0 + math.cos(i * 2.3) * drift_speed * 0.5
        obj.location = (swirl_x, swirl_y, z0 + drift_speed)
        obj.keyframe_insert(data_path="location", frame=f_end)

    return {"collection": COLLECTION_NAME, "count": count, "seed": seed}
