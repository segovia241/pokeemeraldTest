extends SceneTree
func _initialize() -> void:
	for who: String in ["boy", "girl"]:
		var o: Node = load("res://addons/tessera_pokebw2/screens/gender_select/bw2_gender_option_%s.tscn" % who).instantiate()
		root.add_child(o)
		var p: AnimationPlayer = o.get("animation_player")
		p.play(&"choose"); p.pause()
		for pose: String in ["idle_time", "front_time", "back_time", "chosen_time", "dismissed_time"]:
			p.seek(float(o.get(pose)), true)
			var b: Node2D = o.get_node("Stage/Band"); var f: Node2D = o.get_node("Stage/Body")
			print(who, " ", pose, " ", o.get(pose), " band ", b.position, b.scale, " lit ", b.get_node("Lit").visible, " | body ", f.position, f.scale, " a", f.modulate.a, " lit ", f.get_node("Lit").visible)
	quit()
