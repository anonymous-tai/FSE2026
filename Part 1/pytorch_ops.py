import re
import requests


url = "https://raw.githubusercontent.com/pytorch/pytorch/main/aten/src/ATen/native/native_functions.yaml"
resp = requests.get(url)
resp.raise_for_status()
content = resp.text


pattern = re.compile(r'func:\s*([a-zA-Z0-9_]+)')
ops = pattern.findall(content)


unique_ops = sorted(set(ops))


print(f"Total number of ATen operators (deduplicated): {len(unique_ops)}")
print("Example ops:", unique_ops[:20])

