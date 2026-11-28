"""
国内版采集GitHub脚本
只采集候选仓库的元信息与 Release 链接，不下载任何安装包；入库、简介、平台、界面语言全部人工审核后手动填写。

收录范围：Dart(Flutter) / Kotlin(安卓原生) / Swift(iOS原生) / Tauri(Rust + tauri 关键词)
自动过滤：无 README、无 Release 发布页的仓库
不收录：纯 HTML/CSS/JS 网页、H5、静态站点、纯 SDK / 类库 / 模板（人工审核阶段剔除）

依赖：pip install requests
运行：python3 gh_cn_scout.py
"""

import base64
import json
import re
import time

# ========== 配置区 ==========
GITHUB_TOKEN = ""            # 填 GitHub 个人 token 可提高限额；留空也能跑，但匿名很容易限流
PROXY_PREFIX = "https://shturl.cc//"   # Release 加速前缀，直达发布页（不需要可留空 ""）
OUTPUT_JSON = "raw_collect_cn.json"
MIN_STARS = 5                # 过滤星数过低的仓库
PER_PAGE = 30
PREFER_CHINESE_README = False  # True：只保留 README 含中文的仓库；False：不按语言过滤
# Dart / Kotlin / Swift；Tauri 底层是 Rust，靠标题/描述里的 tauri 关键词识别
SEARCH_QUERY = (
    "(language:Dart OR language:Kotlin OR language:Swift "
    "OR (language:Rust tauri)) is:public sort:updated-desc"
)
# ============================

headers = {}
if GITHUB_TOKEN:
    headers["Authorization"] = f"token {GITHUB_TOKEN}"

CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def fetch_readme(full_name):
    """返回 (是否有 README, README 文本)。README 方便人工阅读、翻译并撰写中文简介。"""
    url = f"https://api.github.com/repos/{full_name}/readme"
    resp = requests.get(url, headers=headers, timeout=10)
    if resp.status_code != 200:
        return False, ""
    try:
        content = base64.b64decode(resp.json()["content"]).decode("utf-8", errors="ignore")
    except Exception:
        content = ""
    return True, content


def has_release(full_name):
    """检测仓库是否存在 Release 发布页（至少有一个发布）。"""
    url = f"https://api.github.com/repos/{full_name}/releases"
    resp = requests.get(url, headers=headers, timeout=10)
    return resp.status_code == 200 and len(resp.json()) > 0


def get_repos(page=1):
    url = "https://api.github.com/search/repositories"
    params = {"q": SEARCH_QUERY, "per_page": PER_PAGE, "page": page}
    resp = requests.get(url, params=params, headers=headers, timeout=15)
    if resp.status_code != 200:
        print(f"搜索失败 {resp.status_code}: {resp.text}")
        return []
    return resp.json()["items"]


def main():
    raw_list = []
    print("采集：Dart / Kotlin / Swift / Tauri(Rust) | 有 README + 有 Release")
    if PREFER_CHINESE_README:
        print("已开启：仅保留 README 含中文的仓库")
    repos = get_repos(page=1)

    for repo in repos:
        stars = repo["stargazers_count"]
        if stars < MIN_STARS:
            continue

        full_name = repo["full_name"]

        has_readme, readme_text = fetch_readme(full_name)
        if not has_readme:
            print(f"跳过 {full_name}：无 README")
            time.sleep(0.4)
            continue
        if PREFER_CHINESE_README and not CJK_RE.search(readme_text):
            print(f"跳过 {full_name}：README 无中文")
            time.sleep(0.4)
            continue
        if not has_release(full_name):
            print(f"跳过 {full_name}：无 Release 安装包")
            time.sleep(0.4)
            continue

        repo_url = repo["html_url"]
        release_raw_url = f"{repo_url}/releases"
        release_acc_url = PROXY_PREFIX + release_raw_url if PROXY_PREFIX else release_raw_url
        license_info = repo.get("license")
        license_name = license_info["name"] if license_info else "未标注协议"

        item = {
            "name": repo["name"],
            "full_name": full_name,
            "author": repo["owner"]["login"],
            "en_desc": repo["description"],
            "language": repo["language"],
            "framework": "",            # 人工填：Flutter / Android原生 / iOS原生 / Tauri
            "stars": stars,
            "repo_home": repo_url,
            "release_page": release_raw_url,
            "release_accelerate": release_acc_url,
            "updated_at": repo["updated_at"],
            "zh_desc": "",              # 人工读 README 后提炼一句话中文简介
            "lanzou_backup": "",        # 人工补国内网盘备用链接（可选）
            "tags": [],
            "platform": "",             # 人工填：android / ios / windows / mac / cross
            "ui_lang": "",              # 人工核对：中文 / 多语言(含中文) / 英文
            "license": license_name,
            "is_passed": False          # 审核通过改为 true，前端才会展示
        }
        raw_list.append(item)
        print(f"✅ {full_name} | lang:{repo['language']} | license:{license_name} | ⭐{stars}")
        time.sleep(0.4)

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(raw_list, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 采集完成，共 {len(raw_list)} 条，已保存到 {OUTPUT_JSON}")
    print("审核流程：读 README → 翻译理解 → 写 zh_desc → 看 Release 安装包填 platform / framework / ui_lang → is_passed 改为 true")

    except Exception as err:
    print(f"\n❌ 出错啦：{err}")

   input("\n按回车关闭窗口……")
