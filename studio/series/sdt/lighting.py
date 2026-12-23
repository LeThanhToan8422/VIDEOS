"""Lighting presets (rim lights / tint / halo) for the Sau Dong Tien backgrounds. Directions point TOWARD the light."""
import stage
stage.LIGHT.update({
 'cafe': dict(lights=[((.8, -.5), (1, .85, .55), .9), ((-.8, -.1), (.55, .8, 1), .45)], tint=((1.05, .99, .9), .2), halo=('dark', .35, .6), feet=1500, cap=.92),
 'home': dict(lights=[((.8, -.4), (1, .8, .5), .8), ((-.8, -.1), (.6, .8, 1), .3)], tint=((1.04, .97, .88), .22), halo=('dark', .3, .6), feet=1500, cap=.92),
 'home_night': dict(lights=[((.8, -.2), (1, .75, .4), .9), ((-.8, -.3), (.5, .65, 1), .5)], tint=((.95, .93, 1.0), .2), halo=('dark', .3, .6), feet=1500, cap=.9),
 'street': dict(lights=[((.8, -.5), (1, .9, .6), .9), ((-.8, -.1), (.6, .8, 1), .4)], tint=((1.04, 1.0, .92), .18), halo=('dark', .3, .6), feet=1500, cap=.92),
 'street_dusk': dict(lights=[((.8, -.3), (1, .7, .4), 1.0), ((-.8, -.2), (.5, .6, 1), .5)], tint=((1.0, .93, .95), .22), halo=('dark', .3, .6), feet=1500, cap=.9),
 'goldshop': dict(lights=[((.0, -1), (1, .9, .6), .9), ((-.8, -.1), (1, .8, .5), .5)], tint=((1.05, .98, .85), .2), halo=('dark', .3, .6), feet=1500, cap=.92),
})
