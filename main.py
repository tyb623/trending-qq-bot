import os
import random
import requests
from bs4 import BeautifulSoup
from deep_translator import GoogleTranslator

# -------------------------- 配置项 --------------------------
# 每次推送的仓库数量（1-3个，可自行调整）
NUM_REPOS = 3
# Trending 页面地址：可指定语言，例如 Python 改为 https://github.com/trending/python?since=daily
# 其他可选语言：java, go, javascript, rust, typescript, c++等
TRENDING_URL = "https://github.com/trending?since=daily"
# Qmsg酱推送地址（无需修改，KEY和QQ号从环境变量读取）
QMSG_URL = "https://qmsg.zendee.cn/send/{}"
# 请求头，模拟浏览器访问
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
# -----------------------------------------------------------

def get_trending_repos():
    """抓取GitHub Trending页面并解析仓库信息"""
    try:
        response = requests.get(TRENDING_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"抓取Trending页面失败: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    repo_articles = soup.find_all("article", class_="Box-row")
    repos = []

    for article in repo_articles:
        try:
            # 提取仓库名和链接
            title_tag = article.find("h2", class_="h3 lh-condensed").find("a")
            repo_path = title_tag["href"].strip()
            repo_name = repo_path.lstrip("/")
            repo_url = f"https://github.com{repo_path}"

            # 提取描述
            desc_tag = article.find("p", class_="col-9 color-fg-muted my-1 pr-4")
            desc_en = desc_tag.text.strip() if desc_tag else "无项目描述"

            # 提取编程语言
            lang_tag = article.find("span", itemprop="programmingLanguage")
            language = lang_tag.text.strip() if lang_tag else "未知"

            # 提取总Star数
            star_tags = article.find_all("a", class_="Link--muted d-inline-block mr-3")
            total_stars = star_tags[0].text.strip() if len(star_tags) > 0 else "未知"

            # 提取今日新增Star
            today_star_tag = article.find("span", class_="d-inline-block float-sm-right")
            today_stars = today_star_tag.text.strip() if today_star_tag else "未知"

            repos.append({
                "name": repo_name,
                "url": repo_url,
                "desc_en": desc_en,
                "language": language,
                "total_stars": total_stars,
                "today_stars": today_stars
            })
        except Exception as e:
            print(f"解析单个仓库信息失败: {e}")
            continue

    # 取前NUM_REPOS个仓库（可改为random.sample随机选择）
    selected = repos[:NUM_REPOS] if len(repos) >= NUM_REPOS else repos
    return selected

def translate_to_chinese(text):
    """将英文描述翻译为中文，失败则返回原文"""
    try:
        translator = GoogleTranslator(source='auto', target='zh-CN')
        return translator.translate(text)
    except Exception as e:
        print(f"翻译失败，使用原文: {e}")
        return text

def send_push(repos):
    """通过Qmsg酱推送消息到QQ"""
    qmsg_key = os.getenv("QMSG_KEY")
    qq_number = os.getenv("QQ_NUMBER")
    if not qmsg_key or not qq_number:
        print("未配置QMSG_KEY或QQ_NUMBER环境变量，无法推送")
        return False

    if not repos:
        print("没有可推送的仓库信息")
        return False

    # 组装纯文本推送内容（适配QQ消息格式）
    msg = "🔥 今日GitHub热门仓库推荐\n\n"
    for idx, repo in enumerate(repos, 1):
        desc_zh = translate_to_chinese(repo["desc_en"])
        msg += f"""【{idx}】{repo['name']}
🔗 仓库地址：{repo['url']}
📝 项目简介：{desc_zh}
💻 主要语言：{repo['language']}
⭐ 总Star数：{repo['total_stars']}
✨ 今日新增：{repo['today_stars']}

------------------------
"""

    try:
        resp = requests.post(
            QMSG_URL.format(qmsg_key),
            data={"msg": msg, "qq": qq_number},
            timeout=10
        )
        resp_json = resp.json()
        if resp_json.get("success"):
            print("推送QQ成功！")
            return True
        else:
            print(f"推送失败: {resp_json.get('reason')}")
            return False
    except Exception as e:
        print(f"发送推送请求失败: {e}")
        return False

if __name__ == "__main__":
    print("开始获取GitHub Trending仓库...")
    repos = get_trending_repos()
    print(f"成功获取{len(repos)}个仓库信息")
    if repos:
        send_push(repos)