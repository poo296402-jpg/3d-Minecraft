from ursina import Entity, color, floor,Vec3

bte = Entity(model='cube', color=color.rgba(1, 1, 0, 0.4))
bte.scale = 1.001

def highlight(pos, cam, td):
    for i in range(1, 15):
        wp = pos +Vec3(0,1.86,0) + cam.forward * (i*0.5)
        x = round(wp.x)
        y = floor(wp.y)
        z = round(wp.z)
        bte.x = x
        bte.y = y + 0.5
        bte.z = z
        if td.get((x,y,z)) == "t":
            bte.visible = True
            break
        else:
            bte.visible = False

def mine(td,vd,subsets):
    if not bte.visible: return

    wv = vd.get((floor(bte.x),floor(bte.y-0.5),floor(bte.z)))
    if not wv: return

    for i in range(wv[1],wv[1]+36):
        subsets[wv[0]].model.vertices[i] = subsets[wv[0]].model.vertices[wv[1]]

    subsets[wv[0]].model.generate()
    td[(floor(bte.x),floor(bte.y-0.5),floor(bte.z))] = 'g'
    vd[(floor(bte.x),floor(bte.y-0.5),floor(bte.z))] = None
    return (bte.position + Vec3(0, -0.5, 0), wv[0])