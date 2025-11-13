import json
import random

# 回声洞文件路径
EchoGrottoPath = "./file/EchoGrotto.json"


def echoGrotto():
    # 读取回声洞的json文件
    with open(EchoGrottoPath, 'r') as eg:
        data = json.load(eg)
        
    echoList = data["echo"]    # echoList : 回声洞列表
    # 随机获取一句回声
    echo = random.choice(echoList)
    
    return echo
    
    
def printEchoGrotto():
    print(echoGrotto())
    
    
if __name__ == "__main__":
    printEchoGrotto()
    
