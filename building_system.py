from ursina import Vec3,floor

def checkBuild(bsite,td):
    bsite += Vec3(0,-0.5,0)
    x = floor(bsite.x)
    y = floor(bsite.y+1)
    z = floor(bsite.z)
    if td.get((x,y,z)) !='g' and td.get((x,y,z)) !=None:
        return None
    return Vec3(x,y,z)

def gapShell(td,bsite):
    wp = [  Vec3(0,1,0),
            Vec3(0,-1,0),
            Vec3(-1,0,0),
            Vec3(1,0,0),
            Vec3(0,0,-1),
            Vec3(0,0,1)]
    for i in range(0,6):
        p = bsite + wp[i]
        if td.get((floor(p.x),floor(p.y),floor(p.z)))==None:
            td[(floor(p.x),floor(p.y),floor(p.z))] = "g"