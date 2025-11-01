from ursina import *
from ursina.shaders import lit_with_shadows_shader
import math

app = Ursina()
Entity.default_shader = lit_with_shadows_shader

#adding the object cube
cube = Entity(
    model='cube',
    color=color.yellow,
    scale=0.5,
    position=(0, 0, 0),
    collider='box'
)
cube.rotation = (0, 0, 0)          # lock initial rotation

# camera positions 
camera.position = (0, 3, -8)
camera.look_at(cube.position)

mouse_sensitivity = 100
yaw = 0
pitch = 20
distance = 8

def update():
    global yaw, pitch, distance

    #force to stop rotation
    cube.rotation = (0, 0, 0)

    # Orbit with mouse(not with accuracy)
    if mouse.velocity != (0, 0):
        yaw   += mouse.velocity[0] * mouse_sensitivity
        pitch -= mouse.velocity[1] * mouse_sensitivity
        pitch = clamp(pitch, -80, 80)

        rp = math.radians(pitch)
        ry = math.radians(yaw)
        x = distance * math.cos(rp) * math.sin(ry)
        y = distance * math.sin(rp)
        z = distance * math.cos(rp) * math.cos(ry)

        camera.position = (x, y, z)
        camera.look_at(cube.position)

def input(key):
    global distance
    if key == 'scroll up':
        distance = max(distance - 0.5, 3)
    elif key == 'scroll down':
        distance = min(distance + 0.5, 20)

#lighting and shadows
light = DirectionalLight()
light.look_at(Vec3(1, -1, -1))
light.shadow_resolution = 2048
light.shadow_bias = 0.0005
light.cast_shadows = True

AmbientLight(color=color.rgba(100, 100, 100, 0.5))

# --- NO GROUND PLANE ---

app.run()