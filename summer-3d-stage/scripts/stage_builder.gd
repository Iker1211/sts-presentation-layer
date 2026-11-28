@tool
extends RefCounted

const PixelTex = preload("res://scripts/pixel_tex.gd")


static func _v(x: float, y: float, z: float) -> Vector3:
	return Vector3(x, y, z)


static func add_box(parent: Node, node_name: String, size: Vector3, pos: Vector3, mat: Material, rot_deg: Vector3 = Vector3.ZERO) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	var mesh := BoxMesh.new()
	mesh.size = size
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	mi.rotation_degrees = rot_deg
	parent.add_child(mi)
	return mi


static func add_cyl(parent: Node, node_name: String, r_top: float, r_bot: float, height: float, pos: Vector3, mat: Material, segs: int = 16, rot_deg: Vector3 = Vector3.ZERO) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	var mesh := CylinderMesh.new()
	mesh.top_radius = r_top
	mesh.bottom_radius = r_bot
	mesh.height = height
	mesh.radial_segments = segs
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	mi.rotation_degrees = rot_deg
	parent.add_child(mi)
	return mi


static func add_torus(parent: Node, node_name: String, inner_r: float, outer_r: float, pos: Vector3, mat: Material, rot_deg: Vector3 = Vector3.ZERO, rings: int = 32, ring_segs: int = 12) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	var mesh := TorusMesh.new()
	mesh.inner_radius = inner_r
	mesh.outer_radius = outer_r
	mesh.rings = rings
	mesh.ring_segments = ring_segs
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	mi.rotation_degrees = rot_deg
	parent.add_child(mi)
	return mi


static func add_sphere(parent: Node, node_name: String, radius: float, pos: Vector3, mat: Material, segs: int = 16, rings: int = 8) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	var mesh := SphereMesh.new()
	mesh.radius = radius
	mesh.height = radius * 2.0
	mesh.radial_segments = segs
	mesh.rings = rings
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	parent.add_child(mi)
	return mi


static func add_prism(parent: Node, node_name: String, size: Vector3, pos: Vector3, mat: Material, rot_deg: Vector3 = Vector3.ZERO) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	var mesh := PrismMesh.new()
	mesh.size = size
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	mi.rotation_degrees = rot_deg
	parent.add_child(mi)
	return mi


static func add_box_collider(parent: Node, node_name: String, size: Vector3, pos: Vector3, group_name: String = "") -> StaticBody3D:
	var body := StaticBody3D.new()
	body.name = node_name
	body.position = pos
	if group_name != "":
		body.add_to_group(group_name)
	var cs := CollisionShape3D.new()
	cs.name = "Shape"
	var shape := BoxShape3D.new()
	shape.size = size
	cs.shape = shape
	body.add_child(cs)
	parent.add_child(body)
	return body


static func add_cyl_collider(parent: Node, node_name: String, radius: float, height: float, pos: Vector3, group_name: String = "") -> StaticBody3D:
	var body := StaticBody3D.new()
	body.name = node_name
	body.position = pos
	if group_name != "":
		body.add_to_group(group_name)
	var cs := CollisionShape3D.new()
	cs.name = "Shape"
	var shape := CylinderShape3D.new()
	shape.radius = radius
	shape.height = height
	cs.shape = shape
	body.add_child(cs)
	parent.add_child(body)
	return body


static func make_terrace_and_basin(root: Node, mats: Dictionary, mode: String, nav_parent: Node) -> void:
	var terrace := Node3D.new()
	terrace.name = "Terrace"
	root.add_child(terrace)

	# Main solid floor slab whose TOP surface sits strictly at y = 0.0 and BOTTOM at y = -0.42
	var floor_size := Vector3(14.6, 0.42, 8.8)
	var floor_pos := Vector3(0.0, -0.21, -0.2)
	add_box(terrace, "TerraceDeckMesh", floor_size, floor_pos, mats["floor"])
	add_box_collider(nav_parent, "TerraceFloorBody", floor_size, floor_pos, "nav_source")

	# Lower sunken water/lava/aether basin strictly below TerraceDeckMesh (-0.42) so zero interpenetration
	add_box(terrace, "BasinBed", Vector3(34.0, 0.24, 24.0), Vector3(0.0, -0.65, -5.0), mats["parapet"])
	add_box(terrace, "BasinFluid", Vector3(32.0, 0.08, 22.0), Vector3(0.0, -0.48, -4.8), mats["water"])

	# Stepped stone apron cleanly outside terrace bounds (zero overlap with main deck)
	add_box(terrace, "FrontApron", Vector3(15.4, 0.28, 0.44), Vector3(0.0, -0.18, 4.44), mats["parapet"])
	add_box(terrace, "LeftSideLedge", Vector3(0.46, 0.32, 8.8), Vector3(-7.55, -0.16, -0.2), mats["parapet"])
	add_box(terrace, "RightSideLedge", Vector3(0.46, 0.32, 8.8), Vector3(7.55, -0.16, -0.2), mats["parapet"])

	# Raised rear parapet curb at z = -4.25 seated cleanly at y = +0.002..+0.242
	add_box(terrace, "RearCurb", Vector3(14.6, 0.24, 0.55), Vector3(0.0, 0.122, -4.25), mats["parapet"])
	add_box(terrace, "RearWallLeft", Vector3(4.6, 0.46, 0.42), Vector3(-4.85, 0.474, -4.25), mats["parapet"])
	add_box(terrace, "RearWallRight", Vector3(4.6, 0.46, 0.42), Vector3(4.85, 0.474, -4.25), mats["parapet"])
	add_box(terrace, "RearWallCapLeft", Vector3(4.76, 0.09, 0.52), Vector3(-4.85, 0.752, -4.25), mats["brass"])
	add_box(terrace, "RearWallCapRight", Vector3(4.76, 0.09, 0.52), Vector3(4.85, 0.752, -4.25), mats["brass"])

	# Ornate inlaid Solar Astrolabe Medallion (compact center diameter 3.2m -> keeps all combat anchors 100% clear!)
	var dial := Node3D.new()
	dial.name = "SolarDial"
	terrace.add_child(dial)
	add_cyl(dial, "DialDisc", 1.44, 1.44, 0.014, Vector3(0.0, 0.007, -0.15), mats["dial"], 24)
	add_torus(dial, "DialOuterRing", 1.46, 1.62, Vector3(0.0, 0.018, -0.15), mats["brass"], Vector3.ZERO, 32, 8)
	add_torus(dial, "DialInnerRing", 0.80, 0.90, Vector3(0.0, 0.022, -0.15), mats["brass"], Vector3.ZERO, 24, 8)
	add_cyl(dial, "DialCoreGem", 0.26, 0.28, 0.020, Vector3(0.0, 0.028, -0.15), mats["glow_accent"], 12)
	for i in range(4):
		var a := float(i) * 45.0
		add_box(dial, "DialRay_%d" % i, Vector3(2.85, 0.010, 0.07), Vector3(0.0, 0.020 + float(i) * 0.002, -0.15), mats["brass"], Vector3(0.0, a, 0.0))

	# Recessed side channels (fill sits neatly atop thin brass trough bed)
	for side_x in [-6.35, 6.35]:
		var ch_name := "Canal_%s" % ("L" if side_x < 0.0 else "R")
		add_box(terrace, ch_name + "_Frame", Vector3(0.95, 0.04, 6.2), Vector3(side_x, 0.022, -0.45), mats["brass"])
		add_box(terrace, ch_name + "_Fill", Vector3(0.68, 0.036, 5.9), Vector3(side_x, 0.062, -0.45), mats["water"])


static func make_colonnade_pillar(
	parent: Node,
	pillar_name: String,
	pos: Vector3,
	height: float,
	mats: Dictionary,
	light_color: Color,
	arm_dir: Vector3 = Vector3(0.0, 0.0, 1.0)
) -> OmniLight3D:
	var pillar := Node3D.new()
	pillar.name = pillar_name
	pillar.position = pos
	parent.add_child(pillar)

	# Stacked segments with flush contact (zero gaps, zero coplanar z-fighting)
	add_box(pillar, "BasePlinth", Vector3(0.84, 0.36, 0.84), Vector3(0.0, 0.18, 0.0), mats["parapet"])
	add_box(pillar, "BrassTrimBase", Vector3(0.76, 0.10, 0.76), Vector3(0.0, 0.41, 0.0), mats["brass"])
	var shaft_h := height - 0.86
	add_box(pillar, "Shaft", Vector3(0.56, shaft_h, 0.56), Vector3(0.0, 0.46 + shaft_h * 0.5, 0.0), mats["stone"])
	add_box(pillar, "CapitalCollar", Vector3(0.78, 0.14, 0.78), Vector3(0.0, height - 0.33, 0.0), mats["brass"])
	add_box(pillar, "CapitalTop", Vector3(0.92, 0.26, 0.92), Vector3(0.0, height - 0.13, 0.0), mats["parapet"])
	add_box_collider(pillar, "Collider", Vector3(0.86, height, 0.86), Vector3(0.0, height * 0.5, 0.0), "nav_source")

	# Bracket arm attached flush to Shaft face -> vertical chain rod -> lantern assembly (zero floating gaps!)
	var dir_n := arm_dir.normalized()
	var arm_y := clampf(height * 0.66, 2.0, 2.75)
	var reach := 0.44
	var arm_start := 0.28
	var arm_size := Vector3(0.10, 0.10, reach) if absf(dir_n.z) > absf(dir_n.x) else Vector3(reach, 0.10, 0.10)
	var arm_pos := dir_n * (arm_start + reach * 0.5) + Vector3(0.0, arm_y, 0.0)
	add_box(pillar, "LanternBracketArm", arm_size, arm_pos, mats["brass"])
	var lx := dir_n.x * (arm_start + reach - 0.06)
	var lz := dir_n.z * (arm_start + reach - 0.06)
	# Chain rod connects bottom of arm (arm_y - 0.05) cleanly to top of LanternCap (arm_y - 0.11)
	add_cyl(pillar, "LanternChain", 0.025, 0.025, 0.08, Vector3(lx, arm_y - 0.085, lz), mats["brass"], 6)
	add_cyl(pillar, "LanternCap", 0.22, 0.08, 0.12, Vector3(lx, arm_y - 0.18, lz), mats["brass"], 8)
	add_box(pillar, "LanternGlass", Vector3(0.24, 0.28, 0.24), Vector3(lx, arm_y - 0.38, lz), mats["lantern"])
	add_box(pillar, "LanternBase", Vector3(0.20, 0.06, 0.20), Vector3(lx, arm_y - 0.55, lz), mats["brass"])

	var omni := OmniLight3D.new()
	omni.name = "LanternLight"
	omni.position = Vector3(lx + dir_n.x * 0.08, arm_y - 0.38, lz + dir_n.z * 0.08)
	omni.light_color = light_color
	omni.light_energy = 3.2
	omni.omni_range = 7.4
	omni.omni_attenuation = 1.35
	omni.shadow_enabled = false
	pillar.add_child(omni)
	return omni


static func make_pixel_canopy(parent: Node, node_name: String, pos: Vector3, scale_v: Vector3, mat: Material, vine_mat: Material = null) -> void:
	# Stepped 8-bit voxel foliage blocks (crisp silhouettes, zero round sphere look!)
	var g := Node3D.new()
	g.name = node_name
	g.position = pos
	parent.add_child(g)
	add_box(g, "LeafBase", Vector3(1.5 * scale_v.x, 0.55 * scale_v.y, 1.3 * scale_v.z), Vector3(0.0, 0.275 * scale_v.y, 0.0), mat)
	add_box(g, "LeafMid", Vector3(1.15 * scale_v.x, 0.48 * scale_v.y, 1.0 * scale_v.z), Vector3(-0.08 * scale_v.x, 0.78 * scale_v.y, 0.04 * scale_v.z), mat)
	add_box(g, "LeafTop", Vector3(0.70 * scale_v.x, 0.38 * scale_v.y, 0.65 * scale_v.z), Vector3(0.05 * scale_v.x, 1.20 * scale_v.y, 0.0), mat)
	if vine_mat != null:
		add_box(g, "HangingVineA", Vector3(0.18 * scale_v.x, 0.75 * scale_v.y, 0.16 * scale_v.z), Vector3(-0.48 * scale_v.x, -0.35 * scale_v.y, 0.45 * scale_v.z), vine_mat)
		add_box(g, "HangingVineB", Vector3(0.14 * scale_v.x, 0.52 * scale_v.y, 0.14 * scale_v.z), Vector3(0.36 * scale_v.x, -0.24 * scale_v.y, 0.42 * scale_v.z), vine_mat)


static func make_prop_planter(parent: Node, prop_name: String, pos: Vector3, mats: Dictionary) -> void:
	var p := Node3D.new()
	p.name = prop_name
	p.position = pos
	parent.add_child(p)
	add_cyl(p, "PotBody", 0.36, 0.28, 0.48, Vector3(0.0, 0.24, 0.0), mats["terracotta"], 10)
	add_cyl(p, "PotRim", 0.41, 0.38, 0.09, Vector3(0.0, 0.525, 0.0), mats["brass"], 10)
	# Seated cleanly above PotRim (top = 0.57) with zero sinking warning!
	add_box(p, "FoliageTierA", Vector3(0.62, 0.30, 0.62), Vector3(0.0, 0.72, 0.0), mats["foliage"])
	add_box(p, "FoliageTierB", Vector3(0.42, 0.26, 0.42), Vector3(0.0, 1.00, 0.0), mats["foliage"])
	add_cyl_collider(p, "Collider", 0.38, 1.08, Vector3(0.0, 0.542, 0.0), "nav_source")


static func make_prop_brazier(parent: Node, prop_name: String, pos: Vector3, mats: Dictionary, light_color: Color) -> OmniLight3D:
	var p := Node3D.new()
	p.name = prop_name
	p.position = pos
	parent.add_child(p)
	add_cyl(p, "PedestalBase", 0.40, 0.46, 0.22, Vector3(0.0, 0.11, 0.0), mats["parapet"], 8)
	add_cyl(p, "PedestalStem", 0.22, 0.30, 0.48, Vector3(0.0, 0.46, 0.0), mats["brass"], 8)
	add_cyl(p, "Bowl", 0.44, 0.24, 0.20, Vector3(0.0, 0.80, 0.0), mats["copper"], 10)
	# Octahedral glowing ember crystal perched cleanly on top of Bowl (top = 0.90)
	add_prism(p, "FlameCore", Vector3(0.32, 0.36, 0.32), Vector3(0.0, 1.08, 0.0), mats["lantern"])
	add_cyl_collider(p, "Collider", 0.44, 1.24, Vector3(0.0, 0.622, 0.0), "nav_source")

	var omni := OmniLight3D.new()
	omni.name = "BrazierLight"
	omni.position = Vector3(0.0, 1.12, 0.0)
	omni.light_color = light_color
	omni.light_energy = 2.9
	omni.omni_range = 6.5
	omni.omni_attenuation = 1.45
	p.add_child(omni)
	return omni


static func make_prop_crystal_pylon(parent: Node, prop_name: String, pos: Vector3, mats: Dictionary, light_color: Color) -> OmniLight3D:
	var p := Node3D.new()
	p.name = prop_name
	p.position = pos
	parent.add_child(p)
	add_cyl(p, "Plinth", 0.36, 0.44, 0.26, Vector3(0.0, 0.13, 0.0), mats["parapet"], 6)
	add_cyl(p, "BrassCollar", 0.32, 0.32, 0.10, Vector3(0.0, 0.31, 0.0), mats["brass"], 6)
	add_prism(p, "CrystalShard", Vector3(0.42, 0.88, 0.42), Vector3(0.0, 0.80, 0.0), mats["glow_accent"], Vector3(0.0, 25.0, 0.0))
	add_cyl_collider(p, "Collider", 0.42, 1.18, Vector3(0.0, 0.592, 0.0), "nav_source")

	var omni := OmniLight3D.new()
	omni.name = "CrystalLight"
	omni.position = Vector3(0.0, 0.86, 0.0)
	omni.light_color = light_color
	omni.light_energy = 2.2
	omni.omni_range = 5.4
	p.add_child(omni)
	return omni


static func setup_camera_and_env(root: Node, cfg: Dictionary) -> Dictionary:
	var cam := Camera3D.new()
	cam.name = "Camera3D"
	cam.position = cfg["cam_pos"]
	cam.fov = cfg["cam_fov"]
	cam.near = 0.2
	cam.far = 140.0
	cam.current = true
	root.add_child(cam)
	cam.look_at(cfg["cam_target"], Vector3.UP)

	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = cfg["sky_top"]
	sky_mat.sky_horizon_color = cfg["sky_horizon"]
	sky_mat.ground_horizon_color = cfg["ground_horizon"]
	sky_mat.ground_bottom_color = cfg["ground_bottom"]
	sky_mat.sky_curve = 0.14
	sky_mat.sky_energy_multiplier = cfg.get("sky_energy", 1.15)
	sky_mat.sun_angle_max = 18.0

	var sky := Sky.new()
	sky.sky_material = sky_mat

	var env := Environment.new()
	env.background_mode = Environment.BG_SKY
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	env.ambient_light_sky_contribution = 0.55
	env.ambient_light_color = cfg["ambient_color"]
	env.ambient_light_energy = cfg["ambient_energy"]
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env.tonemap_exposure = cfg.get("exposure", 0.98)
	env.ssao_enabled = true
	env.ssao_intensity = 1.85
	env.ssao_radius = 0.90
	env.glow_enabled = true
	env.glow_intensity = 0.44
	env.glow_bloom = 0.18
	env.glow_hdr_threshold = 1.05
	env.fog_enabled = true
	env.fog_mode = Environment.FOG_MODE_DEPTH
	env.fog_light_color = cfg["fog_color"]
	env.fog_light_energy = 0.72
	env.fog_depth_begin = 13.0
	env.fog_depth_end = 52.0
	env.fog_sky_affect = 0.18

	var we := WorldEnvironment.new()
	we.name = "WorldEnvironment"
	we.environment = env
	root.add_child(we)

	var sun := DirectionalLight3D.new()
	sun.name = "KeySun"
	sun.rotation_degrees = cfg["sun_rot"]
	sun.light_color = cfg["sun_color"]
	sun.light_energy = cfg["sun_energy"]
	sun.shadow_enabled = true
	sun.shadow_blur = 1.6
	root.add_child(sun)

	var fill := DirectionalLight3D.new()
	fill.name = "RimFill"
	fill.rotation_degrees = cfg["fill_rot"]
	fill.light_color = cfg["fill_color"]
	fill.light_energy = cfg["fill_energy"]
	fill.shadow_enabled = false
	root.add_child(fill)

	return {"camera": cam, "env": env}


static func add_anchors_and_nav(root: Node, nav_parent: Node, mats: Dictionary) -> void:
	var anchors := Node3D.new()
	anchors.name = "Anchors"
	root.add_child(anchors)

	var defs := [
		{"name": "AlchemistAnchor", "pos": Vector3(-3.0, 0.02, 0.18), "mat": mats["foliage"]},
		{"name": "EnemySlot_0", "pos": Vector3(2.35, 0.02, 0.12), "mat": mats["copper"]},
		{"name": "EnemySlot_1", "pos": Vector3(3.35, 0.02, -0.60), "mat": mats["copper"]},
		{"name": "EnemySlot_2", "pos": Vector3(4.25, 0.02, 0.55), "mat": mats["copper"]},
	]
	for d in defs:
		var marker := Node3D.new()
		marker.name = d["name"]
		marker.position = d["pos"]
		anchors.add_child(marker)
		# Flush stone-inlay anchor plates seated cleanly at y = 0.002..0.016
		add_cyl(marker, "InlayBase", 0.36, 0.38, 0.012, Vector3(0.0, 0.006, 0.0), d["mat"], 16)
		add_torus(marker, "InlayRim", 0.40, 0.46, Vector3(0.0, 0.014, 0.0), mats["brass"], Vector3.ZERO, 16, 6)

	# Build NavigationRegion3D wrapping a clean NavigationMesh derived from nav_source geometry
	var nav := NavigationRegion3D.new()
	nav.name = "TerraceNavRegion"
	var nm := NavigationMesh.new()
	nm.agent_radius = 0.35
	nm.agent_height = 1.8
	nm.cell_size = 0.15
	nm.cell_height = 0.15
	nm.geometry_parsed_geometry_type = NavigationMesh.PARSED_GEOMETRY_STATIC_COLLIDERS
	nm.geometry_source_geometry_mode = NavigationMesh.SOURCE_GEOMETRY_GROUPS_WITH_CHILDREN
	nm.geometry_source_group_name = &"nav_source"
	nm.filter_baking_aabb = AABB(Vector3(-7.0, -0.5, -3.5), Vector3(14.0, 3.0, 7.8))
	nav.navigation_mesh = nm
	root.add_child(nav)

	# Add a child MeshInstance3D fallback walk mesh in case editor doesn't trigger physics bake synchronously
	var walk_plane := PlaneMesh.new()
	walk_plane.size = Vector2(12.2, 6.2)
	nm.create_from_mesh(walk_plane)
	# Note: bake_navigation_mesh(false) can be invoked after props are snapped as well!


static func make_horizon_amphitheater(lm: Node, mats: Dictionary, arch_color_mat: Material, foliage_mat: Material, water_mat: Material) -> void:
	# Stepped cliffside ruins & viaduct colonnades enclosing left/right/far horizons cleanly
	for sx in [-12.5, 12.5]:
		var tag := "L" if sx < 0.0 else "R"
		add_box(lm, "CliffMesaLow_" + tag, Vector3(7.2, 2.4, 10.0), Vector3(sx, 0.2, -9.5), mats["parapet"])
		add_box(lm, "CliffMesaHigh_" + tag, Vector3(5.6, 5.2, 7.6), Vector3(sx * 1.15, 1.8, -14.5), mats["stone"])
		add_box(lm, "CliffCrown_" + tag, Vector3(6.0, 0.4, 8.0), Vector3(sx * 1.15, 4.6, -14.5), arch_color_mat)
		make_pixel_canopy(lm, "CliffCanopy_" + tag, Vector3(sx * 0.92, 1.85, -7.2), Vector3(1.4, 1.0, 1.2), foliage_mat)
		make_pixel_canopy(lm, "CliffUpperBush_" + tag, Vector3(sx * 1.05, 5.25, -12.6), Vector3(1.6, 1.1, 1.3), foliage_mat)
		add_box(lm, "SideViaductBeam_" + tag, Vector3(5.8, 0.5, 1.1), Vector3(sx * 0.72, 4.4, -12.8), mats["stone"])
		add_box(lm, "SideCascade_" + tag, Vector3(1.2, 4.2, 0.22), Vector3(sx * 0.68, 1.5, -11.4), water_mat)
	# Far terraced backdrop wall so zero flat empty ocean line cuts the left/right edges
	add_box(lm, "FarHorizonRidge_L", Vector3(14.0, 4.6, 4.0), Vector3(-12.0, 1.4, -22.5), mats["parapet"])
	add_box(lm, "FarHorizonRidge_R", Vector3(14.0, 4.6, 4.0), Vector3(12.0, 1.4, -22.5), mats["parapet"])


static func build_act1_citadel(root: Node) -> Array:
	var mats := {
		"floor": PixelTex.stone_flagstone("act1", 0.46),
		"dial": PixelTex.sun_dial_floor("act1"),
		"brass": PixelTex.brass_metal(0.28, 0.65),
		"copper": PixelTex.copper_forged(0.65),
		"stone": PixelTex.stone_flagstone("act1", 0.58),
		"parapet": PixelTex.dark_stone_parapet("act1"),
		"foliage": PixelTex.botanical_foliage("act1"),
		"terracotta": PixelTex.terracotta_pot(),
		"lantern": PixelTex.emissive_glass(Color("#ffba52"), 2.4),
		"glow_accent": PixelTex.emissive_glass(Color("#6fe6a1"), 1.25),
		"water": PixelTex.water_canal("act1"),
	}

	setup_camera_and_env(root, {
		"cam_pos": Vector3(0.0, 3.15, 9.6),
		"cam_target": Vector3(0.0, 1.35, -1.2),
		"cam_fov": 36.0,
		"sky_top": Color("#0e2b36"),
		"sky_horizon": Color("#8ab58a"),
		"ground_horizon": Color("#2a4d47"),
		"ground_bottom": Color("#070f14"),
		"sky_energy": 0.88,
		"ambient_color": Color("#2d6369"),
		"ambient_energy": 0.28,
		"exposure": 0.96,
		"sun_rot": Vector3(-34.0, 28.0, 0.0),
		"sun_color": Color("#ffd480"),
		"sun_energy": 1.65,
		"fill_rot": Vector3(-22.0, -140.0, 0.0),
		"fill_color": Color("#4695a8"),
		"fill_energy": 0.36,
		"fog_color": Color("#386461"),
	})

	var nav_sources := Node3D.new()
	nav_sources.name = "NavSources"
	root.add_child(nav_sources)

	make_terrace_and_basin(root, mats, "act1", nav_sources)

	var cols := Node3D.new()
	cols.name = "Columns"
	root.add_child(cols)
	var lights := []
	lights.append(make_colonnade_pillar(cols, "BackPillar_0", Vector3(-5.7, 0.0, -3.45), 3.6, mats, Color("#ffb954")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_1", Vector3(-2.35, 0.0, -3.32), 4.0, mats, Color("#ffb954")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_2", Vector3(2.35, 0.0, -3.56), 4.0, mats, Color("#ffb954")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_3", Vector3(5.7, 0.0, -3.45), 3.6, mats, Color("#ffb954")))

	# Foreground proscenium piers safely outside combat lanes, pointing lanterns inward onto terrace
	lights.append(make_colonnade_pillar(cols, "ForePillar_L", Vector3(-6.15, 0.0, 1.75), 3.25, mats, Color("#ffbe5e"), Vector3(1.0, 0.0, 0.0)))
	lights.append(make_colonnade_pillar(cols, "ForePillar_R", Vector3(6.15, 0.0, 1.75), 3.25, mats, Color("#ffbe5e"), Vector3(-1.0, 0.0, 0.0)))

	add_box(cols, "SideArchBeam_L", Vector3(4.5, 0.38, 0.62), Vector3(-3.8, 3.82, -3.45), mats["parapet"])
	add_box(cols, "SideArchBeam_R", Vector3(4.5, 0.38, 0.62), Vector3(3.8, 3.82, -3.45), mats["parapet"])
	add_box(cols, "CenterSunLintel", Vector3(4.6, 0.42, 0.64), Vector3(0.0, 4.22, -3.45), mats["brass"])
	make_pixel_canopy(cols, "ArchVine_L", Vector3(-4.5, 4.02, -3.3), Vector3(0.95, 0.72, 0.65), mats["foliage"], mats["foliage"])
	make_pixel_canopy(cols, "ArchVine_R", Vector3(4.5, 4.02, -3.3), Vector3(0.95, 0.72, 0.65), mats["foliage"], mats["foliage"])

	var props := Node3D.new()
	props.name = "Props"
	root.add_child(props)
	make_prop_planter(props, "Prop_PlanterL", Vector3(-5.05, 0.65, 1.65), mats)
	make_prop_planter(props, "Prop_PlanterR", Vector3(5.05, 0.65, 1.65), mats)
	lights.append(make_prop_brazier(props, "Prop_BrazierL", Vector3(-4.55, 0.65, -2.40), mats, Color("#ffaa44")))
	lights.append(make_prop_brazier(props, "Prop_BrazierR", Vector3(4.55, 0.65, -2.40), mats, Color("#ffaa44")))
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalL", Vector3(-5.25, 0.65, -0.55), mats, Color("#7cf2a8")))
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalR", Vector3(5.25, 0.65, -0.55), mats, Color("#7cf2a8")))

	var lm := Node3D.new()
	lm.name = "Landmark"
	root.add_child(lm)
	add_box(lm, "SunBridgeDeck", Vector3(3.4, 0.36, 4.6), Vector3(0.0, -0.18, -6.4), mats["stone"])
	add_box(lm, "SanctuaryDais", Vector3(9.6, 1.2, 4.2), Vector3(0.0, 0.0, -9.8), mats["parapet"])
	# Pedestal lifting astrolabe cleanly above sanctuary dais so bottom rests flush on y=0.60 and top meets ring at y=1.10
	add_box(lm, "AstrolabePedestal", Vector3(2.8, 0.50, 1.4), Vector3(0.0, 0.85, -7.8), mats["stone"])
	add_torus(lm, "AstrolabeOuter", 2.38, 2.75, Vector3(0.0, 3.85, -7.8), mats["brass"], Vector3(90.0, 0.0, 12.0), 40, 12)
	add_torus(lm, "AstrolabeInner", 1.52, 1.78, Vector3(0.0, 3.85, -7.65), mats["brass"], Vector3(76.0, 18.0, -15.0), 32, 10)
	add_sphere(lm, "SolarHubCore", 0.44, Vector3(0.0, 3.85, -7.45), mats["lantern"], 16, 10)
	var hub_light := OmniLight3D.new()
	hub_light.name = "SolarHubLight"
	hub_light.position = Vector3(0.0, 3.85, -6.9)
	hub_light.light_color = Color("#ffbe55")
	hub_light.light_energy = 3.1
	hub_light.omni_range = 12.0
	lm.add_child(hub_light)
	lights.append(hub_light)

	for i in range(6):
		add_box(lm, "AstrolabeSpoke_%d" % i, Vector3(4.8, 0.12, 0.12), Vector3(0.0, 3.85, -8.02), mats["brass"], Vector3(0.0, 0.0, float(i) * 30.0))

	for sx in [-6.8, 6.8]:
		var tag := "L" if sx < 0.0 else "R"
		add_box(lm, "AqueductTower_" + tag, Vector3(3.2, 7.2, 2.8), Vector3(sx, 2.6, -10.8), mats["stone"])
		add_box(lm, "AqueductCap_" + tag, Vector3(3.6, 0.45, 3.2), Vector3(sx, 6.4, -10.8), mats["brass"])
		add_box(lm, "WaterfallSheet_" + tag, Vector3(1.1, 5.4, 0.18), Vector3(sx * 0.72, 2.1, -9.2), mats["water"])
		make_pixel_canopy(lm, "CanopyClusterA_" + tag, Vector3(sx * 1.05, 4.3, -8.8), Vector3(1.5, 1.35, 1.2), mats["foliage"], mats["foliage"])
		make_pixel_canopy(lm, "CanopyClusterB_" + tag, Vector3(sx * 0.80, 0.60, -8.4), Vector3(1.35, 1.05, 1.1), mats["foliage"])

	make_horizon_amphitheater(lm, mats, mats["brass"], mats["foliage"], mats["water"])
	add_box(lm, "DistantCitadelCenter", Vector3(4.2, 9.0, 3.2), Vector3(-2.8, 3.8, -18.5), mats["parapet"])
	add_box(lm, "DistantCitadelRight", Vector3(3.6, 7.5, 3.0), Vector3(4.2, 3.2, -17.0), mats["stone"])
	add_torus(lm, "DistantArchRing", 2.2, 2.55, Vector3(5.0, 7.8, -17.0), mats["brass"], Vector3(90.0, 22.0, 0.0), 28, 8)

	add_anchors_and_nav(root, nav_sources, mats)
	return lights


static func build_act2_caldera(root: Node) -> Array:
	var mats := {
		"floor": PixelTex.stone_flagstone("act2", 0.46),
		"dial": PixelTex.sun_dial_floor("act2"),
		"brass": PixelTex.brass_metal(0.10, 0.65),
		"copper": PixelTex.copper_forged(0.60),
		"stone": PixelTex.stone_flagstone("act2", 0.56),
		"parapet": PixelTex.dark_stone_parapet("act2"),
		"foliage": PixelTex.botanical_foliage("act2"),
		"terracotta": PixelTex.terracotta_pot(),
		"lantern": PixelTex.emissive_glass(Color("#ff7b24"), 2.8),
		"glow_accent": PixelTex.emissive_glass(Color("#ffc857"), 1.6),
		"water": PixelTex.water_canal("act2"),
	}

	setup_camera_and_env(root, {
		"cam_pos": Vector3(0.0, 3.15, 9.6),
		"cam_target": Vector3(0.0, 1.35, -1.2),
		"cam_fov": 36.0,
		"sky_top": Color("#10141f"),
		"sky_horizon": Color("#823b24"),
		"ground_horizon": Color("#3e1a13"),
		"ground_bottom": Color("#080506"),
		"sky_energy": 0.90,
		"ambient_color": Color("#38586e"),
		"ambient_energy": 0.30,
		"exposure": 0.96,
		"sun_rot": Vector3(-30.0, -32.0, 0.0),
		"sun_color": Color("#ffbe70"),
		"sun_energy": 1.48,
		"fill_rot": Vector3(-25.0, 145.0, 0.0),
		"fill_color": Color("#3d7694"),
		"fill_energy": 0.42,
		"fog_color": Color("#47231a"),
	})

	var nav_sources := Node3D.new()
	nav_sources.name = "NavSources"
	root.add_child(nav_sources)

	make_terrace_and_basin(root, mats, "act2", nav_sources)

	var cols := Node3D.new()
	cols.name = "Columns"
	root.add_child(cols)
	var lights := []
	lights.append(make_colonnade_pillar(cols, "BackPillar_0", Vector3(-5.7, 0.0, -3.45), 3.6, mats, Color("#ff8330")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_1", Vector3(-2.3, 0.0, -3.55), 3.9, mats, Color("#ff8330")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_2", Vector3(2.3, 0.0, -3.33), 3.9, mats, Color("#ff8330")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_3", Vector3(5.7, 0.0, -3.45), 3.6, mats, Color("#ff8330")))

	lights.append(make_colonnade_pillar(cols, "ForePillar_L", Vector3(-6.15, 0.0, 1.75), 3.25, mats, Color("#ff9842"), Vector3(1.0, 0.0, 0.0)))
	lights.append(make_colonnade_pillar(cols, "ForePillar_R", Vector3(6.15, 0.0, 1.75), 3.25, mats, Color("#ff9842"), Vector3(-1.0, 0.0, 0.0)))

	add_box(cols, "FoundryGirder_L", Vector3(4.5, 0.40, 0.62), Vector3(-3.8, 3.78, -3.45), mats["copper"])
	add_box(cols, "FoundryGirder_R", Vector3(4.5, 0.40, 0.62), Vector3(3.8, 3.78, -3.45), mats["copper"])
	add_box(cols, "FoundryHeader", Vector3(4.6, 0.44, 0.66), Vector3(0.0, 4.18, -3.45), mats["copper"])

	var props := Node3D.new()
	props.name = "Props"
	root.add_child(props)
	lights.append(make_prop_brazier(props, "Prop_BrazierForeL", Vector3(-5.05, 0.65, 1.65), mats, Color("#ff7e26")))
	lights.append(make_prop_brazier(props, "Prop_BrazierForeR", Vector3(5.05, 0.65, 1.65), mats, Color("#ff7e26")))
	lights.append(make_prop_brazier(props, "Prop_BrazierBackL", Vector3(-4.55, 0.65, -2.40), mats, Color("#ff9c38")))
	lights.append(make_prop_brazier(props, "Prop_BrazierBackR", Vector3(4.55, 0.65, -2.40), mats, Color("#ff9c38")))
	make_prop_planter(props, "Prop_CinderUrnL", Vector3(-5.25, 0.65, -0.55), mats)
	make_prop_planter(props, "Prop_CinderUrnR", Vector3(5.25, 0.65, -0.55), mats)

	var lm := Node3D.new()
	lm.name = "Landmark"
	root.add_child(lm)
	add_box(lm, "SmelterPlinth", Vector3(9.4, 1.8, 4.0), Vector3(0.0, 0.1, -8.8), mats["parapet"])
	add_cyl(lm, "SmelterDrum", 2.4, 2.75, 4.4, Vector3(0.0, 2.8, -8.6), mats["copper"], 16)
	add_torus(lm, "SmelterCollarLow", 2.55, 2.82, Vector3(0.0, 1.7, -8.6), mats["brass"], Vector3.ZERO, 24, 8)
	add_torus(lm, "SmelterCollarHigh", 2.30, 2.55, Vector3(0.0, 4.6, -8.6), mats["brass"], Vector3.ZERO, 24, 8)
	add_box(lm, "FurnaceMawGlow", Vector3(1.8, 1.9, 0.5), Vector3(0.0, 2.15, -6.2), mats["lantern"])
	add_sphere(lm, "CrucibleCore", 0.62, Vector3(0.0, 3.85, -6.5), mats["glow_accent"], 14, 8)

	var furnace_light := OmniLight3D.new()
	furnace_light.name = "FurnaceMawLight"
	furnace_light.position = Vector3(0.0, 2.35, -5.3)
	furnace_light.light_color = Color("#ff7626")
	furnace_light.light_energy = 4.2
	furnace_light.omni_range = 14.0
	lm.add_child(furnace_light)
	lights.append(furnace_light)

	for sx in [-4.8, 4.8]:
		var tag := "L" if sx < 0.0 else "R"
		add_cyl(lm, "ForgeChimney_" + tag, 0.68, 0.96, 7.6, Vector3(sx, 3.6, -9.6), mats["copper"], 12)
		add_torus(lm, "ForgeGear_" + tag, 1.45, 1.78, Vector3(sx * 1.15, 3.1, -7.2), mats["brass"], Vector3(90.0, 12.0 if sx < 0.0 else -12.0, 0.0), 24, 8)
		add_box(lm, "LavaFall_" + tag, Vector3(0.95, 5.0, 0.25), Vector3(sx * 1.35, 1.9, -9.2), mats["water"])

	make_horizon_amphitheater(lm, mats, mats["copper"], mats["foliage"], mats["water"])
	add_box(lm, "CalderaPeak_L", Vector3(5.4, 8.2, 4.0), Vector3(-7.6, 3.4, -16.5), mats["parapet"])
	add_box(lm, "CalderaPeak_R", Vector3(5.8, 9.0, 4.0), Vector3(7.4, 3.8, -17.2), mats["parapet"])

	add_anchors_and_nav(root, nav_sources, mats)
	return lights


static func build_act3_zenith(root: Node) -> Array:
	var mats := {
		"floor": PixelTex.stone_flagstone("act3", 0.46),
		"dial": PixelTex.sun_dial_floor("act3"),
		"brass": PixelTex.brass_metal(0.05, 0.65),
		"copper": PixelTex.copper_forged(0.65),
		"stone": PixelTex.stone_flagstone("act3", 0.56),
		"parapet": PixelTex.dark_stone_parapet("act3"),
		"foliage": PixelTex.botanical_foliage("act3"),
		"terracotta": PixelTex.terracotta_pot(),
		"lantern": PixelTex.emissive_glass(Color("#efbf4c"), 2.4),
		"glow_accent": PixelTex.emissive_glass(Color("#c486ff"), 2.2),
		"water": PixelTex.water_canal("act3"),
	}

	setup_camera_and_env(root, {
		"cam_pos": Vector3(0.0, 3.15, 9.6),
		"cam_target": Vector3(0.0, 1.35, -1.2),
		"cam_fov": 36.0,
		"sky_top": Color("#070d1c"),
		"sky_horizon": Color("#302a54"),
		"ground_horizon": Color("#161f3b"),
		"ground_bottom": Color("#04060d"),
		"sky_energy": 0.92,
		"ambient_color": Color("#556ca8"),
		"ambient_energy": 0.34,
		"exposure": 0.98,
		"sun_rot": Vector3(-36.0, 34.0, 0.0),
		"sun_color": Color("#dce6ff"),
		"sun_energy": 1.40,
		"fill_rot": Vector3(-18.0, -135.0, 0.0),
		"fill_color": Color("#b57ad4"),
		"fill_energy": 0.52,
		"fog_color": Color("#21244a"),
	})

	var nav_sources := Node3D.new()
	nav_sources.name = "NavSources"
	root.add_child(nav_sources)

	make_terrace_and_basin(root, mats, "act3", nav_sources)

	var cols := Node3D.new()
	cols.name = "Columns"
	root.add_child(cols)
	var lights := []
	lights.append(make_colonnade_pillar(cols, "BackPillar_0", Vector3(-5.7, 0.0, -3.45), 3.7, mats, Color("#b57ad4")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_1", Vector3(-2.25, 0.0, -3.35), 4.1, mats, Color("#efbf4c")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_2", Vector3(2.25, 0.0, -3.55), 4.1, mats, Color("#efbf4c")))
	lights.append(make_colonnade_pillar(cols, "BackPillar_3", Vector3(5.7, 0.0, -3.45), 3.7, mats, Color("#b57ad4")))

	lights.append(make_colonnade_pillar(cols, "ForePillar_L", Vector3(-6.15, 0.0, 1.75), 3.3, mats, Color("#8fd3e8"), Vector3(1.0, 0.0, 0.0)))
	lights.append(make_colonnade_pillar(cols, "ForePillar_R", Vector3(6.15, 0.0, 1.75), 3.3, mats, Color("#8fd3e8"), Vector3(-1.0, 0.0, 0.0)))

	add_box(cols, "ObservatorySpan_L", Vector3(4.5, 0.34, 0.56), Vector3(-3.8, 3.88, -3.45), mats["stone"])
	add_box(cols, "ObservatorySpan_R", Vector3(4.5, 0.34, 0.56), Vector3(3.8, 3.88, -3.45), mats["stone"])
	add_torus(cols, "CelestialArchCrown", 1.75, 1.98, Vector3(0.0, 4.15, -3.45), mats["brass"], Vector3(90.0, 0.0, 0.0), 32, 8)

	var props := Node3D.new()
	props.name = "Props"
	root.add_child(props)
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalForeL", Vector3(-5.05, 0.65, 1.65), mats, Color("#c486ff")))
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalForeR", Vector3(5.05, 0.65, 1.65), mats, Color("#c486ff")))
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalBackL", Vector3(-4.55, 0.65, -2.40), mats, Color("#79f2a8")))
	lights.append(make_prop_crystal_pylon(props, "Prop_CrystalBackR", Vector3(4.55, 0.65, -2.40), mats, Color("#79f2a8")))
	make_prop_planter(props, "Prop_MoonUrnL", Vector3(-5.25, 0.65, -0.55), mats)
	make_prop_planter(props, "Prop_MoonUrnR", Vector3(5.25, 0.65, -0.55), mats)

	var lm := Node3D.new()
	lm.name = "Landmark"
	root.add_child(lm)
	add_cyl(lm, "ObservatoryPylon", 3.4, 4.2, 1.2, Vector3(0.0, 0.0, -8.5), mats["parapet"], 12)
	add_torus(lm, "ArmillaryOuter", 2.55, 2.88, Vector3(0.0, 3.65, -8.0), mats["brass"], Vector3(82.0, 12.0, 20.0), 40, 10)
	add_torus(lm, "ArmillaryMid", 1.90, 2.16, Vector3(0.0, 3.65, -8.0), mats["brass"], Vector3(58.0, -35.0, 10.0), 36, 10)
	add_torus(lm, "ArmillaryInner", 1.22, 1.44, Vector3(0.0, 3.65, -8.0), mats["brass"], Vector3(110.0, 48.0, -18.0), 32, 8)
	add_sphere(lm, "AetherSingularity", 0.56, Vector3(0.0, 3.65, -8.0), mats["glow_accent"], 18, 10)

	var core_light := OmniLight3D.new()
	core_light.name = "SingularityLight"
	core_light.position = Vector3(0.0, 3.65, -7.1)
	core_light.light_color = Color("#c88cff")
	core_light.light_energy = 3.6
	core_light.omni_range = 13.0
	lm.add_child(core_light)
	lights.append(core_light)

	for sx in [-5.8, 5.8]:
		var tag := "L" if sx < 0.0 else "R"
		add_cyl(lm, "ObsSpire_" + tag, 0.35, 1.15, 6.8, Vector3(sx, 2.9, -11.5), mats["stone"], 8)
		add_sphere(lm, "ObsOrb_" + tag, 0.42, Vector3(sx, 6.55, -11.5), mats["lantern"], 10, 6)

	make_horizon_amphitheater(lm, mats, mats["brass"], mats["foliage"], mats["water"])
	add_anchors_and_nav(root, nav_sources, mats)
	return lights


static func build_title_cathedral(root: Node) -> Array:
	var mats := {
		"floor": PixelTex.stone_flagstone("title", 0.45),
		"dial": PixelTex.sun_dial_floor("title"),
		"brass": PixelTex.brass_metal(0.24, 0.65),
		"copper": PixelTex.copper_forged(0.65),
		"stone": PixelTex.stone_flagstone("title", 0.56),
		"parapet": PixelTex.dark_stone_parapet("title"),
		"foliage": PixelTex.botanical_foliage("act1"),
		"terracotta": PixelTex.terracotta_pot(),
		"lantern": PixelTex.emissive_glass(Color("#ffc861"), 2.4),
		"glow_accent": PixelTex.emissive_glass(Color("#8ef5b2"), 1.3),
		"water": PixelTex.water_canal("act1"),
	}

	setup_camera_and_env(root, {
		"cam_pos": Vector3(0.0, 2.45, 8.4),
		"cam_target": Vector3(0.0, 1.95, -4.5),
		"cam_fov": 38.0,
		"sky_top": Color("#0b2029"),
		"sky_horizon": Color("#8db084"),
		"ground_horizon": Color("#24403d"),
		"ground_bottom": Color("#060c10"),
		"sky_energy": 0.88,
		"ambient_color": Color("#386b66"),
		"ambient_energy": 0.28,
		"exposure": 0.96,
		"sun_rot": Vector3(-24.0, 30.0, 0.0),
		"sun_color": Color("#ffd891"),
		"sun_energy": 1.65,
		"fill_rot": Vector3(-18.0, -135.0, 0.0),
		"fill_color": Color("#4695a8"),
		"fill_energy": 0.38,
		"fog_color": Color("#2d5252"),
	})

	var nav_sources := Node3D.new()
	nav_sources.name = "NavSources"
	root.add_child(nav_sources)

	make_terrace_and_basin(root, mats, "title", nav_sources)

	var cols := Node3D.new()
	cols.name = "Columns"
	root.add_child(cols)
	var lights := []
	lights.append(make_colonnade_pillar(cols, "CathedralPillar_0", Vector3(-5.7, 0.0, -3.45), 4.2, mats, Color("#ffbe5c")))
	lights.append(make_colonnade_pillar(cols, "CathedralPillar_1", Vector3(-2.6, 0.0, -3.55), 4.6, mats, Color("#ffbe5c")))
	lights.append(make_colonnade_pillar(cols, "CathedralPillar_2", Vector3(2.6, 0.0, -3.35), 4.6, mats, Color("#ffbe5c")))
	lights.append(make_colonnade_pillar(cols, "CathedralPillar_3", Vector3(5.7, 0.0, -3.45), 4.2, mats, Color("#ffbe5c")))
	lights.append(make_colonnade_pillar(cols, "ForePillar_L", Vector3(-6.15, 0.0, 1.55), 3.6, mats, Color("#ffc466"), Vector3(1.0, 0.0, 0.0)))
	lights.append(make_colonnade_pillar(cols, "ForePillar_R", Vector3(6.15, 0.0, 1.55), 3.6, mats, Color("#ffc466"), Vector3(-1.0, 0.0, 0.0)))

	var props := Node3D.new()
	props.name = "Props"
	root.add_child(props)
	make_prop_planter(props, "Prop_CathedralPlanterL", Vector3(-4.95, 0.65, 1.55), mats)
	make_prop_planter(props, "Prop_CathedralPlanterR", Vector3(4.95, 0.65, 1.55), mats)
	lights.append(make_prop_brazier(props, "Prop_CathedralBrazierL", Vector3(-4.45, 0.65, -2.30), mats, Color("#ffb048")))
	lights.append(make_prop_brazier(props, "Prop_CathedralBrazierR", Vector3(4.45, 0.65, -2.30), mats, Color("#ffb048")))

	var lm := Node3D.new()
	lm.name = "Landmark"
	root.add_child(lm)
	add_box(lm, "NaveFloorBridge", Vector3(4.8, 0.36, 5.2), Vector3(0.0, -0.18, -6.5), mats["stone"])
	add_box(lm, "AltarDais", Vector3(11.0, 1.4, 4.4), Vector3(0.0, 0.1, -9.8), mats["parapet"])
	add_box(lm, "NavePier_L", Vector3(1.6, 8.4, 2.0), Vector3(-3.6, 3.8, -8.8), mats["stone"])
	add_box(lm, "NavePier_R", Vector3(1.6, 8.4, 2.0), Vector3(3.6, 3.8, -8.8), mats["stone"])
	add_box(lm, "NaveCrown", Vector3(9.6, 1.0, 2.2), Vector3(0.0, 8.2, -8.8), mats["parapet"])

	add_cyl(lm, "RoseGlassDisc", 2.7, 2.7, 0.18, Vector3(0.0, 4.2, -9.2), mats["glow_accent"], 24, Vector3(90.0, 0.0, 0.0))
	add_torus(lm, "RoseOuterFrame", 2.55, 2.95, Vector3(0.0, 4.2, -9.0), mats["brass"], Vector3(90.0, 0.0, 0.0), 36, 10)
	add_torus(lm, "RoseInnerRing", 1.38, 1.58, Vector3(0.0, 4.2, -8.92), mats["brass"], Vector3(90.0, 0.0, 0.0), 28, 8)
	add_sphere(lm, "RoseCenterSun", 0.48, Vector3(0.0, 4.2, -8.86), mats["lantern"], 14, 8)
	for i in range(8):
		add_box(lm, "RoseSpoke_%d" % i, Vector3(5.2, 0.12, 0.12), Vector3(0.0, 4.2, -8.94), mats["brass"], Vector3(0.0, 0.0, float(i) * 22.5))

	var rose_light := OmniLight3D.new()
	rose_light.name = "RoseWindowLight"
	rose_light.position = Vector3(0.0, 4.2, -7.8)
	rose_light.light_color = Color("#ffcf6b")
	rose_light.light_energy = 3.4
	rose_light.omni_range = 14.0
	lm.add_child(rose_light)
	lights.append(rose_light)

	for sx in [-6.4, 6.4]:
		var tag := "L" if sx < 0.0 else "R"
		make_pixel_canopy(lm, "IvyCluster_" + tag, Vector3(sx * 0.62, 5.2, -8.2), Vector3(1.25, 1.25, 1.0), mats["foliage"], mats["foliage"])
		add_torus(lm, "SideSunGear_" + tag, 1.15, 1.42, Vector3(sx, 2.8, -7.8), mats["brass"], Vector3(90.0, 0.0, 0.0), 24, 8)

	make_horizon_amphitheater(lm, mats, mats["brass"], mats["foliage"], mats["water"])
	add_anchors_and_nav(root, nav_sources, mats)
	return lights


static func extract_lantern_uvs(root: Node, lights: Array) -> Array:
	var cam := root.get_node_or_null("Camera3D") as Camera3D
	var out: Array = []
	if cam == null:
		return out
	var inv_xform: Transform3D = cam.global_transform.affine_inverse()
	var half_h: float = tan(deg_to_rad(cam.fov) * 0.5)
	var half_w: float = half_h * (1280.0 / 720.0)
	for l in lights:
		if l == null or not is_instance_valid(l):
			continue
		var wp: Vector3 = l.global_position
		var p_cam: Vector3 = inv_xform * wp
		if p_cam.z >= -0.05:
			continue
		var ndc_x: float = p_cam.x / (-p_cam.z * half_w)
		var ndc_y: float = p_cam.y / (-p_cam.z * half_h)
		var u: float = snappedf(0.5 + 0.5 * ndc_x, 0.001)
		var v: float = snappedf(0.5 - 0.5 * ndc_y, 0.001)
		if u < -0.1 or u > 1.1 or v < -0.1 or v > 1.1:
			continue
		out.append({
			"name": str(l.name),
			"u": u,
			"v": v,
			"color": "#" + l.light_color.to_html(false),
			"energy": snappedf(l.light_energy, 0.01),
		})
	return out
