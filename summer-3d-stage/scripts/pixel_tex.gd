@tool
class_name PixelTex
extends RefCounted

# Deterministic 64x64 Nearest-filtered PBR pixel-art material synthesizer
# Locked to the Solarpunk Alquemy Art Bible palette.

static func _hash(x: int, y: int, seed_val: int) -> float:
	var n: int = (x * 374761393 + y * 668265263 + seed_val * 1442695041) & 0x7FFFFFFF
	n = ((n >> 13) ^ n) * 1274126177
	n = (n >> 16) ^ n
	return float(n & 0xFFFF) / 65535.0


static func _palette(mode: String) -> Dictionary:
	match mode:
		"act2":
			return {
				"stone_base": Color("#241e22"),
				"stone_light": Color("#382b2e"),
				"stone_dark": Color("#140f13"),
				"seam": Color("#4a1e18"),
				"accent": Color("#ff9a3c"),
				"accent2": Color("#c26a48"),
				"brass": Color("#b0623a"),
				"brass_hi": Color("#efbf4c"),
			}
		"act3":
			return {
				"stone_base": Color("#172038"),
				"stone_light": Color("#253459"),
				"stone_dark": Color("#0b1120"),
				"seam": Color("#070b14"),
				"accent": Color("#b57ad4"),
				"accent2": Color("#79c37c"),
				"brass": Color("#c79b3b"),
				"brass_hi": Color("#f6e7c6"),
			}
		"title":
			return {
				"stone_base": Color("#213a3d"),
				"stone_light": Color("#355c58"),
				"stone_dark": Color("#122227"),
				"seam": Color("#0b151a"),
				"accent": Color("#4b9473"),
				"accent2": Color("#79c37c"),
				"brass": Color("#a3753f"),
				"brass_hi": Color("#efbf4c"),
			}
		_:
			return {
				"stone_base": Color("#294746"),
				"stone_light": Color("#3e6961"),
				"stone_dark": Color("#172a2e"),
				"seam": Color("#0d181c"),
				"accent": Color("#4b9473"),
				"accent2": Color("#79c37c"),
				"brass": Color("#a3753f"),
				"brass_hi": Color("#efbf4c"),
			}


static func _make_mat(
	img: Image,
	emission_img: Image = null,
	metallic: float = 0.05,
	roughness: float = 0.85,
	triplanar: bool = true,
	tri_scale: Vector3 = Vector3(0.45, 0.45, 0.45),
	emission_energy: float = 0.0
) -> StandardMaterial3D:
	var tex := ImageTexture.create_from_image(img)
	var mat := StandardMaterial3D.new()
	mat.albedo_texture = tex
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.metallic = metallic
	mat.roughness = roughness
	mat.uv1_triplanar = triplanar
	mat.uv1_scale = tri_scale
	if emission_img != null:
		var etex := ImageTexture.create_from_image(emission_img)
		mat.emission_enabled = true
		mat.emission_texture = etex
		mat.emission_energy_multiplier = emission_energy
	return mat


static func stone_flagstone(mode: String = "act1", scale_factor: float = 0.48) -> StandardMaterial3D:
	var p := _palette(mode)
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var em: Image = null
	if mode == "act2" or mode == "act3":
		em = Image.create_empty(w, h, false, Image.FORMAT_RGBA8)

	for y in range(h):
		var row: int = y / 16
		var y_in: int = y % 16
		var x_offset: int = (row % 2) * 16
		for x in range(w):
			var tx: int = (x + x_offset) % w
			var col_idx: int = tx / 32
			var x_in: int = tx % 32
			var tile_seed: int = row * 31 + col_idx * 17 + 7
			var n: float = _hash(x, y, 101)
			var tile_tint: float = (_hash(col_idx, row, 29) - 0.5) * 0.14

			var col: Color = p["stone_base"].lerp(p["stone_light"], clampf(0.28 + tile_tint + (n - 0.5) * 0.22, 0.0, 1.0))
			var em_col := Color(0, 0, 0, 1)

			# Crisp bevel highlights on top/left, deep shadow & mortar seam on bottom/right
			if y_in == 0 or x_in == 0:
				col = p["seam"]
				if mode == "act2" and n > 0.35:
					em_col = p["accent"] * 0.85
			elif y_in == 15 or x_in == 31:
				col = p["stone_dark"]
			elif y_in == 1 or x_in == 1:
				col = col.lerp(p["stone_light"], 0.55)
			elif y_in == 14 or x_in == 30:
				col = col.lerp(p["stone_dark"], 0.5)

			# Weathering & thematic inlay details
			if y_in > 1 and y_in < 14 and x_in > 1 and x_in < 30:
				if mode == "act1" or mode == "title":
					var moss_n: float = _hash(x / 2, y / 2, 77)
					var near_edge: bool = (y_in <= 3 or y_in >= 12 or x_in <= 3 or x_in >= 28)
					if (near_edge and moss_n > 0.62) or moss_n > 0.90:
						col = p["accent"] if n < 0.6 else p["accent2"]
				elif mode == "act2":
					var crack: float = _hash(x, y, 303 + tile_seed)
					if crack > 0.965:
						col = p["accent"]
						em_col = p["accent"]
				elif mode == "act3":
					# Fine celestial gold corner inlay dots
					if (x_in == 4 or x_in == 27) and (y_in == 4 or y_in == 11):
						col = p["brass_hi"]
						em_col = p["accent"] * 0.65

			# Ordered pixel dither sparkle
			if ((x + y) % 4 == 0) and n > 0.72:
				col = col.lightened(0.08)

			img.set_pixel(x, y, col)
			if em != null:
				em.set_pixel(x, y, em_col)

	return _make_mat(img, em, 0.08, 0.86, true, Vector3(scale_factor, scale_factor, scale_factor), 1.4 if mode == "act2" else 0.7)


static func sun_dial_floor(mode: String = "act1") -> StandardMaterial3D:
	var p := _palette(mode)
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var em := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	for y in range(h):
		for x in range(w):
			var n := _hash(x, y, 505)
			var checker: bool = ((x / 8) + (y / 8)) % 2 == 0
			var col: Color = p["brass"] if checker else p["stone_dark"]
			var em_col := Color(0, 0, 0, 1)
			if (x % 8 == 0) or (y % 8 == 0):
				col = Color("#070b10")
			elif (x % 8 == 1) or (y % 8 == 1):
				col = p["brass_hi"]
			if (x % 16 == 4) and (y % 16 == 4):
				col = p["accent2"]
				em_col = p["accent"] * 0.6
			if n > 0.8:
				col = col.lightened(0.07)
			img.set_pixel(x, y, col)
			em.set_pixel(x, y, em_col)
	return _make_mat(img, em, 0.68, 0.38, true, Vector3(0.5, 0.5, 0.5), 0.75)


static func brass_metal(patina_level: float = 0.25, scale_factor: float = 0.65) -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var base := Color("#a3753f")
	var dark := Color("#4a3521")
	var hi := Color("#efbf4c")
	var patina := Color("#4b9473")
	for y in range(h):
		for x in range(w):
			var n := _hash(x, y, 811)
			var panel_x := x % 16
			var panel_y := y % 16
			var col := base.lerp(hi, (n - 0.5) * 0.25 + 0.15)
			if panel_x == 0 or panel_y == 0:
				col = dark
			elif panel_x == 1 or panel_y == 1:
				col = hi.lerp(base, 0.25)
			elif (panel_x == 3 or panel_x == 13) and (panel_y == 3 or panel_y == 13):
				col = hi
			elif (panel_x == 4 or panel_x == 14) and (panel_y == 4 or panel_y == 14):
				col = dark
			elif _hash(x / 2, y / 2, 99) < patina_level * 0.45:
				col = col.lerp(patina, 0.65)
			img.set_pixel(x, y, col)
	return _make_mat(img, null, 0.76, 0.34, true, Vector3(scale_factor, scale_factor, scale_factor), 0.0)


static func copper_forged(scale_factor: float = 0.65) -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var base := Color("#9e4e34")
	var dark := Color("#4a221b")
	var hi := Color("#e08b55")
	for y in range(h):
		for x in range(w):
			var n := _hash(x, y, 431)
			var px := x % 16
			var py := y % 16
			var col := base.lerp(hi, (n - 0.5) * 0.3 + 0.12)
			if px == 0 or py == 0:
				col = dark
			elif px == 1 or py == 1:
				col = hi.lerp(base, 0.3)
			elif (px == 3 or px == 13) and (py == 3 or py == 13):
				col = hi
			img.set_pixel(x, y, col)
	return _make_mat(img, null, 0.74, 0.38, true, Vector3(scale_factor, scale_factor, scale_factor), 0.0)


static func terracotta_pot() -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var base := Color("#b85f3e")
	var dark := Color("#6b2f24")
	var hi := Color("#df8c5c")
	var band := Color("#efbf4c")
	for y in range(h):
		for x in range(w):
			var n := _hash(x, y, 211)
			var col := base.lerp(hi, (n - 0.5) * 0.25)
			if y % 16 == 0 or y % 16 == 15:
				col = dark
			elif y % 16 == 2:
				col = band
			elif x % 8 == 0:
				col = col.darkened(0.14)
			img.set_pixel(x, y, col)
	return _make_mat(img, null, 0.12, 0.72, true, Vector3(0.8, 0.8, 0.8), 0.0)


static func botanical_foliage(mode: String = "act1") -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var dark := Color("#163834") if mode != "act3" else Color("#242442")
	var mid := Color("#3f8264") if mode != "act3" else Color("#4a5e8f")
	var hi := Color("#79c37c") if mode != "act3" else Color("#8fd3e8")
	var bloom := Color("#efbf4c") if mode == "act1" else (Color("#ff9a3c") if mode == "act2" else Color("#b57ad4"))
	for y in range(h):
		for x in range(w):
			var cluster := _hash(x / 3, y / 3, 613)
			var fine := _hash(x, y, 619)
			var col := mid
			if cluster < 0.35:
				col = dark
			elif cluster > 0.72:
				col = hi
			if fine > 0.965:
				col = bloom
			elif fine > 0.84:
				col = col.lightened(0.1)
			img.set_pixel(x, y, col)
	return _make_mat(img, null, 0.02, 0.82, true, Vector3(0.9, 0.9, 0.9), 0.0)


static func emissive_glass(glow_color: Color, energy: float = 2.6, frame_color: Color = Color("#181e24")) -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var em := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	for y in range(h):
		for x in range(w):
			var border: bool = (x % 16 == 0) or (y % 16 == 0) or (x % 16 == 15) or (y % 16 == 15)
			var diag: bool = ((x + y) % 16 == 0) or ((x - y + 64) % 16 == 0)
			var n := _hash(x, y, 919)
			if border or diag:
				img.set_pixel(x, y, frame_color)
				em.set_pixel(x, y, Color(0, 0, 0, 1))
			else:
				var c := glow_color.lerp(Color("#fff4d2"), 0.25 if n > 0.65 else 0.0)
				img.set_pixel(x, y, c)
				em.set_pixel(x, y, c)
	return _make_mat(img, em, 0.1, 0.25, true, Vector3(0.9, 0.9, 0.9), energy)


static func dark_stone_parapet(mode: String = "act1") -> StandardMaterial3D:
	var p := _palette(mode)
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	for y in range(h):
		for x in range(w):
			var n := _hash(x, y, 733)
			var bx := x % 16
			var by := y % 16
			var col: Color = p["stone_dark"].lerp(p["stone_base"], 0.35 + (n - 0.5) * 0.2)
			if by == 0 or bx == 0:
				col = Color("#070b10")
			elif by == 1:
				col = p["stone_light"]
			if mode == "act1" and by <= 3 and _hash(x / 2, y, 88) > 0.55:
				col = p["accent"]
			img.set_pixel(x, y, col)
	return _make_mat(img, null, 0.06, 0.88, true, Vector3(0.6, 0.6, 0.6), 0.0)


static func water_canal(mode: String = "act1") -> StandardMaterial3D:
	var w := 64
	var h := 64
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	var em: Image = null
	var c1 := Color("#16494c")
	var c2 := Color("#2e7d78")
	var hi := Color("#8fd3e8")
	var energy := 0.25
	if mode == "act2":
		c1 = Color("#8f2414")
		c2 = Color("#e05a1e")
		hi = Color("#ffd56b")
		energy = 2.4
		em = Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	elif mode == "act3":
		c1 = Color("#1e2347")
		c2 = Color("#4d3e80")
		hi = Color("#b57ad4")
		energy = 1.4
		em = Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	else:
		em = Image.create_empty(w, h, false, Image.FORMAT_RGBA8)

	for y in range(h):
		for x in range(w):
			var wave := sin(float(x) * 0.35 + float(y) * 0.18) * 0.5 + 0.5
			var n := _hash(x, y, 555)
			var col := c1.lerp(c2, wave * 0.7 + n * 0.25)
			if n > 0.94:
				col = hi
			img.set_pixel(x, y, col)
			em.set_pixel(x, y, col * 0.55 if mode != "act1" else Color(0.05, 0.16, 0.15, 1))
	return _make_mat(img, em, 0.22, 0.16, true, Vector3(0.55, 0.55, 0.55), energy)
