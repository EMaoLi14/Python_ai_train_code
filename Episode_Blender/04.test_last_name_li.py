import bpy

# 1. 清空场景里的旧东西
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 2. 创建一个文本对象
bpy.ops.object.text_add(location=(0, 0, 0))
my_text = bpy.context.active_object

# 3. 告诉它，我们要写一个“李”字
my_text.data.body = "李"

# 4. 关键步骤：加载电脑里的中文字体（微软雅黑）
# 注意：Windows 系统的字体通常在这个路径下
font_path = "C:/Windows/Fonts/msyh.ttc"

try:
    # 尝试加载微软雅黑字体
    chinese_font = bpy.data.fonts.load(font_path)
    # 把“李”字的字体替换成中文字体
    my_text.data.font = chinese_font
except:
    print("哎呀，没找到微软雅黑字体，请检查路径哦！")

# 5. 让它变成 3D 的立体字（加上厚度）
my_text.data.extrude = 0.1

# 6. 把它放大一点，方便看
my_text.scale = (2, 2, 2)

# 7. 把它居中摆放
my_text.data.align_x = 'CENTER'
my_text.data.align_y = 'CENTER'