from ursina import Vec3 , Vec4

six_cube_dirs = [Vec3(0,1,0),
                 Vec3(0,-1,0),
                 Vec3(-1,0,0),
                 Vec3(1,0,0),
                 Vec3(0,0,-1),
                 Vec3(0,0,1)
                ]

minerals = {
                'grass': (8,7),
                'soil': (10,7),
                'stone': (8,5),
                'concrete':(9,6),
                'ice': (9,7),
                'snow': (8,6),
                'ruby': (9,6,Vec4(1,0,0,1))
            }

mins = list(minerals.keys())