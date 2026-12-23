extends SceneTree
## Prints, for each of the two choices, every frame (60 a second) of its two animations:
## who animation frame band_x band_scale_y band_lit body_x body_y body_scale body_alpha body_lit
func _initialize() -> void:
	for who: String in ["boy", "girl"]:
		var o: Node = load("res://addons/tessera_pokebw2/screens/gender_select/bw2_gender_option_%s.tscn" % who).instantiate()
		root.add_child(o)
		var p: AnimationPlayer = o.get("animation_player")
		for anim: StringName in [&"open", &"choose"]:
			p.play(anim); p.pause()
			for f: int in int(round(p.get_animation(anim).length * 60.0)) + 1:
				p.seek(f / 60.0, true)
				var b: Node2D = o.get_node("Stage/Band"); var g: Node2D = o.get_node("Stage/Body")
				print("ROW %s %s %d %f %f %d %f %f %f %f %d" % [who, anim, f, b.position.x, b.scale.y, int(b.get_node("Lit").visible), g.position.x, g.position.y, g.scale.x, g.modulate.a, int(g.get_node("Lit").visible)])
	quit()
