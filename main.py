from config_loader import load_config
from headers_build import build_headers
from get_all_article import get_all_articles
from parser import parse_article

import requests
import pandas as pd
import json
import time
import random
from datetime import datetime
import re

def main():
    print("=" * 50)
    print("微信公众号文章爬虫 v2026")
    print("=" * 50)
    
    # 加载配置
    config = load_config()
    headers = build_headers(config)
    
    # 1. 获取所有文章列表
    articles = get_all_articles(config, headers)
    
    if not articles:
        print("未获取到文章，请检查配置")
        return
    
    # 2. 解析基本信息
    parsed_articles = []
    for item in articles:
        article = parse_article(item)
        parsed_articles.append(article)
    
    print(f"\n已解析 {len(parsed_articles)} 篇文章的基本信息")
    
    # 3. 逐篇获取正文
   
    
    # 4. 保存到Excel
    df = pd.DataFrame(parsed_articles)
    
    # 按发布时间排序
    if 'publish_time' in df.columns:
        df = df.sort_values('publish_time', ascending=False)
    
    output_file = f"wechat_articles_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(output_file, index=False, engine='openpyxl')


    print(f"\n 抓取完成！数据已保存至: {output_file}")
    print(f"共抓取文章 {len(parsed_articles)} 篇")

if __name__ == '__main__':
    main()
