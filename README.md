# ⭐ My GitHub Stars

一个简洁、轻量的个人 GitHub Stars 收藏展示页。把 GitHub 上收藏的开源项目集中展示出来，方便浏览、搜索，也可以随机发现一个收藏项目。

<p align="center">
  <a href="https://xiaozhang-qd.github.io/mystars/"><strong>🌐 在线访问 My Stars</strong></a>
  ·
  <a href="https://github.com/XiaoZhang-qd/mystars">项目源码</a>
</p>

## ✨ 功能特性

- **仓库卡片**：展示仓库名称、简介和主要编程语言。
- **作者头像**：在每张仓库卡片右侧显示仓库所有者的 GitHub 头像，点击头像可访问作者主页。
- **快速搜索**：根据仓库名称或描述筛选收藏项目。
- **试试手气 🎲**：从当前显示的仓库中随机挑选一个，并在新标签页打开。
- **主题切换**：支持自动跟随系统、浅色和深色主题。
- **自动同步**：通过 GitHub Actions 自动同步和维护 Stars 数据。
- **轻量无依赖**：使用原生 HTML、CSS 和 JavaScript，无需前端框架或第三方运行库。
- **适配移动设备**：手机和桌面浏览器均可使用。

## 🚀 在线体验

直接打开：

**https://xiaozhang-qd.github.io/mystars/**

无需安装，也不需要登录即可浏览。

## 🧩 项目结构

```text
mystars/                      # 项目主目录
├── .github/
│   └── workflows/
│       └── sync-stars.yml    # GitHub Actions 自动同步工作流
│
├── index.html                # 网页主体：HTML、CSS、JavaScript
├── stars.json                # GitHub Stars 仓库数据
├── sync_stars.py             # Python 独立同步脚本(可本地运行)
├── README.md                 # 项目说明与使用文档
└── LICENSE                   # MIT 开源许可证
```

## 📦 数据格式

页面从 `stars.json` 读取仓库列表。数据包含最后更新时间，以及每个仓库的名称、链接、简介、主要语言和语言颜色。

示例：

```json
{
  "update_time": "2026-12-02 18:38 UTC",
  "repos": [
    {
      "description": "项目简介",
      "full_name": "owner/repository",
      "html_url": "https://github.com/owner/repository",
      "language": "Python",
      "color": "#3572A5"
    }
  ]
}
```

作者头像根据仓库的 `full_name` 中的用户名生成，不需要在数据文件中单独维护头像地址。

## 🛠️ 本地运行

先去[https://github.com/settings/tokens](https://github.com/settings/tokens)设置或者获取一个Github token

本项目是纯静态网页。你可以直接克隆仓库：

```shell
git clone https://github.com/XiaoZhang-qd/mystars.git
cd mystars
```
将你的GitHub Token作为环境变量设置到GH_TOKEN:

- Powershell
```shell
$env:GH_TOKEN = "Your GitHub Token"
```
- CMD
```shell
set GH_TOKEN=Your GitHub Token
```
- sh/bash/zsh
```shell
export GH_TOKEN="Your GitHub Token"
```
- fish
```shell
set -x GH_TOKEN "Your GitHub Token"
```
- csh/tcsh
```shell
setenv GH_TOKEN "Your GitHub Token"
```

运行:
```shell
python3 sync_stars.py
```

使用浏览器打开 `index.html` 即可查看页面。若浏览器限制本地文件读取，也可以启动一个简单的静态 HTTP 服务：

```bash
python -m http.server 8000
```

然后访问：

```text
http://localhost:8000
```

## 🧰 技术栈

- HTML5
- CSS3
- Vanilla JavaScript
- GitHub Actions
- GitHub Pages

## 📄 License

本项目代码以 [MIT License](LICENSE) 发布。

---

<p align="center">
  Made with ⭐ by <a href="https://github.com/XiaoZhang-qd">XiaoZhang-qd</a>
</p>
