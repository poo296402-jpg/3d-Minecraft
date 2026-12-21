from ursina import *
import random as ra
from ursina.prefabs.first_person_controller import FirstPersonController
from ursina.shaders import lit_with_shadows_shader
from panda3d.core import BitMask32
from mesh_terrain import MeshTerrain
from flake import SnowFall
from bump_system import *


app = Ursina()
from mob_system import mob, mob_movement

# Camera & Shadow Masks
MAIN_MASK = BitMask32.bit(1)
SHADOW_MASK = BitMask32.bit(2)
application.base.camNode.set_camera_mask(MAIN_MASK)

lit_with_shadows_shader.default_input['shadow_color'] = Vec4(0.05, 0.08, 0.15, 0.45)
Entity.default_shader = lit_with_shadows_shader

# Use normalized Vec4 (0.0 to 1.0) so light intensity never exceeds 1.0
sun = DirectionalLight(
    shadows=True,
    shadow_map_resolution=(1024, 1024),
    color=Vec4(0.65, 0.62, 0.58, 1.0),
)
sun.look_at(Vec3(-1, -1.5, -1))
sun._light.get_lens().set_film_size(50, 50)
sun._light.get_lens().set_near_far(1, 100)

ambient = AmbientLight(color=Vec4(0.35, 0.37, 0.40, 1.0))

# Sky & Environment
window.color = color.rgb(0, 200, 255)
window.fullscreen = False
window.borderless = True

indra = Entity(
    model="sphere",
    texture="sky_sunset",
    scale=10000,
    double_sided=True,
    unlit=True,
    shader=None,
)
indra.hide(SHADOW_MASK)

terrain = MeshTerrain()
subject = FirstPersonController(position=(0, 0, 0))
subject.gravity = 0.0
subject.cursor.visible = True
subject.frog = False
subject.runSpeed = 12
subject.walkSpeed = 4
camera.clip_plane_far = 20000
camera.dash = 10

scene.fog_color = color.hex("#A7A69D")
scene.fog_density = (10, 50)
# Note: Do NOT call subject.hide(MAIN_MASK) here, or it will hide player_body from the shadow camera!

# Shadow-casting proxy body for the player
player_body = Entity(
    parent=subject,
    model='cube',
    scale=(0.8, 1.8, 0.8),
    y=0.9,
)
player_body.hide(MAIN_MASK)

# Weather
snowfall = SnowFall(subject)
for flake in snowfall.flakes:
    flake.unlit = True
    flake.shader = None
    flake.hide(SHADOW_MASK)

# Initial Terrain Generation
for i in range(128):
    terrain.genTerrain()

# Audio & Tracking
grass_audio = Audio('step.ogg', autoplay=False, loop=False)
snow_audio = Audio('snowStep.mp3', autoplay=False, loop=False)
pX = subject.x
pZ = subject.z
count = 0
last_snow = None


def input(key):
    if key == 'escape':
        application.quit()
        return
    if key == 'f11':
        window.fullscreen = not window.fullscreen
    terrain.input(key)
    if key == 'space':
        subject.frog = True


def update():
    global count, pX, pZ, last_snow

    # Keep skybox centered on camera so you don't clip outside it
    indra.position = camera.world_position

    # Keep shadow frustum centered and aimed at player
    sun.position = subject.position + Vec3(20, 30, 20)
    sun.look_at(subject.position)

    count += 1
    if count == 4:
        count = 0
        for i in range(4):
            terrain.genTerrain()

    terrain.update(subject.position, camera)

    if mob is not None:
        mob_movement(subject.position, mob, terrain.td)

    # Toggle snow & fog only when crossing y > 2
    should_snow = subject.y > 2
    if should_snow != last_snow:
        last_snow = should_snow
        scene.fog_density = (10, 50) if should_snow else (1000, 10500)
        for flake in snowfall.flakes:
            flake.enabled = should_snow
            flake.visible = should_snow

    # Footstep audio & terrain swirl updates
    if abs(subject.x - pX) > 1 or abs(subject.z - pZ) > 1:
        pX = subject.x
        pZ = subject.z
        terrain.swirlEngine.reset(pX, pZ)
        if subject.y > 4:
            if not snow_audio.playing:
                snow_audio.pitch = ra.random() + 0.25
                snow_audio.play()
        elif not grass_audio.playing:
            grass_audio.pitch = ra.random() + 0.7
            grass_audio.play()

    bumpWall(subject, terrain)
    if held_keys['shift'] and held_keys['w']:
        subject.speed = subject.runSpeed
        if camera.fov < 100:
            camera.fov += camera.dash * time.dt
    else:
        subject.speed = subject.walkSpeed
        if camera.fov > 90:
            camera.fov -= camera.dash * 4 * time.dt
            if camera.fov < 90:
                camera.fov = 90


app.run()