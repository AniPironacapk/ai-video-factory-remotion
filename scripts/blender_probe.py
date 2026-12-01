import bpy
from pathlib import Path
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=16
s.render.resolution_x=540
s.render.resolution_y=960
s.render.resolution_percentage=100
def mat(name,color):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); return m
def cube(name,loc,scale,color):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(mat(name,color))
    b=o.modifiers.new('Rounded edges','BEVEL'); b.width=.035; b.segments=3
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
cube('Floor',(0,0,-.1),(8,8,.2),(.25,.17,.12))
cube('Back wall',(0,3,2),(8,.2,4),(.58,.43,.32))
cube('Door',(-1.2,2.85,1.25),(1.3,.12,2.5),(.12,.07,.04))
cube('Bench',(1.2,2,.45),(1.5,.55,.18),(.32,.19,.09))
for x in [.65,1.75]: cube('Bench leg',(x,2,.2),(.12,.45,.4),(.15,.09,.05))
def aim(o,p): o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for name,loc,power,color,size in [('Key',(-3,-2,4),700,(1,.75,.5),3),('Fill',(3,-1,3),350,(.5,.7,1),2)]:
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.name=name; o.data.energy=power; o.data.color=color; o.data.shape='DISK'; o.data.size=size; aim(o,(0,2,1))
bpy.ops.object.camera_add(location=(3,-6,2.5)); cam=bpy.context.object; aim(cam,(0,2,1.4)); cam.data.lens=42; s.camera=cam
s.render.image_settings.file_format='PNG'
s.render.filepath=str(Path('out/blender-probe.png').resolve())
bpy.ops.render.render(write_still=True)
