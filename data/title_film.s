@ The title film: 256 colors (2 bytes each), then every frame as it goes to the
@ screen, 240x160 bytes. Written by tools/title_mock/animate_fmv.py.

	.section .rodata
	.align 2
	.global gTitleFilm
gTitleFilm:
	.incbin "graphics/title_film/film.bin"
