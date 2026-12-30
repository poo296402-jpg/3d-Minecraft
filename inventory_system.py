from ursina import *

hotbar = Entity(model='quad',parent=camera.ui)
hotbar.scale_y = 0.088
hotbar.scale_x = 0.69
hotbar.y = -0.49 + hotbar.scale_y*0.5
hotbar.texture = 'hotbar.png'

class Hotspot(Entity):

    scaler = hotbar.scale_y = 0.088 * 0.9

    def __init__(self):
        super().__init__()
        self.model='quad'
        self.parent=camera.ui
        self.scale_y=Hotspot.scaler
        self.scale_x=self.scale_y
        self.z = -0.01
        self.texture='hotbar_hotspot.png'
        self.onHotbar=False
        self.visible=False
        self.occupied = False
        self.blockType = 'grass'

hotspots=[]

for i in range(1):
    bud=Hotspot()
    bud.onHotbar = True
    bud.visible=True
    bud.y=hotbar.y
    padding=(hotbar.scale_x-bud.scale_x*9)*0.5
    bud.x=hotbar.x-hotbar.scale_x*0.5 + bud.scale_x*0.5 + padding + i*bud.scale_x
    hotspots.append(bud)

def inv_input(key,subject,mouse):
    if key=='e' and subject.enabled:
        subject.disable()
        mouse.locked=False
    elif key=='e' and not subject.enabled:
        subject.enable()
        mouse.locked=True
