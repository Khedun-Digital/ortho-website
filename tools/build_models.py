#!/usr/bin/env python3
"""Rebuild local teaching GLBs and PNG fallbacks from BodyParts3D 4.0 OBJ meshes.
Requires: pip install trimesh numpy matplotlib pillow
The fracture cuts are schematic. They are not patient CT reconstructions.
"""
from pathlib import Path
import numpy as np
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'tools'/'source_mesh'
OUT=ROOT/'docs'/'assets'/'models'
OUT.mkdir(parents=True,exist_ok=True)
tibia=trimesh.load(SRC/'FJ3282.obj',force='mesh',process=False)
fibula=trimesh.load(SRC/'FJ3260.obj',force='mesh',process=False)
x0=(tibia.bounds[0,0]+tibia.bounds[1,0])/2
y0=(tibia.bounds[0,1]+tibia.bounds[1,1])/2
z0=(tibia.bounds[0,2]+tibia.bounds[1,2])/2
scale=1/400 # metre-like display units; source scale retained proportionally

def cut(mesh,height,tilt=0,above=True):
    # Keep one side of z = height + tilt * (x - x0).
    normal=np.array([-tilt,0.,1.])
    if not above:normal=-normal
    return mesh.slice_plane([x0,y0,height],normal,cap=False)

def color(mesh,rgba):
    m=mesh.copy();m.visual.vertex_colors=np.tile(np.array(rgba,dtype=np.uint8),(len(m.vertices),1));return m

def transform(mesh,shift=(0,0,0),rot=0):
    m=mesh.copy()
    if rot:
        t=trimesh.transformations.rotation_matrix(np.deg2rad(rot),[0,1,0],[x0,y0,190]);m.apply_transform(t)
    m.apply_translation(shift)
    # source z superior -> GLB y superior; source y -> display z
    v=m.vertices.copy()
    # BodyParts3D source uses +Y posterior; model-viewer +Z faces camera at 0°.
    # Negate source Y so its anterior cortex faces the Anterior control.
    m.vertices=np.column_stack(((v[:,0]-x0)*scale,(v[:,2]-z0)*scale,(y0-v[:,1])*scale))
    return m

def path_tube(points,radius=.002):
    pieces=[]
    for a,b in zip(points[:-1],points[1:]):
        vec=b-a;length=np.linalg.norm(vec)
        if length<1e-8:continue
        cyl=trimesh.creation.cylinder(radius=radius,height=length,sections=6)
        cyl.apply_transform(trimesh.geometry.align_vectors([0,0,1],vec))
        cyl.apply_translation((a+b)/2)
        pieces.append(cyl)
    return trimesh.util.concatenate(pieces)

# A visible helical surface trace makes the simplified spiral variant legible.
# The bone separation beneath it remains an oblique schematic cut, not a true
# helicoidal fracture surface; this limitation is disclosed in the credits.
theta=np.linspace(-np.pi, np.pi, 80)
spiral_trace=path_tube(np.column_stack((78+9*np.cos(theta),-89+9*np.sin(theta),185+55*theta/(2*np.pi))),radius=1.1)

def render(name,parts):
    scene=trimesh.Scene()
    for j,(mesh,rgba) in enumerate(parts):
        scene.add_geometry(color(transform(mesh),rgba),geom_name=f'{name}-{j}')
    # scene geometry already transformed; save GLB
    (OUT/f'{name}.glb').write_bytes(scene.export(file_type='glb'))
    fig=plt.figure(figsize=(7,7),facecolor='#112d40')
    ax=fig.add_subplot(111,projection='3d',facecolor='#112d40')
    for mesh,rgba in parts:
        mm=transform(mesh)
        # Matplotlib uses Z as vertical; the GLB deliberately uses Y as vertical.
        display=mm.vertices[:,[0,2,1]].copy()
        display[:,0]*=-1  # anterior-facing left leg: fibula on viewer's right
        faces=display[mm.faces]
        coll=Poly3DCollection(faces,facecolor=np.array(rgba[:3])/255,edgecolor='none',alpha=rgba[3]/255)
        ax.add_collection3d(coll)
    ax.set_xlim(-.18,.18);ax.set_ylim(-.18,.18);ax.set_zlim(-.56,.56)
    ax.view_init(elev=13,azim=90,vertical_axis='z')
    ax.set_box_aspect((.55,.5,1.5));ax.set_axis_off()
    fig.text(.5,.93,'KNEE  /  PROXIMAL',ha='center',va='center',color='#b8d8dc',fontsize=13,fontweight='bold')
    fig.text(.5,.07,'ANKLE  /  DISTAL',ha='center',va='center',color='#b8d8dc',fontsize=13,fontweight='bold')
    fig.text(.08,.5,'LEFT',ha='center',va='center',rotation=90,color='#67d7c0',fontsize=13,fontweight='bold')
    fig.savefig(OUT/f'{name}.png',dpi=140,facecolor=fig.get_facecolor(),bbox_inches='tight',pad_inches=.1)
    plt.close(fig)

bone=[226,231,218,255];fib=[115,183,209,255];accent=[255,155,120,255]
base=[(tibia,bone),(fibula,fib)]
render('normal',base)
# Deliberately visible small gaps and displacements help identify simplified cuts.
patterns={
 'transverse':[(cut(tibia,185,0,True),(0,0,3),0,bone),(cut(tibia,185,0,False),(7,0,-4),0,bone)],
 'oblique':[(cut(tibia,185,.55,True),(0,0,3),0,bone),(cut(tibia,185,.55,False),(7,0,-4),0,bone)],
    'spiral':[(cut(tibia,185,.22,True),(0,0,3),0,bone),(cut(tibia,185,.22,False),(7,0,-4),8,bone),(spiral_trace,(0,0,0),0,accent)],
 'wedge':[(cut(tibia,194,-.45,True),(0,0,2),0,bone),(cut(cut(tibia,194,-.45,False),170,.6,True),(12,0,0),0,accent),(cut(tibia,170,.6,False),(3,0,-3),0,bone)],
 'segmental':[(cut(tibia,235,0,True),(0,0,3),0,bone),(cut(cut(tibia,235,0,False),145,0,True),(8,0,0),0,accent),(cut(tibia,145,0,False),(3,0,-3),0,bone)]
}
for name,segments in patterns.items():
    parts=[]
    for m,shift,rot,c in segments:
        if len(m.faces)==0:raise RuntimeError(f'empty segment: {name}')
        mm=m.copy()
        if rot:mm.apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(rot),[0,0,1],[x0,y0,190]))
        mm.apply_translation(shift)
        parts.append((mm,c))
    parts.append((fibula,fib))
    render(name,parts)
    print(name,[(len(m.faces),np.round(m.bounds,1).tolist()) for m,_ in parts])
print('Output:',[(p.name,p.stat().st_size) for p in OUT.glob('*')])
