"""CGI Studio Cinematography Blender 5.2+ Addon (manual UI + headless API)."""

bl_info = {
    "name": "CGI Studio: Cinematography & Western Lighting",
    "author": "CGIStudio",
    "version": (0, 1, 0),
    "blender": (5, 2, 0),
    "location": "View3D > Sidebar > CGI Studio",
    "description": "Director-friendly lens/DOF, handheld motion, motivated lighting rigs, and AgX presets.",
    "category": "Camera",
}

import bpy

from . import ops


class CGISTUDIO_OT_apply_western_rig(bpy.types.Operator):
    bl_idname = "cgistudio.apply_western_rig"
    bl_label = "Apply Western Saloon Lighting"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context: bpy.types.Context) -> set[str]:
        ops.apply_lighting_rig(context.scene, {"preset": "western_saloon"})
        ops.apply_agx_grade(context.scene, {"look": "AgX - Medium High Contrast", "exposure": 0.0})
        return {"FINISHED"}


class CGISTUDIO_OT_add_steadicam(bpy.types.Operator):
    bl_idname = "cgistudio.add_steadicam"
    bl_label = "Add Steadicam Motion"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context: bpy.types.Context) -> set[str]:
        if context.scene.camera is None:
            self.report({"WARNING"}, "No active camera in scene.")
            return {"CANCELLED"}
        ops.add_handheld_shake(context.scene, context.scene.camera, {"style": "steadicam"})
        return {"FINISHED"}


class CGISTUDIO_PT_cinematography(bpy.types.Panel):
    bl_label = "Cinematography"
    bl_idname = "CGISTUDIO_PT_cinematography"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "CGI Studio"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        layout.operator("cgistudio.apply_western_rig", icon="LIGHT_SPOT")
        layout.operator("cgistudio.add_steadicam", icon="CAMERA_DATA")


_CLASSES = (
    CGISTUDIO_OT_apply_western_rig,
    CGISTUDIO_OT_add_steadicam,
    CGISTUDIO_PT_cinematography,
)


def register() -> None:
    for cls in _CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(_CLASSES):
        bpy.utils.unregister_class(cls)
