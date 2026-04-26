#导入所需库


import requests
import pandas as pd
import json
import time
import random
from datetime import datetime
import re



#获取文章列表
def get_article_list(config, headers, begin=0, count=5):
    """
    获取单页文章列表
    """
    url = "https://mp.weixin.qq.com/cgi-bin/appmsgpublish"
    params = {
        "sub": "list",
        "begin": str(begin),
        "count": str(count),
        "appid": config['appid'],
        "token": config['token'],
        "lang": "zh_CN",
        "f": "json",
        "ajax": "1"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # 检查返回状态
        if data.get('ret') == 0:  # 成功
            return data.get('publish_list', [])
        else:
            print(f"API返回错误: {data.get('err_msg', '未知错误')}")
            return []
            
    except requests.exceptions.RequestException as e:
        print(f"请求异常: {e}")
        return []

def get_all_articles(config, headers):
    """
    获取所有文章（自动翻页）
    """
    all_articles = []
    page = 0
    
    while True:
        begin = page * 5
        print(f"正在抓取第 {page+1} 页，起始位置 {begin}...")
        
        articles = get_article_list(config, headers, begin=begin)
        
        if not articles:  # 没有数据了
            print("抓取完成！")
            break
            
        all_articles.extend(articles)
        
        # 如果返回的数据少于5条，说明是最后一页
        if len(articles) < 5:
            print("已到达最后一页")
            break
            
        page += 1
        
        # 礼貌性等待，避免被封
        wait_time = random.randint(2, 5)
        print(f"等待 {wait_time} 秒后继续翻页...")
        time.sleep(wait_time)
    
    print(f"共获取到 {len(all_articles)} 篇文章")
    return all_articles
