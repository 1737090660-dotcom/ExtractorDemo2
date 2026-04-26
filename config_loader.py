#让python能看懂json

import json

def load_config(config_file='wechat_config.json'):
    """加载配置文件"""
    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    return config

config = load_config()

