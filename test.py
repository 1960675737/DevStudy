from feishu_doc.bitable_operations import create_bitable

if __name__ == "__main__":
	folder_token = "CdDlf5PHMl0fPVdN6OvcbqCJnpd"
	file_name = "XCJ的测试多维表格"

	response = create_bitable(file_name, folder_token=folder_token)
	print(response)
