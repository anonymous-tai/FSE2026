import requests

def count_commits_gitee(owner, repo, year, token=None):
    since = f"{year}-01-01T00:00:00+08:00"
    until = f"{year}-07-31T23:59:59+08:00"
    page = 1
    total = 0
    while True:
        url = f"https://gitee.com/api/v5/repos/{owner}/{repo}/commits"
        params = {
            "since": since,
            "until": until,
            "page": page,
            "per_page": 100
        }
        if token:
            params["access_token"] = token
        resp = requests.get(url, params=params).json()
        if not resp or isinstance(resp, dict):  # 空结果或报错
            break
        total += len(resp)
        page += 1
    return total

if __name__ == "__main__":
    token = "6d66c97ee41a91863d695b4d9040999d"  # 替换成你申请的 token
    year = 2025
    count = count_commits_gitee("mindspore", "mindspore", year, token)
    print(f"MindSpore {year} 提交数: {count}")
