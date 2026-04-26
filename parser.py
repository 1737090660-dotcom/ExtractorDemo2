def parse_article(item):
    """
    解析单篇文章数据
    """
    # 基本信息
    article = {
        'title': item.get('title', ''),
        'link': item.get('link', ''),
        'publish_time': '',
        'digest': item.get('digest', ''),
        'cover': item.get('cover', ''),
        'author': item.get('author', ''),
        'content': ''  # 正文稍后填充
    }
    
    # 发布时间处理
  
    
    return article
