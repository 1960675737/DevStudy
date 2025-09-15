import  requests

from feishu.feishu_doc.utils.get_user_access_token import  APP_ID, APP_SECRET


# current_dir = os.path.dirname(os.path.abspath(__file__))
# config_dir = os.path.join(current_dir, '../config')
# ENV_PATH = os.path.join(config_dir, './feishu.env')  # 环境配置文件路径
# load_dotenv(ENV_PATH)
#
# APP_ID = os.getenv("APP_ID")
# APP_SECRET = os.getenv("APP_SECRET")

def get_valid_tenant_access_token() -> str:
    """
    获取当前有效的 tenant_access_token
    :return: 有效的 tenant_access_token
    """
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    headers = {
        'Content-Type': 'application/json; charset=utf-8'
    }
    json = {
        "app_id": APP_ID,
        "app_secret": APP_SECRET
    }
    response = requests.post(url, headers=headers, json=json)
    result = response.json()
    if response.status_code != 200 or result.get("code") != 0:
        raise Exception(f"获取 tenant_access_token 失败: {result.get('msg', '未知错误')}")

    return result["tenant_access_token"]
