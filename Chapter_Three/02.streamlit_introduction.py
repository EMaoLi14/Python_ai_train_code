import streamlit as st

#设置页面配置项
import streamlit as st

st.set_page_config(
    page_title="Streamlit 入门",
    page_icon="🧊",
    #布局
    layout="wide",
    #侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.bilibili.com/',
        'Report a bug': "https://www.bilibili.com/",
        'About': "这是一个Streamlit入门页面!"
    }
)


#大标题
st.title('Streamlit 入门标题')
st.header("Streamlit 一级标题")
st.subheader("Streamlit 二级标题")

#段落文字
st.write("""
加菲猫是美国漫画家吉姆・戴维斯（Jim Davis）创作的经典卡通角色，1978 年 6 月 19 日正式登场
名字取自作者的祖父。它是一只橘色带斑纹的胖猫咪，原型为异国短毛猫（红虎斑加菲)。
""")
#图片
st.image("./recourse/kira.jpg",width=300)

#音频
st.audio("./recourse/domestic-cat-meowing.mp3")

#视频
st.video("./recourse/cat_rest.mp4")

#logo
st.logo("./recourse/字母组合标志.png")

#表格
student_data = {
    "姓名": ["张三", "李四", "米老鼠", "唐老鸭"],
    "学号": ["12301","12301","12303","12304"],
    "语文": [100,98,97,98],
    "数学": [90,100,60,45]
}
st.table(student_data)

#输入框(普通输入框)
name = st.text_input("请输入姓名:")
st.write(f"您输入的姓名为:{name}")

#密码输入框
password = st.text_input("请输入密码:",type="password")
st.write(f"您输入的密码为:{password}")

#单选按钮
gender = st.radio("请输入您的性别",["男","女","无人机"],index=1)
st.write(f"您的性格为:{gender}")





















