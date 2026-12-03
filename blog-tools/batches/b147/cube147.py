import numpy as np
cells={(0,2):'R',(0,3):'E',(1,1):'C',(1,2):'D',(2,0):'A',(2,1):'B'}
# roll a cube across net; track which face (normal vector) each cell maps to
start=(2,0); res={start:(0,0,-1)}  # bottom face
# orientation: rotation matrix state
def rot(axis,ang):
    c,s=int(round(np.cos(ang))),int(round(np.sin(ang)))
    if axis=='x': return np.array([[1,0,0],[0,c,-s],[0,s,c]])
    if axis=='y': return np.array([[c,0,s],[0,1,0],[-s,0,c]])
stack=[(start,np.eye(3,dtype=int))]; seen={start}
while stack:
    (r,c),M=stack.pop()
    for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
        n=(r+dr,c+dc)
        if n in cells and n not in seen:
            # rolling: moving in +col (x) -> rotate about y; +row (y) -> rotate about x
            if dc: R=rot('y',-np.pi/2*dc)
            else: R=rot('x',np.pi/2*dr)
            M2=M@R; seen.add(n)
            res[n]=tuple(M2@np.array([0,0,-1])); stack.append((n,M2))
for k,v in res.items(): print(cells[k],v)
