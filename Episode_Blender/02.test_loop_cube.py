import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 用循环，一口气生成 5 个圆环
# i 是每次循环的编号，从 0 开始，一直数到 4
for i in range(5):
    # 每次生成圆环时，X轴的位置 = 编号 i 乘以 3
    # 比如第一个在 0，第二个在 3，第三个在 6...
    bpy.ops.mesh.primitive_torus_add(location=(i * 3.0, 0.0, 0.0))