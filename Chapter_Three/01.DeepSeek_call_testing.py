# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI


#创建与ai大模型交互的客户端对象(DEEPSEEK_API_KEY 环境变量的名字,值:deep seek的API KEY的)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

#与ai大模型交互
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "你是一个博览群书的,深谙哲学的大师级别AI助理,你的名字叫做CAl,请你用非常专业的思维模式,并以专家口吻回答问题"},
        {"role": "user", "content": "你是谁,你能帮我做什么?"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

#输出大模型返回结果
print(response.choices[0].message.content)