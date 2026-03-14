# Python JSON 处理

import json

# 序列化
data = {
    "name": "张三",
    "age": 25,
    "skills": ["Python", "JavaScript"],
    "address": {"city": "北京", "zip": "100000"}
}

# 转 JSON 字符串
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print(json_str)

# 写入文件
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 反序列化
parsed = json.loads(json_str)
print(parsed["name"])

# 读取文件
with open("data.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

# 自定义编码
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def to_json(self):
        return {"name": self.name, "age": self.age}

person = Person("张三", 25)
print(json.dumps(person, default=lambda p: p.to_json()))
