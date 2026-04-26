#构建请求头

from config_loader import config

def build_headers(config):
    """构建请求头"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Cookie': config['cookie'],
        'Referer': 'https://mp.weixin.qq.com/',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh;q=0.9',
    }
    return headers

headers = build_headers(config)
