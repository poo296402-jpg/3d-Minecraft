from ursina import Vec3, held_keys, time, lerp

def bumpWall(subject, terrain):

    blockFound = False
    step = 2
    jumpHeight = 3
    height = 1.86
    x = round(subject.x)
    z = round(subject.z)
    y = round(subject.y)
    def checkBump(inF):
        for i in range(1, step + 1):
            if terrain.td.get((round(inF.x), round(inF.y + i), round(inF.z))) == 't':
                return True
        return False
    howClose = 0.55
    rPos = Vec3(x, y, z)
    subFor = subject.forward
    subFor.y = 0
    #forward
    bDir = rPos + subFor * howClose
    if (checkBump(bDir) or
        checkBump(bDir + subject.left * howClose * 0.5) or
        checkBump(bDir + subject.right * howClose * 0.5)):
        held_keys['w'] = 0
    #behind
    bDir = rPos - subFor * howClose
    if (checkBump(bDir) or
        checkBump(bDir + subject.left * howClose * 0.5) or
        checkBump(bDir + subject.right * howClose * 0.5)):
        held_keys['s'] = 0
    #left
    subFor = subject.left
    subFor.y = 0
    bDir = rPos + subFor * howClose
    if (checkBump(bDir) or
        checkBump(bDir + subject.forward * howClose * 0.5) or
        checkBump(bDir + subject.back * howClose * 0.5)):
        held_keys['a'] = 0
    #right
    bDir = rPos - subFor * howClose
    if (checkBump(bDir) or
        checkBump(bDir + subject.forward * howClose * 0.5) or
        checkBump(bDir + subject.back * howClose * 0.5)):
        held_keys['d'] = 0


    for i in range(-step, step):
        if terrain.td.get((x, y + i, z)) == 't':
            if terrain.td.get((x, y + i + 2, z)) == 't':
                target = y + i + height + 2
                blockFound = True
                break
        if terrain.td.get((x, y + i, z)) == 't':
            if terrain.td.get((x, y + i + 1, z)) == 't':
                target = y + i + height + 1
                blockFound = True
                break
            target = y + i + height
            blockFound = True
            break
    if blockFound == True:
        subject.y = lerp(subject.y, target, 6 * time.dt)
        if subject.frog is True:
            subject.frog = False
            subject.y += jumpHeight
    else:
        subject.y -= 9.8 * time.dt
