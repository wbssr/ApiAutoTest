import requests
import configparser
import os

class BaseRequest:
    def __init__(self):
        config = configparser.ConfigParser()
        # 读取配置文件
        config.read(os.path.join(os.path.dirname(__file__), '..', 'config.ini'))
        self.base_url = config.get('api', 'base_url')

    def get(self, url, headers=None, **kwargs):
        return requests.get(self.base_url + url, headers=headers, **kwargs)

    def post(self, url, headers=None, **kwargs):
        return requests.post(self.base_url + url, headers=headers, **kwargs)

    def put(self, url, headers=None, **kwargs):
        return requests.put(self.base_url + url, headers=headers, **kwargs)

    def delete(self, url, headers=None, **kwargs):
        return requests.delete(self.base_url + url, headers=headers, **kwargs)