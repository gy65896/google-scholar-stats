import json

import requests


def fetch_metric(metric):
    response = requests.get(
        f"https://google-scholar-badge.vercel.app/{metric}",
        params={"user": "5qAe9ZMAAAAJ"},
        timeout=30,
    )
    response.raise_for_status()
    badge = response.json()
    value = str(badge.get("message", ""))
    if badge.get("label", "").lower() != metric or not value.isdecimal() or int(value) <= 0:
        raise ValueError(f"Invalid Scholar response for {metric}")
    return int(value)


def create_badge_file(label, message, color, style, filename):
    """创建普通徽章数据文件"""
    data = {
        "schemaVersion": 1,
        "label": label,
        "message": str(message),
        "color": color,
        "style": style
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
    print(f"已创建徽章文件: {filename}")

def create_combined_badge(citations, filename):
    """创建带有Google Scholar logo的组合徽章"""
    data = {
        "schemaVersion": 1,
        "label": "Google Scholar",
        "message": f"Citations: {citations}",
        "color": "1f1f18",
        "style": "flat-square",
        "logoSvg": "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA1MTIgNTEyIj48cGF0aCBmaWxsPSIjNDI4NUY0IiBkPSJNMjU2IDQxMS4xMkwwIDIwMi42NjcgMjU2IDBoMjU2djIwMi42NjdsLTI1NiAyMDguNDUzeiIvPjxwYXRoIGZpbGw9IiNGRkZGRkYiIGQ9Ik0yNTYgNDExLjEyTDI1NiAzMTEuNjk0IDE3OC42NTcgMjU2IDE0Ni4wODcgMjU2bDEwOS45MTMgMTU1LjEyeiIvPjxjaXJjbGUgZmlsbD0iI0ZGRkZGRiIgY3g9IjIwMS4wNDMiIGN5PSIxODUuNzgyIiByPSI0MS4zOTEiLz48cGF0aCBmaWxsPSIjRkZGRkZGIiBkPSJNMzc3LjM5NiAxODIuODA5aC00Mi40MzV2NDIuNGgtMjEuMnYtNDIuNGgtNDIuMzk2di0yMS4yaDQyLjM5NnYtNDIuNGgyMS4ydjQyLjRoNDIuNDM1djIxLjJ6Ii8+PC9zdmc+"
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
    print(f"已创建组合徽章文件: {filename}")

def main():
    # Validate the complete set before replacing any badge.
    citations, h_index, i10 = map(fetch_metric, ("citations", "h-index", "i10-index"))
    if citations < max(h_index ** 2, 10 * i10):
        raise ValueError("Inconsistent Scholar metrics")
    print(f"Citations: {citations}, h-index: {h_index}, i10-index: {i10}")
    create_combined_badge(str(citations), "badge-scholar-citations.json")
    for label, value, filename in [
        ("citations", citations, "badge-citations.json"),
        ("h-index", h_index, "badge-hindex.json"),
        ("i10-index", i10, "badge-i10index.json"),
    ]:
        create_badge_file(label, value, "1f1f18", "flat-square", filename)


if __name__ == "__main__":
    main()
