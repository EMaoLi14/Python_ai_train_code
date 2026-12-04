import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json

print("-------------->重新执行此文件,渲染展示此页面.")

#页面设置
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    #布局
    layout="wide",
    #侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={}
)

#生成会话标识函数
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#保存会话信息函数
def save_session_info():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "nike_name": st.session_state.nike_name,
            "character_description": st.session_state.character_description,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }
        # 如果sessions不存在则创建
        if not os.path.exists("./sessions"):
            os.makedirs("./sessions")
        # 保存会话信息
        with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=4)



#大标题
st.title('AI智能伴侣')

#logo
st.logo("./recourse/字母组合标志.png")

#系统提示词
system_prompt = """ 
你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。
规则: 
    1.每次只回1条消息
    2.禁止任何场景或状态描述性文字
    3.匹配用户的语言
    4.回复简短，像微信聊天一样
    5.有需要的话可以用等emoji表情
    6.用符合伴侣性格的方式对话
    7.回复的内容，要充分体现伴侣的性格特征
    伴侣性格: 
       %s
    你必须严格遵守上述规则来回复用户。
"""
# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

#昵称
if "nike_name" not in st.session_state:
    st.session_state.nike_name = "小甜甜"
#性格
if "character_description" not in st.session_state:
    st.session_state.character_description = "活泼开朗的苏杭姑娘"

#会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session  = generate_session_name()


#展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])
   # if message["role"] == "user":
   #     st.chat_message("user").write(message["content"])
   # else:
   #     st.chat_message("assistant").write(message["content"])

#创建与ai大模型交互的客户端对象(DEEPSEEK_API_KEY 环境变量的名字,值:deep seek的API KEY的)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)


#左侧侧边栏  with -->streamlit 中的上下文管理器
with st.sidebar:

    #会话信息
    st.subheader("AI控制面板")

    #新建会话
    if st.button("新建会话",icon="📃",width="stretch"):
        #1.保存当前会话信息

        #2.创建新会话
        if st.session_state.messages: #如果聊天消息非空,则判断为True
            save_session_info()
            st.session_state.messages =[]
            st.session_state.current_session = generate_session_name()
            st.rerun() #重新运行当前页面


    st.subheader("伴侣信息")
    #输入昵称
    nick_name = st.text_input("昵称",placeholder="请输入昵称",value = st.session_state.nike_name)
    if nick_name:
        st.session_state.nike_name = nick_name
    #性格描述
    character_description = st.text_area("性格",placeholder="请输入性格描述",value = st.session_state.character_description)
    if character_description:
        st.session_state.character_description = character_description
#输入框
prompt = st.chat_input("请输入您的问题:")
if prompt:#str会自动转化为bool,如果是非空则为True,如果是空字符串则为False
    st.chat_message("user").write(prompt)
    print("----------->调用AI大模型,提示词为:", prompt)
    # 保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": prompt})

    #调用AI大模型与用户进行对话
    # 与ai大模型交互
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system","content": system_prompt % (st.session_state.nike_name, st.session_state.character_description)},
                *st.session_state.messages,
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )

    # 输出大模型返回结果(非流式输出的解析方式)
    # print("<-----------大模型返回的结果:", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)

    # 输出大模型返回结果(流式输出的解析方式)
    response_message = st.empty()  #创建一个空的组件,用于展示大模型返回的结果
    print(type(response))
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(full_response)

    #保存大模型返回结果
    #非流式输出的解析方式返回结果
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})

    #流式输出的解析方式返回结果
    st.session_state.messages.append({"role": "assistant", "content": full_response})


