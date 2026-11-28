# GitFetch-Lazy HTML & README Generator

[![Live Demo](https://img.shields.io/badge/Live--Demo-Online-22c55e?style=flat-square&logo=firefox)](https://nancco.github.io/gitfetch)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)


**[中文](./README.md) | English**

> A time-saving toolkit for GitHub beginners, new coders, and anyone who wants to skip the hassle.
> No more file-extension bugs, no more memorizing Markdown syntax — just use it.

## 📖 Introduction

New GitHub users often get stuck on two annoying little things:

1. Saved web code turns into `xxx.html.txt` and won't open properly
2. Writing a repo README, they can't remember `#`, `[]()` and other Markdown syntax, so the layout turns out messy

This project provides a few **fully offline web tools**. No data is uploaded; everything runs in the browser. It also ships two Python scraper scripts for searching open-source software projects on GitHub.

- **HTML Maker**: Paste your code and download a standard `.html` file directly, avoiding extension pitfalls
- **README Maker**: 4 built-in preset templates; tweak the text and export a clean `README.md` in one click
- **Homepage helper**: Paste a repo URL and jump straight to Releases / source / live site
- **Python scraper scripts**: Search open-source client projects and export repo metadata with Release links

> Position: a shortcut tool, not a tutorial. Use it to ship something quickly; if you want to learn the syntax properly, official docs are linked below.

## 🌐 Tools

All web files are static pages — download them locally and open by double-clicking:

| File | Purpose |
| --- | --- |
| `index.html` | Homepage: jump from a repo link to Releases / source / live page |
| `html-maker.html` | One-click HTML file exporter |
| `readme-maker.html` | README generator (4 preset templates included) |

## 💻 Requirements

### Web tools (index / html-maker / readme-maker)

- **Environment**: any modern browser (Chrome, Edge, Safari, etc.)
- **Network**: no internet required; fully offline and local
- **Platform**: Windows / Mac / Linux all supported
- **Privacy**: your code and text stay on your device; nothing is uploaded to any server

### Python scraper scripts

- **Environment**: Python 3.x
- **Dependency**: `pip install requests`
- **Purpose**: call GitHub's public API to search open-source client projects and fetch repo metadata with Release links
- ⚠️ **Note**: the scripts are **not a general web scraper**; they only search GitHub projects. Requests may fail when GitHub access is unstable. You may add a GitHub personal token at the top of a script to raise the API rate limit — **never commit a real token**.

## 🚀 How to Use

1. Download all project files into one local folder
2. Double-click the web tool you need
3. **HTML Maker**: paste code → set a file name → download
4. **README Maker**: pick the preset that matches your scenario → edit content → preview → export the `.md` file
5. Upload the generated files straight to your GitHub repo

### Running the scripts

```bash
pip install requests

# Overseas version (English comments & output)
python3 github_scout.py

# China version (Chinese prompts, with accelerated Release links)
python3 gh_cn_scout.py
```

## 📚 Learning Resources

This tool is a lazy shortcut only and does not replace official documentation:

- **Quick start**: minimal syntax examples in `example-zh.txt` / `example-en.txt`
- **Full official guide**: [GitHub Official Markdown Syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

Use the tool for a quick shortcut, or read the official docs if you want to learn properly — your choice.

## 🔍 Script Filtering Rules

- Targets: Dart(Flutter) / Kotlin(Android native) / Swift(iOS native) / Tauri desktop clients
- Keep only repos that have a README and at least one Release
- Plain HTML/CSS/JS pages, H5, static sites, SDKs, libraries and templates are expected to be removed during manual review

## ⚠️ Disclaimer

1. This tool is for personal learning and non-commercial open-source use only.
2. All operations run locally in the browser; this project does not collect or store any of your code or text.
3. This is an auxiliary shortcut tool and is not guaranteed to fit every extreme code scenario.
4. The Python scripts are only for compliant searching of public open-source projects; unauthorized crawling is prohibited. You are responsible for any consequences of misuse.
5. This project does not provide software downloads; all links redirect to the original author's page or a third-party platform. You are responsible for judging the compliance and safety of whatever you open.
6. The tool is a shortcut, not a replacement for proper learning — set your own pace.

## ⭐ Star if Useful

1.✅ Recommended: Web version. Open html-maker.html directly, no environment setup required.

2.⚠️ Python scripts are for advanced users only. Python environment required, not recommended for beginners.

Built for beginners who have been crushed by file extensions and README writing, to lower the barrier and keep the motivation going.
If this little tool helps you, feel free to leave a Star to support future updates!
