from ursina import *
from perlin import Perlin
from random import random
from swirl_engine import SwirlEngine
from mining_system import *
from building_system import *

class MeshTerrain:
    def __init__(self):

        self.block = load_model("block.obj")

        if not self.block.normals:
            self.block.generate_normals()

        self.textureAtlas = "texture_atlas_3.png"
        self.numVertices = len(self.block.vertices)

        self.subsets = []
        self.numSubsets = 1024
        self.subWidth = 6
        self.swirlEngine = SwirlEngine(self.subWidth)
        self.currentSubset = 0

        self.td = {}

        self.vd = {}

        self.perlin = Perlin()

        for i in range(0, self.numSubsets):
            e = Entity(
                model=Mesh(),
                texture=self.textureAtlas,
            )
            if e.texture is not None and e.texture.width:
                e.texture_scale *= 64 / e.texture.width
            self.subsets.append(e)

    def update(self,pos,cam):
        highlight(pos,cam,self.td)

    def input(self, key):
        if key == 'left mouse up'and bte.visible:
            epi = mine(self.td, self.vd, self.subsets)
            if epi != None:
                self.genWalls(epi[0], epi[1])
                self.subsets[epi[1]].model.generate()

        if bte.visible and key == 'right mouse up':
            bsite = checkBuild(bte.position,self.td)
            if bsite != None and self.getBiome(bsite.x, bsite.z) == 'ice':
                self.genBlock(floor(bsite.x),floor(bsite.y),floor(bsite.z),subset=0,blockType='ice')
                gapShell(self.td,bsite)
                self.subsets[0].model.generate()
            else:
                self.genBlock(floor(bsite.x),floor(bsite.y),floor(bsite.z),subset=0,blockType='grass')
                gapShell(self.td,bsite)
                self.subsets[0].model.generate()
            
    def genWalls(self,epi,subset):
        if epi==None: return
        wp = [  Vec3(0,1,0),
                Vec3(0,-1,0),
                Vec3(-1,0,0),
                Vec3(1,0,0),
                Vec3(0,0,-1),
                Vec3(0,0,1)]
        for i in range(0,6):
            np = epi +wp[i]
            if self.td.get( (floor(np.x),
                            floor(np.y),
                            floor(np.z)))==None:
                self.genBlock(np.x,np.y,np.z,subset,gap=False,blockType='soil')

    def genBlock(self, x, y, z,subset=-1,gap=True,blockType='grass'):
        if subset==-1: subset=self.currentSubset
        model = self.subsets[subset].model

        model.vertices.extend([Vec3(x, y, z) + v for v in self.block.vertices])
        model.normals.extend(self.block.normals)
        # Record terrain in dictionary :)
        self.td[(floor(x),floor(y),floor(z))] = "t"

        if gap==True:
            key = ((floor(x),floor(y+1),floor(z)))
            if self.td.get(key)==None:
                self.td[key] = "g"

        vob = (subset,len(model.vertices)-37)
        self.vd[(floor(x),floor(y),floor(z))] = vob

        #decide tint for color of block
        c = random()-0.5
        model.colors.extend((Vec4(1 - c, 1 - c, 1 - c, 1),) * self.numVertices)

        # This is the texture atlas co-ord for grass :)
        


        if y > 2:
            blockType = 'snow'

        if y < -20 and blockType == 'soil':
            blockType = 'stone'

        if blockType =='grass':
            uu = 8
            uv = 7
        if blockType =='soil':
            uu = 10
            uv = 7
        if blockType=='stone':
            uu = 8
            uv = 5
        if blockType=='ice':
            uu = 9
            uv = 7
        if blockType=='snow':
            uu = 8
            uv = 6


          
            
        if self.block.uvs:
            model.uvs.extend([Vec2(uu, uv) + u for u in self.block.uvs])

    def getBiome(self, wx, wz):
        biome_val = self.perlin.pNoise([wx / 800.0 + 10.0, wz / 800.0 + 10.0])
        if biome_val > 0.05:
            return 'ice'
        return 'grass'

    def genTerrain(self):

        x = floor(self.swirlEngine.pos.x)
        z = floor(self.swirlEngine.pos.y)
        d = int(self.subWidth * 0.5)

        for k in range(-d, d):
            for j in range(-d, d):
                wx = x + k
                wz = z + j
                y = floor(self.perlin.getHeight(x + k, z + j))
                if self.td.get( (floor(x+k),
                                 floor(y),
                                floor(z+j)))==None:
                    self.genBlock(x + k, y, z + j,blockType = self.getBiome(wx, wz))
                    

        self.subsets[self.currentSubset].model.generate()
        if self.currentSubset<self.numSubsets-1:
            self.currentSubset +=1
        else: self.currentSubset=0
        self.swirlEngine.move()