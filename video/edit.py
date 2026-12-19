import bpy,os,sys
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.resolution_x=1280
s.render.resolution_y=720
s.render.resolution_percentage=100
s.render.fps=24
s.frame_start=1
s.frame_end=480
seq=s.sequence_editor_create()
seq.strips.new_sound('Pulse / 120 BPM',str(root/'pulse.wav'),2,1)
movie=seq.strips.new_movie('SEEED   /   Canvas  •  24fps',str(root/'canvas.mp4'),1,1)
for start,end in [(1,168),(169,312),(313,432),(433,480)]:
    s.timeline_markers.new(str(start),frame=start)
    for f,a in [(start,0.06),(start+7,1),(end-7,1),(end,0.06)]:
        movie.blend_alpha=a
        movie.keyframe_insert(data_path='blend_alpha',frame=f)
movie.blend_type='ALPHA_OVER'
s.render.image_settings.file_format='PNG'
s.render.image_settings.compression=5
s.render.filepath='//output/'
s.view_settings.view_transform='Standard'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'noise-fest.blend'),relative_remap=True)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'noise-fest.blend'))
bpy.ops.render.render(animation=True)

