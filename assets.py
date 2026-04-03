import re
text=open('main.js','r',encoding='utf-8',errors='ignore').read()
assets=sorted(set(re.findall(r"static/media/[^\"']+", text)))
print(len(assets))
print("\n".join(assets))
