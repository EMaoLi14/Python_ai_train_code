import streamlit as st
import os
from openai import OpenAI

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

#大标题
st.title('AI智能伴侣')

#logo
st.logo("./recourse/字母组合标志.png")

#系统提示词
system_prompt = "你是一个博览群书的,深谙哲学的大师级别AI助理,你的名字叫做CAl,请你用非常专业的思维模式,并以专家口吻回答问题"

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []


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
            {"role": "system","content": system_prompt},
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


