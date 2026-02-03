import json




with open("example.json", 'r', encoding='utf-8') as f:
    data = json.load(f)


q = data[:100]


with open("example_100.json", 'w', encoding='utf-8') as f:
    json.dump(q, f, ensure_ascii=False, indent=4)




