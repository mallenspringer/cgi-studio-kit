"""Headless-safe cinematography helpers for Blender 5.2+.

All functions operate via explicit bpy.data/scene arguments without relying on
VIEW_3D context overrides, so they run identically in --background renders and
interactive Blender UI panels.
"""

from __future__ import annotations

import math
from typing import Any

import bpy


def _ensure_collection(scene: bpy.types.Scene, name: str) -> bpy.types.Collection:
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        scene.collection.children.link(col)
    elif col.name not in scene.collection.children:
        scene.collection.children.link(col)
    return col


def _upsert_light(
    collection: bpy.types.Collection,
    name: str,
    light_type: str,
    location: tuple[float, float, float],
    rotation_deg: tuple[float, float, float],
    energy: float,
    color: tuple[float, float, float],
    size: float = 1.0,
    spot_size_deg: float = 45.0,
) -> bpy.types.Object:
    obj = bpy.data.objects.get(name)
    if obj is None or obj.type != "LIGHT":
        light_data = bpy.data.lights.new(name=f"{name}_Data", type=light_type)
        obj = bpy.data.objects.new(name=name, object_data=light_data)
        collection.objects.link(obj)
    else:
        obj.data.type = light_type
        if obj.name not in collection.objects:
            collection.objects.link(obj)

    obj.location = location
    obj.rotation_euler = tuple(math.radians(a) for a in rotation_deg)
    obj.data.energy = energy
    obj.data.color = color
    if light_type == "AREA":
        obj.data.size = size
    elif light_type == "SPOT":
        obj.data.spot_size = math.radians(spot_size_deg)
        obj.data.spot_blend = 0.35
        obj.data.shadow_soft_size = max(0.05, size * 0.2)
    elif light_type == "POINT":
        obj.data.shadow_soft_size = max(0.05, size * 0.25)
    return obj


def configure_camera(
    scene: bpy.types.Scene,
    camera_obj: bpy.types.Object | None = None,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Configure full-frame focal length, DOF, and optional Dutch roll."""
    cfg = params or {}
    cam = camera_obj or scene.camera
    if cam is None or cam.type != "CAMERA":
        raise ValueError("No active camera object found in scene.")

    cam_data = cam.data
    cam_data.sensor_width = 36.0
    cam_data.lens = float(cfg.get("focal_length_mm", 50.0))
    cam_data.dof.use_dof = bool(cfg.get("use_dof", True))
    cam_data.dof.aperture_fstop = float(cfg.get("fstop", 2.8))

    focus_target_name = cfg.get("focus_object_name")
    if focus_target_name and focus_target_name in bpy.data.objects:
        cam_data.dof.focus_object = bpy.data.objects[focus_target_name]
    else:
        cam_data.dof.focus_object = None
        focus_dist = cfg.get("focus_distance")
        if focus_dist is not None:
            cam_data.dof.focus_distance = float(focus_dist)

    dutch_deg = float(cfg.get("dutch_roll_deg", 0.0))
    if abs(dutch_deg) > 1e-4:
        cam.rotation_euler[1] = math.radians(dutch_deg)

    return {
        "camera": cam.name,
        "focal_length_mm": cam_data.lens,
        "fstop": cam_data.dof.aperture_fstop,
        "use_dof": cam_data.dof.use_dof,
    }


def add_handheld_shake(
    scene: bpy.types.Scene,
    camera_obj: bpy.types.Object | None = None,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Attach organic F-Curve noise modifiers to camera rotation channels."""
    cfg = params or {}
    cam = camera_obj or scene.camera
    if cam is None or cam.type != "CAMERA":
        raise ValueError("No active camera object found in scene.")

    style = str(cfg.get("style", "steadicam"))
    defaults = {
        "steadicam": (0.006, 28.0),
        "handheld": (0.016, 18.0),
        "tense": (0.028, 10.0),
    }
    base_strength, base_scale = defaults.get(style, (0.008, 24.0))
    strength = float(cfg.get("strength", base_strength))
    scale_frames = float(cfg.get("scale_frames", base_scale))

    if cam.animation_data is None:
        cam.animation_data_create()
    if cam.animation_data.action is None:
        cam.animation_data.action = bpy.data.actions.new(name=f"{cam.name}_HandheldAction")

    cam.keyframe_insert(data_path="rotation_euler", frame=scene.frame_start)

    action = cam.animation_data.action
    fcurves = getattr(action, "fcurves", None)
    if fcurves is None and hasattr(action, "layers"):
        # Blender 4.4+/5.x layered Action fallback: access first channelbag fcurves
        fcurves = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in getattr(strip, "channelbags", []):
                    fcurves.extend(bag.fcurves)

    modified = 0
    for idx, fc in enumerate(fcurves or []):
        if fc.data_path != "rotation_euler":
            continue
        for mod in list(fc.modifiers):
            if mod.type == "NOISE":
                fc.modifiers.remove(mod)
        mod = fc.modifiers.new(type="NOISE")
        mod.scale = scale_frames
        mod.strength = strength * (0.5 if fc.array_index == 1 else 1.0)
        mod.phase = 17.3 * (idx + 1)
        modified += 1

    return {"camera": cam.name, "style": style, "strength": strength, "fcurves_modified": modified}


def apply_lighting_rig(
    scene: bpy.types.Scene,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create or update a motivated cinematic lighting rig in 'CGI_LightingRig'."""
    cfg = params or {}
    preset = str(cfg.get("preset", "western_saloon"))
    scale = float(cfg.get("intensity_scale", 1.0))
    rim_boost = float(cfg.get("rim_boost", 1.2))
    col = _ensure_collection(scene, "CGI_LightingRig")

    lights_created: list[str] = []
    if preset == "western_saloon":
        # Cool/neutral dusty daylight shaft pouring through batwing saloon doors
        _upsert_light(
            col, "CGI_DoorwayShaft", "SPOT",
            location=(0.0, -7.5, 2.8), rotation_deg=(72.0, 0.0, 0.0),
            energy=1400.0 * scale * rim_boost, color=(0.82, 0.90, 1.0), size=0.8, spot_size_deg=42.0,
        )
        # Warm oil lantern practical near bar
        _upsert_light(
            col, "CGI_BarLanternKey", "POINT",
            location=(2.2, 1.5, 2.3), rotation_deg=(0.0, 0.0, 0.0),
            energy=160.0 * scale, color=(1.0, 0.68, 0.36), size=0.35,
        )
        # Secondary warm practical across room
        _upsert_light(
            col, "CGI_RoomLanternFill", "AREA",
            location=(-3.2, 0.5, 2.6), rotation_deg=(55.0, 0.0, -55.0),
            energy=75.0 * scale, color=(1.0, 0.72, 0.42), size=1.8,
        )
        lights_created = ["CGI_DoorwayShaft", "CGI_BarLanternKey", "CGI_RoomLanternFill"]
    elif preset == "noir_rim":
        _upsert_light(
            col, "CGI_NoirKey", "SPOT",
            location=(3.0, -2.5, 3.2), rotation_deg=(58.0, 0.0, 42.0),
            energy=600.0 * scale, color=(1.0, 0.94, 0.86), size=0.4, spot_size_deg=35.0,
        )
        _upsert_light(
            col, "CGI_NoirRim", "AREA",
            location=(-2.2, 3.0, 2.6), rotation_deg=(65.0, 0.0, -145.0),
            energy=420.0 * scale * rim_boost, color=(0.74, 0.86, 1.0), size=1.2,
        )
        lights_created = ["CGI_NoirKey", "CGI_NoirRim"]
    else:
        _upsert_light(
            col, "CGI_ThreePtKey", "AREA",
            location=(3.5, -3.0, 3.2), rotation_deg=(52.0, 0.0, 45.0),
            energy=450.0 * scale, color=(1.0, 0.95, 0.88), size=2.0,
        )
        _upsert_light(
            col, "CGI_ThreePtFill", "AREA",
            location=(-3.5, -2.5, 2.0), rotation_deg=(65.0, 0.0, -50.0),
            energy=110.0 * scale, color=(0.82, 0.90, 1.0), size=2.8,
        )
        _upsert_light(
            col, "CGI_ThreePtRim", "AREA",
            location=(0.0, 3.8, 2.8), rotation_deg=(62.0, 0.0, 180.0),
            energy=280.0 * scale * rim_boost, color=(1.0, 0.96, 0.90), size=1.4,
        )
        lights_created = ["CGI_ThreePtKey", "CGI_ThreePtFill", "CGI_ThreePtRim"]

    return {"preset": preset, "lights": lights_created}


def apply_agx_grade(
    scene: bpy.types.Scene,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Apply Blender AgX color management and exposure offset."""
    cfg = params or {}
    look = str(cfg.get("look", "AgX - Medium High Contrast"))
    exposure = float(cfg.get("exposure", 0.0))

    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = look
    except TypeError:
        scene.view_settings.look = "None"
    scene.view_settings.exposure = exposure

    return {
        "view_transform": scene.view_settings.view_transform,
        "look": scene.view_settings.look,
        "exposure": scene.view_settings.exposure,
    }


def _set_comp_input(
    node: bpy.types.Node,
    name: str,
    value: Any,
    socket_type: str | None = None,
) -> bool:
    for sock in node.inputs:
        if sock.name != name:
            continue
        if socket_type is not None and sock.type != socket_type:
            continue
        try:
            sock.default_value = value
            return True
        except Exception:
            continue
    return False


def apply_compositor_preset(
    scene: bpy.types.Scene,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Configure a Blender 5.2+ compositor node group for lookdev/final grading.

    Presets: 'none', 'western_warm_cool', 'lantern_bloom', 'western_master', 'noir_contrast'.
    Uses scene.compositing_node_group (Blender 5.2+) and avoids VIEW_3D context.
    """
    cfg = params or {}
    preset = str(cfg.get("preset", "western_master"))
    bloom_strength = float(cfg.get("bloom_strength", 0.28))
    warm_cool_factor = float(cfg.get("warm_cool_factor", 0.42))

    if preset == "none":
        if hasattr(scene, "compositing_node_group"):
            scene.compositing_node_group = None
        if hasattr(scene, "render"):
            scene.render.use_compositing = False
        return {"preset": "none", "enabled": False, "nodes": []}

    ng_name = f"CGI_Comp_{preset}"
    old = bpy.data.node_groups.get(ng_name)
    if old is not None:
        bpy.data.node_groups.remove(old, do_unlink=True)

    ng = bpy.data.node_groups.new(ng_name, "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")

    rl = ng.nodes.new("CompositorNodeRLayers")
    rl.location = (-400, 0)
    last_out = rl.outputs["Image"]
    nodes_created: list[str] = ["CompositorNodeRLayers"]

    if preset in ("western_warm_cool", "western_master", "noir_contrast"):
        cb = ng.nodes.new("CompositorNodeColorBalance")
        cb.location = (-100, 0)
        _set_comp_input(cb, "Type", "Lift/Gamma/Gain")
        if preset == "noir_contrast":
            _set_comp_input(cb, "Factor", min(1.0, warm_cool_factor))
            _set_comp_input(cb, "Lift", (0.94, 0.96, 1.02, 1.0), "RGBA")
            _set_comp_input(cb, "Gamma", (0.96, 0.96, 0.97, 1.0), "RGBA")
            _set_comp_input(cb, "Gain", (1.06, 1.05, 1.03, 1.0), "RGBA")
        else:
            # Subtle cool blue shadows + warm amber lantern highlights
            _set_comp_input(cb, "Factor", min(1.0, warm_cool_factor))
            _set_comp_input(cb, "Lift", (0.95, 0.97, 1.04, 1.0), "RGBA")
            _set_comp_input(cb, "Gamma", (1.01, 1.00, 0.98, 1.0), "RGBA")
            _set_comp_input(cb, "Gain", (1.06, 1.01, 0.93, 1.0), "RGBA")
        ng.links.new(last_out, cb.inputs["Image"])
        last_out = cb.outputs["Image"]
        nodes_created.append("CompositorNodeColorBalance")

    if preset in ("lantern_bloom", "western_master"):
        glare = ng.nodes.new("CompositorNodeGlare")
        glare.location = (180, 0)
        _set_comp_input(glare, "Type", "Fog Glow")
        _set_comp_input(glare, "Quality", "Medium")
        _set_comp_input(glare, "Threshold", 1.15)
        _set_comp_input(glare, "Strength", max(0.0, min(1.0, bloom_strength)))
        _set_comp_input(glare, "Size", 0.55)
        _set_comp_input(glare, "Tint", (1.0, 0.88, 0.72, 1.0), "RGBA")
        ng.links.new(last_out, glare.inputs["Image"])
        last_out = glare.outputs["Image"]
        nodes_created.append("CompositorNodeGlare")

    out = ng.nodes.new("NodeGroupOutput")
    out.location = (440, 0)
    ng.links.new(last_out, out.inputs["Image"])
    nodes_created.append("NodeGroupOutput")

    if hasattr(scene, "compositing_node_group"):
        scene.compositing_node_group = ng
    if hasattr(scene, "render"):
        scene.render.use_compositing = True

    return {"preset": preset, "enabled": True, "node_group": ng.name, "nodes": nodes_created}
