# Original educational scene for the Jesus of Nazareth episode.
from studio import *

N = V(0, 0, 0)       # Nazareth
B = V(1000, 0, 0)    # Bethlehem
E = V(1000, 1000, 0) # Egypt route

# Simple colored map stage, with labels and a route between two towns.
terrain(N, size=(36, 36), color="#d5c28f", kind="sand", hills=0.1, seed=2)
tube([N + V(-3, 0, .15), N + V(0, 1, .15), N + V(3, 0, .15)], .06, M("#496f98"))
text3d("NAZARETH", N + V(-2.5, 0, 1.8), size=0.54, mat="#21344a")
text3d("BETHLEHEM", N + V(2.5, 0, 1.8), size=0.54, mat="#21344a")
for x in (-3, 3):
    cyl(0.25, 0.12, N + V(x, 0, 0.15), "#c14f3d", seg=16, name="town marker")

# Bethlehem night set: warm simple village and a manger focal point.
terrain(B, size=(40, 40), color="#c49b62", kind="sand", hills=0.15, seed=5)
house(B + V(-5, 4, 0), w=5, d=4, h=3.2, wall="#d7bd91", roof="#754936", seed=3)
house(B + V(5, 5, 0), w=5, d=4, h=3.2, wall="#d7bd91", roof="#754936", seed=4)
box((2.2, 0.8, 0.5), B + V(0, 0, 0.25), "#8a6038", bevel=0.08, name="manger")
ball(0.23, B + V(0, -0.1, 0.9), "#f6df9b", name="warm light")

# Nazareth village childhood set.
terrain(N + V(0, 1000, 0), size=(38, 38), color="#92a36b", kind="grass", hills=0.12, seed=8)
house(N + V(-5, 1003, 0), w=5, d=4, h=3, wall="#d9c6a0", roof="#8a563a", seed=9)
house(N + V(5, 1004, 0), w=5, d=4, h=3, wall="#d9c6a0", roof="#8a563a", seed=10)

terrain(E, size=(30, 30), color="#d8b275", kind="sand", hills=0.1)
text3d("EGYPT", E + V(-2.1, 0, 1.8), size=0.62, mat="#21344a")
text3d("NAZARETH", E + V(2.1, 0, 1.8), size=0.62, mat="#21344a")
tube([E + V(-2.1, 0, 1.3), E + V(0, 0, .75), E + V(2.1, 0, 1.3)], .055, M("#496f98"))

# A separate travel set keeps the landscape out of the map shots.
journey = V(-1000, 0, 0)
terrain(journey, size=(90, 75), color="#bd9366", kind="sand", hills=.12, seed=29)
road(journey + V(-30, -3, .08), journey + V(30, -3, .08), w=2, color="#d4ae7c", kind="dirt")
mountains(journey, n=13, color="#b37c61", seed=23, snow=False)
clouds(journey, n=15, seed=11)
for i, x in enumerate((-12, -7, -4.5, 4.8, 7, 11)):
    tree(journey + V(x, 2 + i % 3, 0), h=2.6 + .3 * (i % 3), seed=i, leaf="#78804b")
    rock(journey + V(x * .65, .3, 0), size=.38, seed=i, color="#a77c5f")
    bush(journey + V(x * .8, 1.7, 0), r=.48, seed=i, color="#8d9253")

# Timber shelter and warm light around the manger.
wood = M("#69452e", "wood")
for x in (-2.2, 2.2):
    box((.24, .25, 3), B + V(x, 1, 0), wood)
box((4.7, 2.6, .22), B + V(0, 1.05, 3), wood, rot=(8, 0, 0))
for i in range(7):
    box((.18, 1.5, .065), B + V(-.49 + i * .16, 0, .77), "#d7a455", rot=(0, 0, i * 14))
lantern(B + V(-1.9, .8, 1.2))
warm_light = bpy.data.lights.new("Manger lantern", "POINT")
warm_light.energy = 170
warm_light.color = (1, .48, .20)
warm_light.shadow_soft_size = .65
lamp = bpy.data.objects.new("Manger lantern", warm_light)
bpy.context.collection.objects.link(lamp)
lamp.location = B + V(0, -1.2, 2.15)

village = V(0, 1000, 0)
road(village + V(-14, 0, .06), village + V(14, 0, .06), w=1.8, color="#bc985f", kind="dirt")
mountains(village, n=9, color="#9b9f7b", seed=21, snow=False)
clouds(village, n=10, seed=18)
for i, x in enumerate((-4.2, -2.8, 2.8, 4.2)):
    tree(village + V(x, 2.25, 0), h=2.8 + i * .22, seed=i + 40)
    bush(village + V(x, 1.0, 0), r=.45, seed=i + 20)
crate(village + V(2.1, 1.75, 0), s=.55)
crate(village + V(2.55, 1.95, 0), s=.39, rot=15)

# Colored relief layers give the route cards depth.
for origin, palette in ((N, ("#bdb078", "#9bac6e", "#e0bf85")), (E, ("#caa068", "#d9b778", "#edcd92"))):
    for i, shade in enumerate(palette):
        ridge = [origin + V(x, 3.5 + i * 2.05, z) for x, z in
                 ((-13, 0), (-8, 1.8 + i), (-4, .8), (0, 2.2 + i), (4, .65), (8, 1.6 + i), (13, 0))]
        tube(ridge, .56 + i * .2, M(shade))
    for i, x in enumerate((-3.25, -1.9, 0, 1.85, 3.25)):
        rock(origin + V(x, 1.8, .02), size=.27 + (i % 3) * .08, seed=13 + i, color=palette[0])

travel, birth, egypt, childhood, summary = [T.line(i)[0] for i in range(2, 7)]
mary = char("mary", journey + V(-2, -3, .08), expr="worried")
joseph = char("joseph", journey + V(-0.7, -3, .08))
mary.walk(travel, birth, journey + V(1, -3, .08))
joseph.walk(travel, birth, journey + V(2.3, -3, .08))
char("mary", B + V(-1.1, 0, 0), expr="happy").gesture(birth, egypt, "reach")
char("joseph", B + V(1.1, 0, 0), face=-1, expr="happy")
child = char("jesus_child", village + V(-.8, 0, 0), expr="happy")
child.show(childhood)
child.walk(childhood, summary, village + V(.8, 0, 0))

# Show the two towns through their inhabitants before the journey.
opening_child = char("jesus_child", village + V(0, .85, 0), expr="happy")
opening_child.gesture(.35, 1.8, "wave").hide(1.88)
shot(0, 1.88, village + V(0, .85, 1.05), yaw=(-15, 7), pitch=5, dist=(3.6, 3.15), lens=26, look="golden")
shot(1.88, 4.336, B + V(0, .15, 1.05), yaw=(-17, 6), pitch=8, dist=(5.6, 4.7), lens=25, look="night")
shot(4.336, 6.15, journey + V(-.9, -2.5, 1.35), yaw=(-28, -14), pitch=(13, 8), dist=(9, 7.2), lens=25)
shot(6.15, travel, N + V(0, 0, 1.35), pitch=(7, 10), dist=(16, 15), lens=24, look="golden", fstop=10)
mary.expr(travel + 2.1, "neutral")
joseph.gesture(travel + 1.65, travel + 2.7, "point")
child.gesture(childhood + .7, summary, "wave")
child.bounce(childhood + .5, summary, amp=.065, hz=2.0)
shot(travel, travel + 1.8, journey + V(-1.35, -3, .95), target_b=journey + V(0, -3, .95), yaw=(-19, -10), pitch=10, dist=(7.6, 6.1), lens=26)
shot(travel + 1.8, birth, journey + V(0, -3, .9), target_b=journey + V(1.65, -3, .9), yaw=(12, 3), pitch=8, dist=(5.4, 4.8), lens=25)
shot(birth, egypt, B + V(-.35, 0, .99), yaw=(12, -6), pitch=11, dist=(4.4, 3.55), lens=25, look="night")
shot(egypt, 15.9, B + V(.6, 0, 1.15), yaw=(-13, 5), pitch=5, dist=(4.3, 3.7), lens=28, look="night")
shot(15.9, 17.95, journey + V(1.6, -3, 1), yaw=(5, 21), pitch=(6, 11), dist=(5.4, 6.8), lens=25, look="golden")
shot(17.95, childhood, E + V(0, 0, 1.3), pitch=7, dist=(13, 11), lens=24, fstop=10)
shot(childhood, summary, village + V(-.65, 0, .8), target_b=village + V(.75, 0, .8), pitch=8, dist=(5, 4), lens=27, look="golden")
shot(summary, 24.65, B + V(0, 0, 1.0), yaw=(-16, 1), pitch=11, dist=(6.5, 5.3), lens=25, look="night")
shot(24.65, 27.0, B + V(-.9, 0, 1.1), yaw=(9, -7), pitch=5, dist=(3.9, 3.2), lens=28, look="night")
shot(27.0, 29.754, village + V(.8, 0, 1.05), yaw=(-17, -2), pitch=6, dist=(5, 4.0), lens=27, look="golden")
shot(29.754, T.dur + .1, village + V(.8, 0, 1.03), yaw=(6, 18), pitch=7, dist=(3.7, 3.2), lens=27, look="golden")
