extends SceneTree
var scr: Node
func _initialize() -> void:
	_run()
func snap(n: String) -> void:
	await process_frame
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png("/tmp/godot/out_%s.png" % n)
	print(n, " state=", scr.state)
func settle(s: int) -> void:
	for i: int in 600:
		await process_frame
		if scr.state == s: break
func _run() -> void:
	await process_frame
	root.content_scale_size = Vector2i(640, 360)
	TranslationServer.set_locale("es")
	scr = load("res://addons/tessera_pokebw2/screens/gender_select/bw2_gender_select_screen.tscn").instantiate()
	root.add_child(scr)
	scr.set_anchors_preset(Control.PRESET_FULL_RECT)
	if scr.state == 0 and scr.shown.is_empty(): scr._opened()
	await create_timer(0.3).timeout
	await snap("0_opening")
	await settle(2)
	await snap("1_boy_front")
	scr.show_front(1)
	await create_timer(0.17).timeout
	await snap("2_moving")
	await settle(2)
	await snap("3_girl_front")
	scr.show_front(0)
	await settle(2)
	scr.choose()
	await create_timer(0.4).timeout
	await snap("4_deciding")
	await settle(4)
	await snap("5_confirm")
	quit()
