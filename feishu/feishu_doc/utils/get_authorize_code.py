"""
获取授权码 (Authorization Code)
用途： 获取 user_access_token 需要用到授权码
注意：如果后续需要获取 refresh_token（获取 user_access_token接口可同时获取），scope参数需要添加 offline_access 权限
参考文档：https://open.feishu.cn/document/authentication-management/access-token/obtain-oauth-code
"""

import os
import secrets
from urllib.parse import quote
from flask import Flask, redirect, request, session, jsonify
from dotenv import load_dotenv

current_dir = os.path.dirname(os.path.abspath(__file__))
config_dir = os.path.join(current_dir, '../config')
ENV_PATH = os.path.join(config_dir, './feishu.env')
load_dotenv(ENV_PATH)


FEISHU_APP_ID = os.getenv("APP_ID")

REDIRECT_URI = os.getenv("REDIRECT_URI", "http://localhost:3000/feishu/oauth/callback")

app = Flask(__name__)
# 用于 session 的密钥，务必设置为随机值
app.secret_key = os.getenv("SESSION_SECRET", secrets.token_hex(16))

# 方案一：通过浏览器访问 http://localhost:3000/login 触发授权流程
@app.route("/login")
def login():
    if not FEISHU_APP_ID:
        return "Missing FEISHU_APP_ID", 500

    # 生成并保存 CSRF 防护用的 state
    state = secrets.token_urlsafe(16)
    session["oauth_state"] = state
    scope = "offline_access base:app:create sheets:spreadsheet:create drive:drive sheets:spreadsheet"

    auth_url = (
        "https://open.feishu.cn/open-apis/authen/v1/index"
        f"?app_id={FEISHU_APP_ID}"
        f"&redirect_uri={quote(REDIRECT_URI, safe='')}"
        # f"&scope=base:app:create"
        f"&scope={quote(scope, safe='')}"
        f"&state={state}"
    )
    return redirect(auth_url)

@app.route("/feishu/oauth/callback")
def feishu_callback():
    code = request.args.get("code")
    state = request.args.get("state")

    if not code:
        return "Missing code", 400

    # if not state or state != session.get("oauth_state"):
    #     return "Invalid state", 400

    # 一次性授权码已拿到：code
    # 在这里你可以把 code 立刻交换为 user_access_token + refresh_token
    # 或先返回给前端/打印出来
    return jsonify({"code": code, "state": state})

# 方案二：直接通过访问对应的URL生成授权链接
def generate_auth_url():
    # 1. 对redirect_uri进行URL编码（必须编码，否则参数可能解析错误）
    scope = "offline_access base:app:create offline_access"
    state = secrets.token_urlsafe(16)

    # 2. 拼接授权URL的查询参数
    auth_params = {
        "client_id": FEISHU_APP_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": scope,
        "state": state
    }
    import urllib
    # 3. 构造完整授权URL
    base_url = "https://accounts.feishu.cn/open-apis/authen/v1/authorize"
    query_string = urllib.parse.urlencode(auth_params)
    auth_url = f"{base_url}?{query_string}"
    print(auth_url)
    return redirect(auth_url)


if __name__ == "__main__":
    # # 方案二运行
    # auth_url = generate_auth_url()
    # app.run(host="127.0.0.1", port=3000, debug=True)

    # 方案一运行
    app.run(host="127.0.0.1", port=3000, debug=True)
