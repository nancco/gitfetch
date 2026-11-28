
# GitFetch-懒人 HTML & README 生成工具

**[English](./README.en.md) | 中文**

[![在线预览](https://img.shields.io/badge/Live--Demo-Online-22c55e?style=flat-square&logo=firefox)](https://nancco.github.io/gitfetch)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)

> 给 GitHub 小白、编程新手、摸鱼懒人准备的偷懒小工具。
> 不想改后缀、不想背 Markdown 符号？拿来直接用！

## 📖 项目介绍

很多新手刚玩 GitHub、搭个人网页，经常卡在两件小事上：

1. 保存网页代码，一不小心变成 `xxx.html.txt`，网页打不开
2. 写仓库 README，记不住 `#`、`[]()` 这些 Markdown 格式，排版乱糟糟

本项目提供几套**纯本地离线网页工具**，不上传任何数据，浏览器打开就能跑；另外附带两个 Python 采集脚本，用来检索 GitHub 上的开源软件项目。

- **HTML 生成器**：粘贴代码，一键下载标准 `.html` 文件，避开后缀坑
- **README 生成器**：内置 4 套预设模板，改改文字，一键导出规范 `README.md`
- **主页直达工具**：粘贴仓库链接，一键跳到 Release / 源码 / 在线页面
- **Python 采集脚本**：检索开源客户端项目，导出仓库信息与 Release 链接

> 定位：偷懒捷径，不是教学工具。想快速做出成品直接用；想认真学语法，文档里给你备好官方链接。

## 🌐 工具入口

所有网页文件都是静态页面，下载到本地双击打开即可：

| 文件 | 作用 |
| --- | --- |
| `index.html` | 主页：仓库链接直达 Release / 源码 / 在线页面 |
| `html-maker.html` | HTML 一键导出工具 |
| `readme-maker.html` | README 生成工具（带 4 套预设模板） |

## 💻 运行环境

### 网页工具（index / html-maker / readme-maker）

- **环境**：任意现代浏览器（Chrome、Edge、Safari、360 等）
- **联网**：不需要联网，纯离线本地运行
- **平台**：Windows / Mac / Linux 全平台通用
- **隐私**：你的代码、文字全部留在本机，不会上传到任何服务器

### 配套 Python 采集脚本

- **环境**：Python 3.x
- **依赖**：`pip install requests`
- **用途**：调用 GitHub 公开接口，检索开源客户端项目，抓取仓库元数据与 Release 链接
- ⚠️ **注意**：脚本**不是通用网页爬虫**，仅用于 GitHub 项目检索；访问 GitHub 网络不佳时会请求失败。可在脚本顶部填写 GitHub 个人 Token 提高接口限额，**切勿把真实 Token 提交到仓库**。

## 🚀 使用方法

1. 把本项目全部文件下载到本地同一个文件夹
2. 双击打开你需要的网页工具
3. **HTML 生成器**：粘贴代码 → 设置文件名 → 点击下载
4. **README 生成器**：选择匹配场景的预设模板 → 修改内容 → 预览 → 导出 `.md` 文件
5. 导出好的文件直接上传 GitHub 仓库即可

### 脚本运行

```bash
pip install requests

# 海外版（英文注释与输出）
python3 github_scout.py

# 国内版（中文提示，附带 Release 加速链接）
python3 gh_cn_scout.py
```

## 📚 学习参考

本工具仅作为偷懒辅助捷径，不替代官方规范教学：

- **简易入门**：仓库内 `example-zh.txt` / `example-en.txt` 极简语法示例
- **权威完整教程**：[GitHub 官方 Markdown 语法文档](https://docs.github.com/zh/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

想偷懒走捷径用工具，想认真学语法看官方，完全自由选择。

## 🔍 脚本筛选规则

- 目标：Dart(Flutter) / Kotlin(Android 原生) / Swift(iOS 原生) / Tauri 桌面客户端
- 仅保留带有 README 和至少一个 Release 的仓库
- 纯 HTML/CSS/JS 网页、H5、静态站、SDK、库和模板，需在人工复核时剔除

## ⚠️ 免责声明

1. 本工具仅供个人学习、非商用开源场景使用。
2. 所有操作在本地浏览器完成，本项目不会收集、存储你的任何代码和文本内容。
3. 工具仅作为辅助偷懒工具，不保证适配所有极端特殊代码场景。
4. Python 脚本仅用于合规检索公开开源项目，禁止违规爬取；违规使用造成的后果由使用者自行承担。
5. 本项目不提供软件下载，所有链接均跳转到原作者页面或第三方平台；打开何种内容，由使用者自行判断合规性与安全性。
6. 工具只是捷径，不能替代规范学习，请自行把握学习节奏。

## ⭐ 最后

1.✅ 推荐使用网页版，直接打开 html-maker.html 即可，无需配置环境。

2.⚠️ Python 脚本为进阶功能，需要自行配置 Python 环境，新手不推荐。

专为被「改后缀、写文档」搞崩溃的小白量身打造，降低入门门槛，留住学习热情。
如果这个小工具帮到了你，欢迎点个 Star 支持持续更新！
