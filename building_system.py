from ursina import Vec3,floor

def checkBuild(bsite,td,camF,pos):

    dist = bsite - pos
    mouseInWorld = pos + camF * dist.length()
    mouseInWorld -= camF * 0.75
    x = round(mouseInWorld.x)
    y = floor(mouseInWorld.y)
    z = round(mouseInWorld.z)
    if bsite == Vec3(x,y,z):
        y+=1

    if td.get((x,y,z)) !='g' and td.get((x,y,z)) !=None:
        return None
    return Vec3(x,y,z)

def gapShell(td,bsite):
    from config import six_cube_dirs
    wp = six_cube_dirs
    for i in range(0,6):
        p = bsite + wp[i]
        if td.get((floor(p.x),floor(p.y),floor(p.z)))==None:
            td[(floor(p.x),floor(p.y),floor(p.z))] = "g"