import bpy
import random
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
my_text.scale = (1.5, 1.5, 1.5)
my_text.data.extrude = 0.1
my_text.data.bevel_depth = 0.02

# 3. 创建“黑描边”和“渐变色”材质
# 材质1：渐变色发光
mat_color = bpy.data.materials.new(name="ColorMat")
mat_color.use_nodes = True
nodes = mat_color.node_tree.nodes
nodes.clear()
emission = nodes.new(type='ShaderNodeEmission')
emission.inputs['Color'].default_value = (1.0, 0.05, 0.5, 1.0) # 粉紫色
emission.inputs['Strength'].default_value = 5.0
out = nodes.new(type='ShaderNodeOutputMaterial')
mat_color.node_tree.links.new(emission.outputs['Emission'], out.inputs['Surface'])

# 材质2：纯黑描边
mat_black = bpy.data.materials.new(name="BlackMat")
mat_black.use_nodes = True
black_nodes = mat_black.node_tree.nodes
black_nodes.clear()
black_emit = black_nodes.new(type='ShaderNodeEmission')
black_emit.inputs['Color'].default_value = (0.0, 0.0, 0.0, 1.0) # 纯黑
black_out = black_nodes.new(type='ShaderNodeOutputMaterial')
mat_black.node_tree.links.new(black_emit.outputs['Emission'], black_out.inputs['Surface'])

# 把两个材质都穿在文字身上
my_text.data.materials.append(mat_color)
my_text.data.materials.append(mat_black)

# 4. 用修改器做“描边”效果 (利用实体化修改器反转法线)
outline_mod = my_text.modifiers.new(name="Outline", type='SOLIDIFY')
outline_mod.thickness = -0.08 # 描边厚度
outline_mod.use_flip_normals = True # 翻转法线
outline_mod.material_offset = 1 # 强制使用第二个材质（黑色）

# 5. 让它倾斜一点
my_text.rotation_euler = (math.radians(75), 0, math.radians(-20))

# 6. 添加暗黑反光地面
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -1.5))
plane = bpy.context.active_object
plane_mat = bpy.data.materials.new(name="DarkFloor")
plane_mat.use_nodes = True
p_bsdf = plane_mat.node_tree.nodes.get("Principled BSDF")
if p_bsdf:
    p_bsdf.inputs['Base Color'].default_value = (0.02, 0.02, 0.02, 1.0)
    p_bsdf.inputs['Roughness'].default_value = 0.1
plane.data.materials.append(plane_mat)

# 7. 随机生成一些漂浮的小霓虹方块，增加氛围感
for i in range(15):
    x = random.uniform(-6, 6)
    y = random.uniform(-6, 6)
    z = random.uniform(1, 6)
    bpy.ops.mesh.primitive_cube_add(size=random.uniform(0.1, 0.4), location=(x, y, z))
    cube = bpy.context.active_object
    cube.rotation_euler = (random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3))
    cube.data.materials.append(mat_color) # 用刚才的粉紫材质

# 8. 强制切换到渲染模式
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.shading.type = 'RENDERED'

# 9. 添加一个摄像机并对准文字
bpy.ops.object.camera_add(location=(0, -8, 2), rotation=(math.radians(80), 0, 0))
bpy.context.scene.camera = bpy.context.active_object