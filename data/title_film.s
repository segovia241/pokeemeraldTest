@ The title film: 256 colors (2 bytes each), then every frame as it goes to the
@ screen, 240x160 bytes. Written by tools/title_mock/animate_fmv.py.

	.section .rodata
	.align 2
	.global gTitleFilm
gTitleFilm:
@ Only the palette and the repeating part (frames 230 to 319) go in: see src/title_film.c
	.incbin "graphics/title_film/film.bin", 0, 512
	.incbin "graphics/title_film/film.bin", 512 + 230 * 38400, 90 * 38400
