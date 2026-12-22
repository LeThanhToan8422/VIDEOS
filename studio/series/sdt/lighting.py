"""Lighting presets (rim lights / tint / halo) for the Sau Dong Tien backgrounds. Directions point TOWARD the light."""
import stage
stage.LIGHT.update({
 'cafe': dict(lights=[((.8, -.5), (1, .85, .55), .9), ((-.8, -.1), (.55, .8, 1), .45)], tint=((1.05, .99, .9), .2), halo=('dark', .35, .6), feet=1500, cap=.92),
})
