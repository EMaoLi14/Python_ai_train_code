import bpy
import math

# 1. 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 2. 创建文字
bpy.ops.object.text_add(location=(0, 0, 0))
my_text = bpy.context.active_object
my_text.data.body = "李"
font_path = "C:/Windows/Fonts/simhei.ttf"
try:
    chinese_font = bpy.data.fonts.load(font_path)
    my_text.data.font = chinese_font
except: pass

my_text.data.align_x = 'CENTER'
my_text.data.align_y = 'CENTER'
my_text.scale = (1.5, 1.5, 1.5) # <--- 修复了这里！去掉了 .data
my_text.data.extrude = 0.1
my_text.data.bevel_depth = 0.02

# 3. 转成网格
bpy.ops.object.convert(target='MESH')
my_text = bpy.context.active_object

# 4. 增加顶点，让它变细腻
subsurf = my_text.modifiers.new(name="Subsurf", type='SUBSURF')
subsurf.levels = 3
bpy.ops.object.modifier_apply(modifier=subsurf.name)

# 5. 优雅的波浪变形
for v in my_text.data.vertices:
    wave = math.sin(v.co.x * 3) * 0.3
    v.co.z += wave
    twist = math.sin(v.co.z * 2) * 0.2
    v.co.x += twist

# 6. 开启平滑着色（关键！让表面看起来像果冻一样光滑）
bpy.ops.object.shade_smooth()

# 7. 给个极致的材质
mat = bpy.data.materials.new(name="CyberWave")
mat.use_nodes = True
nodes = mat.node_tree.nodes
links = mat.node_tree.links
nodes.clear()

emission = nodes.new(type='ShaderNodeEmission')
emission.inputs['Color'].default_value = (0.0, 0.8, 1.0, 1.0)
emission.inputs['Strength'].default_value = 4.0

glass = nodes.new(type='ShaderNodeBsdfGlass')
glass.inputs['Color'].default_value = (0.5, 0.8, 1.0, 1.0)
glass.inputs['Roughness'].default_value = 0.1

mix = nodes.new(type='ShaderNodeMixShader')
mix.inputs['Fac'].default_value = 0.3

out = nodes.new(type='ShaderNodeOutputMaterial')

links.new(emission.outputs['Emission'], mix.inputs[1])
links.new(glass.outputs['BSDF'], mix.inputs[2])
links.new(mix.outputs['Shader'], out.inputs['Surface'])

my_text.data.materials.append(mat)

# 8. 旋转展示角度
my_text.rotation_euler = (math.radians(70), 0, math.radians(-15))

# 9. 添加地面和摄像机
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -1.5))
plane = bpy.context.active_object
plane_mat = bpy.data.materials.new(name="DarkFloor")
plane_mat.use_nodes = True
p_bsdf = plane_mat.node_tree.nodes.get("Principled BSDF")
if p_bsdf:
    p_bsdf.inputs['Base Color'].default_value = (0.05, 0.05, 0.05, 1.0)
    p_bsdf.inputs['Roughness'].default_value = 0.2
plane.data.materials.append(plane_mat)

bpy.ops.object.camera_add(location=(0, -7, 1), rotation=(math.radians(80), 0, 0))
bpy.context.scene.camera = bpy.context.active_object

# 10. 强制切换渲染模式
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.shading.type = 'RENDERED'