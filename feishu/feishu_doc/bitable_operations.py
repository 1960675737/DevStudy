# 调用飞书开放服务API接口，创建飞书多维表格

import requests
import json
from feishu.feishu_doc.utils.get_user_access_token import get_valid_access_token


# 在指定文件下创建一个多维表格 https://open.feishu.cn/document/server-docs/docs/bitable-v1/app/create
def create_bitable(file_name, folder_token="CdDlf5PHMl0fPVdN6OvcbqCJnpd"):
    url = 'https://open.feishu.cn/open-apis/bitable/v1/apps'
    auth_token = get_valid_access_token() # 获取有效的用户访问令牌
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {auth_token}'
    }
    data = {
        "folder_token": folder_token,
        "name": file_name
    }
    response = requests.post(url, headers=headers, data=json.dumps(data))
    return response.json()

if __name__ == '__main__':
    # 示例调用
    folder_token = "CdDlf5PHMl0fPVdN6OvcbqCJnpd"
    file_name = "XCJ-0910"
    access_token = get_valid_access_token()

    response = create_bitable(file_name)
    print(response)
