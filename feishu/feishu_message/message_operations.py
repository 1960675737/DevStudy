import requests
import json
from feishu.feishu_doc.utils.get_tenant_access_token import get_valid_tenant_access_token

def send_feishu_message(msg):
	url = "https://open.feishu.cn/open-apis/im/v1/messages"
	params = {"receive_id_type": "chat_id"} #  open_id: ou_1de6f92ca95696bb03af28216bad9be0 user_id: cc1d1a1d
	msg = msg
	msgContent = {
		"text": msg,
	}
	req = {
		"receive_id": "oc_49d6c74f45a471688aafa728e8e8e154",  #  id
		"msg_type": "text",
		"content": json.dumps(msgContent)
	}
	payload = json.dumps(req)
	headers = {
		'Authorization': f'Bearer {get_valid_tenant_access_token()}',  # your access token
		'Content-Type': 'application/json; charset=utf-8'
	}
	response = requests.post( url, params=params, headers=headers, data=payload)
	print(response.headers['X-Tt-Logid'])