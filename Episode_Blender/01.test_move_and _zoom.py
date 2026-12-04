import bpy

# 1. 清空场景里所有的东西（相当于按A全选，然后按X删除）
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 2. 在 X轴向右3个单位，Z轴向上2个单位的地方，生成一个圆柱体
bpy.ops.mesh.primitive_cylinder_add(location=(3.0, 0.0, 2.0))

# 3. 找到刚刚生成的圆柱体，给它起个名字叫 my_cylinder
my_cylinder = bpy.context.active_object

# 4. 把这个圆柱体放大 2 倍
my_cylinder.scale = (2, 2, 2)