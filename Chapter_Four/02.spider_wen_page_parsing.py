from lxml import html

#接收html文件
with open("recources/jing_dong.html","r",encoding="utf-8") as f:
    html_content = f.read()
    #解析html文本将其转化为一个文档对象
    doc = html.fromstring(html_content)

    #解析文档  --Xpath语法
    print(type(doc))
    li_list = doc.xpath('//ol/li/i/text()')
    print(li_list)
