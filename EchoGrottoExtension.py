# 代码未完成
import requests

# URL 地址
url = 'https://example.com/EchoGrotto.json'


def onlineEchoGrotto(url=)
# 发送 GET 请求
response = requests.get(url)

# 检查请求是否成功
if response.status_code == 200:
    # 解析 JSON 数据
    data = response.json()
    
    # 打印解析后的 JSON 数据
    print(data)
    
    # 如果需要，可以进一步处理数据
    echo_list = data.get('echo', [])
    for message in echo_list:
        print(message)
else:
    print(f"请求失败，状态码：{response.status_code}")
