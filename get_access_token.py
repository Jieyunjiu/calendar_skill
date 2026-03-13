# -*- coding: utf-8 -*-
import requests
from datetime import datetime, timedelta
from config import settings

def get_access_token():
    """
    获取访问凭证。

    本函数通过请求阿里云邮箱的OAuth2.0接口获取访问凭证（access_token）。
    需要使用环境变量中的客户端ID和客户端密钥进行认证。
    """
    # 定义接口URL
    interface_url = "https://alimail-cn.aliyuncs.com/oauth2/v2.0/token"

    # 设置请求头，指定内容类型
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}

    # 读取客户端ID和密钥
    client_id = settings.client_id
    client_secret = settings.client_secret

    # 检查客户端ID和密钥是否已设置
    if not client_id or not client_secret:
        raise ValueError("请配置 客户端ID 和 密钥")

    # 准备请求数据
    data = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret
    }
    try:
        # 发送POST请求
        response = requests.post(interface_url, headers=headers, data=data)
        # 打印接口返回参数
        # print(f'接口返回参数：{response.json()}')

        # 解析响应为字典
        response_json = response.json()

        # 返回访问凭证
        return response_json["access_token"]
    except requests.RequestException as e:
        # 处理请求失败异常
        print(f"请求失败：{e}")
    except (KeyError, ValueError) as e:
        # 处理解析响应失败异常
        print(f"解析响应失败： {e}")


# 调用函数获取访问凭证并打印
access_token = get_access_token()