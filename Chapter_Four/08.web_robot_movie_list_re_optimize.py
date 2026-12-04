import csv
import re
from unittest import result

import requests
from lxml import html

#常量
MOVIE_LIST_FILE = "csv_data/movies_list2.csv"
TMDB_BASE_URL = "https://www.themoviedb.org/"
TMDB_TOP_URL = "https://www.themoviedb.org/movie/top-rated" #高分电影榜单url(第一页)
TMDB_TOP_URL_2 ="https://www.themoviedb.org/discover/movie/items" #高分电影榜单url(2及2以后)

#获取电影年份
def get_movie_year(movie_years):
    movie_year = movie_years[0].strip() if movie_years else ''
    result = re.search(r"\d{4}",movie_year)
    return result.group() if result else ''
#获取电影上映时间
def get_movie_publish_date(movie_dates):
    movie_publish_date = movie_dates[0].strip() if movie_dates else ''
    result = re.search(r"\d{4}-\d{2}-\d{2}",movie_publish_date)
    return result.group() if result else ''


#获取电影时长(转换为分钟,2h 40m--->140m)
def get_movie_run_time(movie_run_times):
    movie_runtime = movie_run_times[0].strip() if movie_run_times else ''
    h_res = re.search(r"(\d+)h",movie_runtime)
    m_res = re.search(r"(\d+)m",movie_runtime)
    h = int(h_res.group(1)) if h_res else 0
    m = int(m_res.group(1)) if m_res else 0
    return f"{h*60 + m}m"
#获取电影详情:
def get_movie_info(movie_info_url):
    #1.发送请求,获取电影详情数据
    movie_response = requests.get(movie_info_url, timeout=60)
    print(f"发送请求{movie_info_url},获取电影详情数据...")

    #2.解析数据,获取电影详情
    movie_doc = html.fromstring(movie_response.text)
    #2.1电影名称
    movie_names = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")
    movie_years = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")
    movie_dates = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='release']/text()")
    movie_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='genres']/*/text()")
    movie_run_times = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='runtime']/text()")
    movie_scores = movie_doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent")
    movie_languages = movie_doc.xpath("//*[@id='media_v4']/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()")
    movie_directors = movie_doc.xpath("//*[@id='featured_crew']/li[1]/p[1]/a/text()")
    movie_authors = movie_doc.xpath("//*[@id='featured_crew']/li[2]/p[1]/a/text()")
    movie_actors = movie_doc.xpath("//*[@id='cast_scroller']//p/a/text()")
    movie_slogans = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/h3[@class='tagline']/text()")
    movie_descriptions = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/div[1]/p/text()")

    #3.组装数据,返回电影详情  ->字典
    movie_info = {
        "电影名" : movie_names[0].strip() if movie_names else '',
        "电影年份" : get_movie_year(movie_years),
        "上映时间" : get_movie_publish_date(movie_dates),
        "电影类型" : ",".join(movie_tags) if movie_tags else '',
        "电影时长" : get_movie_run_time(movie_run_times),
        "电影评分" : movie_scores[0].strip() if movie_scores else '',
        "电影语言" : movie_languages[0].strip() if movie_languages else '',
        "电影导演" : ",".join(movie_directors) if movie_directors else '',
        "电影主演" : ",".join(movie_actors) if movie_actors else '',
        "电影编剧" : ",".join(movie_authors) if movie_authors else '',
        "电影宣传语" : movie_slogans[0].strip() if movie_slogans else '',
        "电影简介" : movie_descriptions[0].strip() if movie_descriptions else '',
    }
    return movie_info
#保存电影数据,保存为csv文件
def save_all_movies(all_movies):
    with open(MOVIE_LIST_FILE,"w",encoding="utf-8",newline='') as cscf:
        csv_writer = csv.DictWriter(cscf, fieldnames=["电影名", "电影年份", "上映时间", "电影类型", "电影时长", "电影评分", "电影语言", "电影导演", "电影主演", "电影编剧", "电影宣传语", "电影简介"])
        csv_writer.writeheader() #写入表头
        csv_writer.writerows(all_movies)


#主函数,定义核心逻辑
def main():
    all_movies = []  # 保存所有电影详情数据
    #循环获取电影列表(从1-5页)
    for page_num in range(1, 6):
       # 1.发送请求,获取高分电影榜单数据
        if page_num == 1 :
            response = requests.get(TMDB_TOP_URL, timeout=60)

        else:
            response = requests.post(TMDB_TOP_URL_2, f"air_date.gte=&air_date.lte=&certification=&certification_country=CN&debug=&first_air_date.gte=&first_air_date.lte=&include_adult=false&include_softcore=false&latest_ceremony.gte=&latest_ceremony.lte=&page={page_num}&primary_release_date.gte=&primary_release_date.lte=&region=&release_date.gte=&release_date.lte=2027-06-04&show_me=everything&sort_by=vote_average.desc&vote_average.gte=0&vote_average.lte=10&vote_count.gte=300&vote_count.lte=&watch_region=CN&with_genres=&with_keywords=&with_networks=&with_origin_country=&with_original_language=&with_watch_monetization_types=&with_watch_providers=&with_release_type=&with_runtime.gte=0&with_runtime.lte=400&view=&discover_preset=top-rated",timeout=60)
        print(f"发送请求,获取TMDB电影榜单数据(第{page_num}页)...")

       # 2.解析数据,获取电影列表
        doc = html.fromstring(response.text)
        movie_list = doc.xpath("//div[@class='media-list-results contents']/div")
        print(movie_list)
       # 3.遍历电影列表,获取电影详情

        for movie in movie_list:
            movie_urls = movie.xpath("./div/div/a/@href")
            if movie_urls:
               # 电影详情的url地址:
                movie_info_url = TMDB_BASE_URL + movie_urls[0]
               # 发送请求,获取电影详情数据
                movie_info = get_movie_info(movie_info_url)
                all_movies.append(movie_info)
    #4.保存数据,保存为csv
    print("获取到所有的电影详情,保存电影数据到CSV文件...")
    save_all_movies(all_movies)

if __name__ == '__main__':
    main()
