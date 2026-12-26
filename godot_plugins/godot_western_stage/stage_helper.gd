extends RefCounted
## Reusable Godot 4.7+ Western stage lighting, atmosphere, and camera helpers.

static func focal_length_to_fov_deg(focal_length_mm: float, sensor_height_mm: float = 20.25) -> float:
	var f: float = maxf(1.0, focal_length_mm)
	return rad_to_deg(2.0 * atan(sensor_height_mm / (2.0 * f)))


static func apply_saloon_atmosphere(parent: Node, params: Dictionary = {}) -> void:
	var exposure: float = float(params.get("exposure", 0.0))
	var rim_boost: float = float(params.get("rim_boost", 1.3))
	var fog_density: float = float(params.get("fog_density", 0.015))

	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.045, 0.038, 0.032)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.18, 0.14, 0.11)
	env.ambient_light_energy = 0.65
	env.tonemap_mode = Environment.TONE_MAPPER_ACES
	env.tonemap_exposure = pow(2.0, exposure)
	env.fog_enabled = fog_density > 0.0001
	env.fog_light_color = Color(0.55, 0.44, 0.34)
	env.fog_density = fog_density

	var we := WorldEnvironment.new()
	we.name = "CGI_WorldEnvironment"
	we.environment = env
	parent.add_child(we)

	# Cool doorway shaft spotlight
	var shaft := SpotLight3D.new()
	shaft.name = "CGI_DoorwayShaft"
	shaft.light_color = Color(0.82, 0.90, 1.0)
	shaft.light_energy = 4.2 * rim_boost
	shaft.spot_range = 18.0
	shaft.spot_angle = 36.0
	shaft.shadow_enabled = true
	parent.add_child(shaft)
	shaft.position = Vector3(0.0, 2.8, -7.2)
	shaft.look_at(Vector3(0.0, 0.9, 0.5), Vector3.UP)

	# Warm practical bar lantern
	var lantern := OmniLight3D.new()
	lantern.name = "CGI_BarLanternKey"
	lantern.light_color = Color(1.0, 0.68, 0.36)
	lantern.light_energy = 3.2
	lantern.omni_range = 9.0
	lantern.shadow_enabled = true
	lantern.position = Vector3(2.2, 2.3, 1.5)
	parent.add_child(lantern)

	# Subtle warm fill
	var fill := OmniLight3D.new()
	fill.name = "CGI_RoomLanternFill"
	fill.light_color = Color(1.0, 0.76, 0.48)
	fill.light_energy = 1.6
	fill.omni_range = 10.0
	fill.position = Vector3(-3.0, 2.5, 0.8)
	parent.add_child(fill)


static func setup_stage_camera(
	parent: Node,
	pos: Vector3,
	target: Vector3,
	params: Dictionary = {},
) -> Camera3D:
	var cam := Camera3D.new()
	cam.name = "CGI_StageCamera"
	cam.fov = focal_length_to_fov_deg(float(params.get("focal_length_mm", 35.0)))
	cam.near = 0.05
	cam.far = 200.0
	parent.add_child(cam)
	cam.position = pos
	cam.look_at(target, Vector3.UP)
	cam.current = true
	return cam
