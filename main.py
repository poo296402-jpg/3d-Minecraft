from ursina import *
from random import random
from ursina import camera
from ursina.prefabs.first_person_controller import FirstPersonController
from mesh_terrain import MeshTerrain
from flake import SnowFall
app = Ursina()

window.color = color.rgb(0, 200, 255)
indra = Entity(
    model="sphere",
    texture="sky_sunset",  # or a local image path in your project folder
    scale=10000,
    double_sided=True,
    unlit=True,
)

terrain = MeshTerrain()
subject = FirstPersonController(position=(0, 28, 0))
snowfall = SnowFall(subject)
subject.gravity = 0.0
subject.cursor.visible = True
window.fullscreen = False


def Keyinput(key):
    if window.fullscreen:
        if key == 'f11':
            window.fullscreen = not window.fullscreen
    else:
        if not window.fullscreen:
            window.fullscreen = window.fullscreen

grass_audio = Audio('step.ogg',autoplay=False,loop=False)
snow_audio = Audio('snowStep.mp3', autoplay=False,loop=False)
pX = subject.x
pZ = subject.z

def input(key):
    terrain.input(key)

count = 0
def update():
    global count,pX,pZ, step_audio

    terrain.genTerrain()
    count+=1
    if count == 4:

        count = 0

        terrain.update(subject.position,camera)

    if abs(subject.x - pX) > 1 or abs(subject.z - pZ) > 1:
        pX = subject.x
        pZ = subject.z
        terrain.swirlEngine.reset(pX, pZ)
        if subject.y > 4:
            if snow_audio.playing==False:
                snow_audio.pitch=random()+0.25
                snow_audio.play()
        elif grass_audio.playing==False:
            grass_audio.pitch=random()+0.7
            grass_audio.play()

    blockFound = False
    step = 6
    height = 1.86
    x = str(floor(subject.x + 0.5))
    z = str(floor(subject.z + 0.5))
    y = floor(subject.y + 0.5)
    for i in range(step, -step - 1, -1):
        if terrain.td.get("x" + x + "y" + str(y + i) + "z" + z) == "t":
            target = y + i + height
            blockFound = True
            break
    if blockFound:
        subject.y = lerp(subject.y, target, 6 * time.dt)
    else:
        subject.y -= 9.8 * time.dt


app.run()