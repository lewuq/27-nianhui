import bpy, os, math
from mathutils import Vector
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.use_denoising=True
s.render.resolution_x=1100
s.render.resolution_y=700
s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.22,.29,.4)
def finish(o,color):
 m=bpy.data.materials.new('PETG')
 m.diffuse_color=(*color,1)
 m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(*color,1)
 bs.inputs['Roughness'].default_value=.38
 o.data.materials.append(m)
def aim(o):
 o.rotation_euler=(Vector((0,0,5))-o.location).to_track_quat('-Z','Y').to_euler()
for part in ['Cover-cyan','Wave-blue','Base']:
 bpy.ops.wm.stl_import(filepath=os.path.abspath(part+'.stl'))
 o=bpy.context.object
 if part!='Base':
    o.rotation_euler.x=math.pi
    o.location.z=10.6
 finish(o,(.003,.05,.64) if part=='Wave-blue' else (.012,.59,.6))
 mod=o.modifiers.new('Edge highlights','BEVEL')
 mod.width=.085
 mod.segments=3
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.05))
finish(bpy.context.object,(.012,.026,.043))
bpy.ops.object.camera_add(location=(32,-46,69))
s.camera=bpy.context.object
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=60
aim(s.camera)
for loc,power in [((-30,-30,48),38000),((15,40,35),46000),((50,-15,16),13000)]:
 bpy.ops.object.light_add(type='AREA',location=loc)
 l=bpy.context.object
 l.data.energy=power
 l.data.size=35
 aim(l)
s.render.filepath=os.path.abspath('housing.png')
bpy.ops.render.render(write_still=True)

