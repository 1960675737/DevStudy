from traceback import format_list

import requests
import json
import os
from dotenv import load_dotenv
import lark_oapi as lark
from lark_oapi.api.sheets.v3 import *
from utils.get_user_access_token import get_valid_access_token

current_dir = os.path.dirname(os.path.abspath(__file__))
config_dir = os.path.join(current_dir, 'config')
ENV_PATH = os.path.join(config_dir, 'feishu.env')  # 环境配置文件路径
load_dotenv(ENV_PATH)

APP_ID = os.getenv("APP_ID")
APP_SECRET = os.getenv("APP_SECRET")


# SDK 使用说明: https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/server-side-sdk/python--sdk/preparations-before-development
# 以下示例代码默认根据文档示例值填充，如果存在代码问题，请在 API 调试台填上相关必要参数后再复制代码使用
# 复制该 Demo 后, 需要将 "YOUR_APP_ID", "YOUR_APP_SECRET" 替换为自己应用的 APP_ID, APP_SECRET.
def create_spreadsheets_by_SDK(title, folder_token="CdDlf5PHMl0fPVdN6OvcbqCJnpd"):

    # 创建client
    # 使用 user_access_token 需开启 token 配置, 并在 request_option 中配置 token
    client = lark.Client.builder() \
        .enable_set_token(True) \
        .log_level(lark.LogLevel.DEBUG) \
        .build()

    # 构造请求对象
    request: CreateSpreadsheetRequest = CreateSpreadsheetRequest.builder() \
        .request_body(Spreadsheet.builder()
            .title(title)
            .folder_token(folder_token)
            .build()) \
        .build()

    # 发起请求
    option = lark.RequestOption.builder().user_access_token(get_valid_access_token()).build()
    response: CreateSpreadsheetResponse = client.sheets.v3.spreadsheet.create(request, option)

    # 处理失败返回
    if not response.success():
        lark.logger.error(
            f"client.sheets.v3.spreadsheet.create failed, code: {response.code}, msg: {response.msg}, log_id: {response.get_log_id()}, resp: \n{json.dumps(json.loads(response.raw.content), indent=4, ensure_ascii=False)}")
        return

    # 处理业务结果
    lark.logger.info(lark.JSON.marshal(response.data, indent=4))



# 通过API请求创建电子表格 https://open.feishu.cn/document/server-docs/docs/sheets-v3/spreadsheet/create
# 通过调用requests库直接发起HTTP请求
def create_spreadsheets_by_requests(title, folder_token="CdDlf5PHMl0fPVdN6OvcbqCJnpd"):
    url = "https://open.feishu.cn/open-apis/sheets/v3/spreadsheets"
    auth_token = get_valid_access_token()  # 获取有效的用户访问令牌
    headers = {
        'Content-Type': 'application/json; charset=utf-8',
        'Authorization': f'Bearer {auth_token}'
    }
    json = {
        "title": title,
        "folder_token": folder_token
    }
    response = requests.post(url, headers=headers, json=json)
    return response.json()


def create_sheets_in_spreadsheet(spreadsheet_token, title):
    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/sheets_batch_update"
    auth_token = get_valid_access_token()  # 获取有效的用户访问令牌
    headers = {
        'Authorization': f'Bearer {auth_token}',
        'Content-Type': 'application/json; charset=utf-8'
    }
    json = {
        "requests": [
            {
              "addSheet": {
                "properties": {
                  "title": title,
                  "index": 1
                }
              }
            }
        ]
    }
    response = requests.post(url, headers=headers, json=json)
    result = response.json()
    print(result)
    if result.get("code") != 0:
        raise Exception(f"API调用失败：code={result['code']}, msg={result['msg']}")
    print(f"新建工作表成功: {title}")
    return result




if __name__ == '__main__':
    spreadsheet_token = "LqSws23xAh5vAZt8xcackctRnxf"
    title = "XCJ的测试sheet"
    # result = create_spreadsheets_by_requests(title)
    # print(result)
    create_sheets_in_spreadsheet(spreadsheet_token, title)