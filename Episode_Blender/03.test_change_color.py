import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 生成一个大大的球
bpy.ops.mesh.primitive_uv_sphere_add(radius=2)
my_sphere = bpy.context.active_object

# 给球新建一个材质
mat = bpy.data.materials.new(name="MyRedMat")
# 开启材质的颜色属性
mat.use_nodes = True
# 设定颜色的 RGBA 值：红色=1，绿色=0，蓝色=0，透明度=1
mat.diffuse_color = (1.0, 0.0, 0.0, 1.0)

# 把做好的材质，塞进球里面
my_sphere.data.materials.append(mat)