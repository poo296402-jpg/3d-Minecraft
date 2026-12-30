from ursina import *

mob = FrameAnimation3d('cow', fps=20)



for frame in mob.frames:
    frame.texture = 'cow.png'

mob.position = Vec3(0, -2.9, 10)
mob.turnspeed = 1
mob.speed = 2
mob.pause()
mob.is_playing = False


def collide_wall(cow, td):
    step = 2
    how_close = 0.55
    base_pos = Vec3(cow.x, cow.y, cow.z)

    def check_bump(point):
        px, py, pz = round(point.x), round(point.y), round(point.z)
        for i in range(1, step + 1):
            if td.get((px, py + i, pz)) == 't':
                return True
        return False

    forward = Vec3(cow.forward.x, 0, cow.forward.z)
    if forward.length() > 0:
        forward = forward.normalized()
    left = Vec3(cow.left.x, 0, cow.left.z)
    right = Vec3(cow.right.x, 0, cow.right.z)
    back = Vec3(cow.back.x, 0, cow.back.z)

    for direction in (forward, -forward):
        probe = base_pos + direction * how_close
        if (
            check_bump(probe)
            or check_bump(probe + left * how_close * 0.5)
            or check_bump(probe + right * how_close * 0.5)
        ):
            return True

    for direction in (left, right):
        probe = base_pos + direction * how_close
        if (
            check_bump(probe)
            or check_bump(probe + forward * how_close * 0.5)
            or check_bump(probe + back * how_close * 0.5)
        ):
            return True

    return False


def terrain_walk(cow, td):
    if cow.y < -100:
        cow.y = 28
        return

    x = floor(cow.x + 0.5)
    z = floor(cow.z + 0.5)
    y = floor(cow.y + 0.5)

    for i in range(24, -25, -1):
        if td.get((x, y + i, z)) == 't':
            target = y + i + 1
            cow.y = lerp(cow.y, target, 6 * time.dt)
            return

    cow.y -= 9.8 * time.dt


def mob_movement(sub_pos, cow, td):
    temp_or = cow.rotation_y
    cow.lookAt(sub_pos)
    cow.rotation = Vec3(0, cow.rotation.y + 180, 0)
    cow.rotation_y = lerp(temp_or, cow.rotation_y, cow.turnspeed * time.dt)

    intimacy_dist = 5
    dist = sub_pos - cow.position
    prev_position = Vec3(cow.position)

    if dist.length() > intimacy_dist:
        target_position = cow.position - cow.forward * cow.speed * time.dt
        cow.position = lerp(cow.position, target_position, 8 * time.dt)

        if collide_wall(cow, td):
            cow.position = prev_position
            if cow.is_playing:
                cow.pause()
                cow.is_playing = False
        else:
            if not cow.is_playing:
                cow.resume()
                cow.is_playing = True
    else:
        if cow.is_playing:
            cow.pause()
            cow.is_playing = False

    terrain_walk(cow, td)
