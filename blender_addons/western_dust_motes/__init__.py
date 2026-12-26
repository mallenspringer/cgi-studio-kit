"""CGI Studio: Western Dust Motes Blender 5.2+ Addon (manual UI + headless API)."""

bl_info = {
    "name": "CGI Studio: Western Dust Motes",
    "author": "CGIStudio",
    "version": (0, 1, 0),
    "blender": (5, 2, 0),
    "location": "View3D > Sidebar > CGI Studio",
    "description": "Deterministic sunlit floating dust motes for dusty saloon & doorway shafts.",
    "category": "Object",
}

import bpy

from . import ops


class CGISTUDIO_OT_spawn_dust_motes(bpy.types.Operator):
    bl_idname = "cgistudio.spawn_dust_motes"
    bl_label = "Spawn Dust Motes"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context: bpy.types.Context) -> set[str]:
        ops.spawn_dust_motes(context.scene, {"count": 80})
        return {"FINISHED"}


class CGISTUDIO_OT_clear_dust_motes(bpy.types.Operator):
    bl_idname = "cgistudio.clear_dust_motes"
    bl_label = "Clear Dust Motes"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context: bpy.types.Context) -> set[str]:
        ops.clear_dust_motes(context.scene)
        return {"FINISHED"}


class CGISTUDIO_PT_dust_motes(bpy.types.Panel):
    bl_label = "Western Dust Motes"
    bl_idname = "CGISTUDIO_PT_dust_motes"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "CGI Studio"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        layout.operator("cgistudio.spawn_dust_motes", icon="PARTICLES")
        layout.operator("cgistudio.clear_dust_motes", icon="TRASH")


_CLASSES = (
    CGISTUDIO_OT_spawn_dust_motes,
    CGISTUDIO_OT_clear_dust_motes,
    CGISTUDIO_PT_dust_motes,
)


def register() -> None:
    for cls in _CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(_CLASSES):
        bpy.utils.unregister_class(cls)
