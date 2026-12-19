"""Noise Fest MG24 Sense / all dimensions in mm, Z is up."""
import cadquery as cq
import trimesh, math, os, zipfile
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
W=cq.Workplane
gap=.25
px,py=20.955+2*gap,17.78+2*gap
key_x,key_y=9.395,6.582
def block(x,y,z,w,d,h,r=0):
    b=W('XY').box(w,d,h,centered=(True,True,False))
    if r:b=b.edges('|Z').fillet(r)
    return b.translate((x,y,z))
def pin(x,y,z,r,h):
    return W('XY').circle(r).extrude(h).translate((x,y,z))
def shell(z,h,face):
    return block(0,0,z,26.4,28.8,h,3.8).faces(face).edges().chamfer(.85)
# 3.2 mm PCB seat, 1.6 mm board. Four underside counterbores.
base=shell(0,4.6,'<Z').cut(block(0,0,3.2,px,py,3,1.85))
base=base.cut(block(0,0,1.5,19.3,15.6,4,1.4))
lid=shell(4.6,6,'>Z').cut(block(0,0,4,23.6,18.7,5.2,1.1))
for x in (-8.3,8.3):
    for y in (-11.7,11.7):
        base=base.cut(pin(x,y,-1,1.15,7)).cut(pin(x,y,-1,2.07,2.75))
        lid=lid.cut(pin(x,y,4,.84,5.15))
# USB shell and plug relief
port=block(10,0,3.26,12,12.6,5.65).edges('|X').fillet(1.25)
base=base.cut(port)
lid=lid.cut(port)
for y in (-8.92,8.92):
    for x in (-3,3):
        lid=lid.union(block(x,y,5,2,1.45,4.4))
# U slot, recessed flexible web, plunger and tactile ring
# Semicircular tongue, concentric slot with round relief ends
outer=pin(key_x,key_y,8.9,2.265,3)
inner=pin(key_x,key_y,8.7,1.615,4)
arc=outer.cut(inner).intersect(block(key_x+2,key_y,8,4,6,5))
lid=lid.cut(arc)
for y in (key_y-1.94,key_y+1.94):
    lid=lid.cut(block((key_x-1.55)/2,y,8.9,key_x+1.55,.65,3))
    lid=lid.cut(pin(-1.55,y,8.9,.325,3))
lid=lid.cut(block((key_x-1.55)/2,key_y,8.8,key_x+1.55,3.7,.99))
lid=lid.cut(pin(key_x,key_y,8.8,1.86,.99))
lid=lid.union(pin(key_x,key_y,5.54,.72,4.4))
lid=lid.cut(pin(key_x,key_y,10.3,1.13,1).cut(pin(key_x,key_y,10,.68,2)))
# Honeycomb aligned with U12
for j in range(-2,3):
    for i in range(-2,3):
        if abs(i+j)>2:continue
        x=-5.76+2.03*(i+j/2)
        y=-5.174+1.758*j
        if y<-8.25:continue
        lid=lid.cut(W('XY').polygon(6,1.72).extrude(3).rotate((0,0,0),(0,0,1),30).translate((x,y,8.7)))
colors=['#12C9CA']*2
parts=[base,lid]
assert base.intersect(lid).val().Volume()<1e-6
ref=Path('../.local/mg24-reference.step')
if ref.exists():
    pcb=cq.importers.importStep(str(ref)).translate((-108.4612,72.876,3.2))
    for part in parts:
        print('STEP overlap mm3',sum(s.Volume() for s in part.intersect(pcb).solids().vals()))
assembly=cq.Assembly()
for name,part,rgb in zip(['Base','Cover'],parts,colors):
    assembly.add(part,name=name,color=cq.Color(*[int(rgb[i:i+2],16)/255 for i in (1,3,5)]))
assembly.export('mg24-enclosure.step')
def down(part):
    return part.rotate((0,0,0),(1,0,0),180).translate((0,0,10.6))
def mesh(p,file):
    assert p.val().isValid()
    cq.exporters.export(p,file,tolerance=.015,angularTolerance=.1)
    m=trimesh.load(file)
    print(file,m.is_volume,m.body_count,m.bounds)
    assert m.is_volume
    return m
a=mesh(base,'mg24-base.stl')
b=mesh(down(lid),'mg24-cover.stl')
def obj(i,m,color):
    v=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(v) for v in m.vertices)
    f=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)
    return f'<object id="{i}" type="model" pid="1" pindex="{color}"><mesh><vertices>{v}</vertices><triangles>{f}</triangles></mesh></object>'
xml="""<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><basematerials id="1"><base name="Cyan" displaycolor="#12C9CA"/></basematerials>"""
xml+=obj(2,a,0)+obj(3,b,0)
xml+='''</resources><build><item objectid="2" transform="1 0 0 0 1 0 0 0 1 17 17 0"/><item objectid="3" transform="1 0 0 0 1 0 0 0 1 48 17 0"/></build></model>'''
with zipfile.ZipFile('mg24-enclosure.3mf','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('3D/3dmodel.model',xml)
    z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
scene=trimesh.load_scene('mg24-enclosure.3mf')
assert len(scene.geometry)==2 and all(m.is_volume for m in scene.geometry.values())
print(scene.bounds)
