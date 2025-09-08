# 调用飞书开放服务API接口，创建飞书多维表格

import requests
import json
from feishu_doc.utils.get_user_access_token import get_valid_access_token


# 在指定文件下创建一个多维表格 https://open.feishu.cn/document/server-docs/docs/bitable-v1/app/create
def create_bitable(folder_token, file_name, auth_token):
    url = 'https://open.feishu.cn/open-apis/bitable/v1/apps'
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
    file_name = "XCJ-0908V6"
    access_token = get_valid_access_token()

    response = create_bitable(folder_token, file_name, access_token)
    print(response)
