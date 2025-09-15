"""
获取有效的user_access_token
用法：
    第一次获取，需要先获得授权码，然后调用【获取 user_access_token】的接口获得access_token和refresh_token
    然后将access_token和refresh_token相关信息（包含过期信息）保存到本地文件
    后面每次需要获取access_token时，需要判断是否过期，过期则使用refresh_token刷新
参考文档：
    初次获取access_token和refresh_token：https://open.feishu.cn/document/authentication-management/access-token/get-user-access-token
    通过refresh_token刷新access_token：https://open.feishu.cn/document/authentication-management/access-token/refresh-user-access-token

"""
import os
import requests
import time
import json
from dotenv import load_dotenv

# 处理配置文件路径
current_dir = os.path.dirname(os.path.abspath(__file__))
config_dir = os.path.join(current_dir, '../config')
ENV_PATH = os.path.join(config_dir, './feishu.env')  # 环境配置文件路径
load_dotenv(ENV_PATH)

TOKEN_STORAGE_PATH = os.path.join(config_dir, './token.json')  # 本地存储 token 的文件路径

TOKEN_URL = "https://open.feishu.cn/open-apis/authen/v2/oauth/token"

APP_ID = os.getenv("APP_ID")
APP_SECRET = os.getenv("APP_SECRET")
INITIAL_AUTH_CODE = os.getenv("INITIAL_AUTH_CODE")
REDIRECT_URI = os.getenv("REDIRECT_URI")

def get_valid_access_token() -> str:
    """
    获取当前有效的 access_token（自动检查并刷新过期令牌）
    :return: 有效的 access_token
    """
    tokens = load_tokens()
    if tokens is None:
        if not INITIAL_AUTH_CODE:
            raise Exception("缺少初始授权码，无法获取令牌")
        tokens = get_initial_token(INITIAL_AUTH_CODE)
        save_tokens(tokens)
        return tokens["access_token"]

    current_time = time.time()
    if current_time < tokens["access_token_expire_at"]:
        print("当前 access_token 有效, 直接使用")
        return tokens["access_token"]

    if current_time > tokens["refresh_token_expire_at"]:
        raise Exception("refresh_token 已过期，请重新获取初始授权码")

    new_token = refresh_access_token(tokens["refresh_token"])
    save_tokens(new_token)
    return new_token["access_token"]

def refresh_access_token(refresh_token: str) -> dict:
    """
    使用 refresh_token 刷新 access_token
    :param refresh_token: 刷新令牌
    :return: 包含新令牌信息的字典
    """
    headers = {"content-type": "application/json; charset=utf-8"}
    request_body = {
        "grant_type": "refresh_token",
        "client_id": APP_ID,
        "client_secret": APP_SECRET,
        "refresh_token": refresh_token
    }
    response = requests.post(TOKEN_URL, json=request_body, headers=headers)
    result = response.json()
    if result.get("code") != 0:
        raise Exception(f"刷新令牌失效: {result.get('error_description', '未知错误')}")
    print("令牌刷新成功")
    return result

def get_initial_token(auth_code: str):
    """
    参考文档：https://open.feishu.cn/document/authentication-management/access-token/get-user-access-token
    首次通过「授权码」获取初始的 access_token 和 refresh_token
    :param auth_code: 飞书授权码（有效期 5 分钟，仅用一次）
    :return: 包含令牌信息的字典
    """
    headers = {"content-type": "application/json; charset=utf-8"}
    request_body = {
        "grant_type": "authorization_code",
        "client_id": APP_ID,
        "client_secret": APP_SECRET,
        "code": INITIAL_AUTH_CODE,
        "redirect_uri": REDIRECT_URI
    }
    response = requests.post(TOKEN_URL, json=request_body, headers=headers)
    result = response.json()
    if result.get("code") != 0:
        raise Exception(f"获取初始令牌失效: {result.get('error_description', '未知错误')}")
    print("初始令牌获取成功")
    return result

def save_tokens(tokens: dict):
    """
    将令牌（access_token/refresh_token/过期时间）保存到本地文件
    :param tokens: 包含令牌信息的字典，需有以下键：
        - access_token: 用户访问令牌
        - expires_in: access_token 有效期（秒）
        - refresh_token: 刷新令牌
        - refresh_token_expires_in: refresh_token 有效期（秒）
    """
    current_time = time.time()
    tokens["access_token_expire_at"] = current_time + tokens["expires_in"] - 300
    tokens["refresh_token_expire_at"] = current_time + tokens["refresh_token_expires_in"] - 300

    with open(TOKEN_STORAGE_PATH, "w", encoding="utf-8") as f:
        json.dump(tokens, f, ensure_ascii=False, indent=4)

    print("令牌已保存到本地文件")

def load_tokens() -> dict:
    """
    从本地文件读取令牌信息
    :return: 令牌字典（无文件或文件无效时返回 None）
    """
    if not os.path.exists(TOKEN_STORAGE_PATH):
        print("本地令牌文件不存在")
        return None

    try:
        with open(TOKEN_STORAGE_PATH, "r", encoding="utf-8") as f:
            tokens = json.load(f)
        required_keys = ["access_token", "refresh_token", "access_token_expire_at", "refresh_token_expire_at"]
        if all(key in tokens for key in required_keys):
            return tokens
        else:
            print("本地令牌文件内容不完整")
            return None
    except json.JSONDecodeError:
        print("本地令牌文件格式错误")
        return None


if __name__ == '__main__':
    # get_valid_access_token()
    tokens = get_initial_token(INITIAL_AUTH_CODE)
    print(tokens)
    save_tokens(tokens)

