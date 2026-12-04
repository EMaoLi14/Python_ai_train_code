# #读文件
# #打开文件
# file = open("recourse/poem.txt","r",encoding="utf-8")
#
# #读取文件内容
# # content = file.read()
# # print(content)
#
# content_list = file.readlines()
# for line in content_list:
#     print(line.strip())
# #关闭文件
# file.close()

# #写文件
# #打开文件
# file = open("recourse/poem02.txt","w",encoding="utf-8")
#
# #写入文件内容
# file.write("静夜思(李白)\n\n")
# file.write("床前明月光,\n")
# file.write("疑是地上霜.\n")
# file.write("举头望明月,\n")
# file.write("低头思故乡.\n")
#
# #关闭文件
# file.close()

#------------------------------------------------------------------------------------------

#写文件
#打开文件
file = open("recourse/poem02.txt","w",encoding="utf-8")

#写入文件内容
#释放资源方式一:try...finally
try:
    file.write("静夜思(李白)\n\n")
    file.write("床前明月光,\n")
    # i = 1/0
    file.write("疑是地上霜.\n")
    file.write("举头望明月,\n")
    file.write("低头思故乡.\n")

#关闭文件
finally:
    print("关闭文件.")
    file.close()

# ------------------------------------------------------------------------------------------------
#释放资源方式二:with 关键字
#with 关键字(上下文管理器,确保资源总是被正确的获取和释放(即使发生异常,也会被正确释放),项目开发中首选)
with open("recourse/poem03.txt","w",encoding="utf-8") as file_1:
    file_1.write("古朗月行(李白)\n\n")
    file_1.write("小时不识月,\n")
    file_1.write("呼做白玉盘.\n")
    file_1.write("又疑瑶台近,\n")
    file_1.write("飞在青云端.\n")

