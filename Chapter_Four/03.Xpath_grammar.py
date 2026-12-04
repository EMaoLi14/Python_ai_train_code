from lxml import html
#xpath语法:
"""
/       从根节点的直接子元素          /html/body/div/h1
//      从任意位置选择节点           //h1
.       从当前节点选择             ./a 与.//a
..      从当前节点的父节点选择       
[n]     选择第n个元素             //p[2]
[last()]  选择最后一个元素         //p[last()]
[@attr]  选择具有属性的元素          //p[@class]
[attr='value']  选择属性值等于指定值的元素       //p[@class='a']
*       匹配任何元素节点            //body/div/*
@*      匹配元素的任何属性           //body/div/a/@*
text()  获取文本内容              //div/p/text()

"""

#读取html文件
with open("recources/guobao-tegong.html","r",encoding="utf-8") as f:
    html_content = f.read()

    #解析html文件,将其转化为一个html文档对象
    doc = html.fromstring(html_content)

    #解析表头--->xpath语法
    #/table/thead/tr/th/text():从根节点选择表头的文本内容,从根节点匹配直接子元素table,但根节点上没有table
    # th_list = doc.xpath("/html/body/div/main/section/div/table/thead/tr/th/text()")--->从头开始找一步步定位

    #//table/thead/tr/th/text()--->从任意位置开始匹配,不用管上级元素是什么
    # th_list = doc.xpath("//thead/tr/th/text()")
    # print(th_list)

    #解析表体--->xpath语法
    #tr[2]匹配第二个tr标签
    td_list =doc.xpath("//tbody/tr[2]/td/text()")
    print(td_list)

    # tr[last()]匹配最后一个tr标签
    td_list = doc.xpath("//tbody/tr[last()-1]/td/text()")
    print(td_list)

    #p[@class='desc']匹配class属性值为desc的p标签
    p_list = doc.xpath("//p[@class='desc']/text()")
    print(p_list)

    #  *    @*
    th_list = doc.xpath("//thead/tr/*/text()")
    print(th_list)

    #匹配div标签下的所有属性值,属性里的值不是text
    a_list = doc.xpath("//article/div/div/@*")
    print(a_list)
