import requests
from lxml import html
#定义url
target_url = "https://www.tiobe.com/tiobe-index/"

#发送请求,获取数据
response = requests.get(target_url)

#输出数据到控制台
# print(response.text)

doc = html.fromstring(response.text)

# #解析数据
# #解析表头
# th_list = doc.xpath("//table[@id='top20']/thead/tr/th/text()")
# print(th_list)
#
# #解析表中数据
# tr_list = doc.xpath("//table[@id='top20']/tbody/tr")
# for tr in tr_list:
#     td_list = tr.xpath("td/text()")
#     print(td_list)


#从网页复制xpath路径
aa = doc.xpath("//*[@id='top20']/tbody/tr[1]/td[5]/text()")
print(aa)
