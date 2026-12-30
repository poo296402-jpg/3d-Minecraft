from mesh_terrain import MeshTerrain

def saveMap(subPos,td):
    import os,sys,pickle

    path = os.path.dirname(os.path.abspath(sys.argv[0]))
    os.chdir(path)

    with open('terrain_map.trnx', 'wb') as f:
        map_data = [subPos,td]
        pickle.dump(map_data, f)
        map_data.clear()

def loadMap(subject,terrain):
    import os,sys,pickle,copy
    from ursina import destroy

    path = os.path.dirname(os.path.abspath(sys.argv[0]))
    os.chdir(path)
    with open('terrain_map.trnx', 'rb') as f:
        map_data = pickle.load(f)

    for s in terrain.subsets:
        destroy(s)
    terrain.vd={}
    terrain.td={}
    terrain.subsets=[]
    terrain.setupSubsets()
    terrain.currentSubset=1
    terrain.td = map_data[1]

    i = 0
    for key in terrain.td:
        if terrain.td.get(key)=='t':
            x = key[0]
            y = key[1]
            z = key[2]
            if i>=len(terrain.subsets)-1:
                i=0
            terrain.genBlock(
                x, y, z,
                subset=i,
                gap=False,
                blockType=terrain.getBiome(x, z),
            )
            i+=1 

    terrain.swirlEngine.reset(subject.x,
                              subject.z)

    subject.position=copy.copy(map_data[0])

    for s in terrain.subsets:
        s.model.generate()