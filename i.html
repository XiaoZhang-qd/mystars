
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Repository Card</title>

<style>
* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    min-height: 100%;
}

body {
    min-height: 100vh;
    background: #000;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 12px;
    font-family: -apple-system, BlinkMacSystemFont,
        "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
}

/* 长方形卡片 */
.github-card {
    width: 989px;
    max-width: 100%;
    aspect-ratio: 1.91 / 1;
    height: auto;
    background: #fff;
    border-radius: 32px;
    position: relative;
    overflow: hidden;
    color: #24292f;
}

/* 内容 */
.card-content {
    position: absolute;
    inset: 0;
    padding: 7.5% 4.5%;
}

/* 头像：固定右上角 */
.avatar {
    position: absolute;
    top: 13%;
    right: 4.5%;
    width: 18%;
    aspect-ratio: 1 / 1;
    height: auto;
    display: block;
    object-fit: cover;
    object-position: center;
    border: none;
    border-radius: 16px;
    background: #f0f0f0;
}

/* 仓库名称 */
.repo-name {
    margin: 0;
    width: 72%;
    font-size: clamp(25px, 6.9vw, 69px);
    line-height: 1.2;
    font-weight: 400;
    letter-spacing: -1.5px;
    overflow-wrap: anywhere;
    color: #24292f;
}

.repo-name a {
    text-decoration: none;
    color: inherit;
}

.repo-name .owner {
    font-weight: 400;
}

.repo-name .project {
    font-weight: 750;
}

/* 描述 */
.desc {
    margin: 3.5% 0 0;
    width: 76%;
    font-size: clamp(12px, 2.75vw, 27px);
    line-height: 1.5;
    font-weight: 400;
    color: #777;
    overflow-wrap: anywhere;
}

/* 统计区域 */
.stats {
    position: absolute;
    left: 4.5%;
    bottom: 12%;
    display: flex;
    align-items: flex-start;
    gap: clamp(12px, 3.5vw, 35px);
}

/* 统计项目 */
.stat-item {
    min-width: clamp(48px, 11vw, 110px);
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #555b62;
}

.stat-top {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    min-height: 30px;
    font-size: clamp(14px, 2.6vw, 26px);
}

.stat-top svg {
    width: clamp(15px, 2.8vw, 28px);
    height: clamp(15px, 2.8vw, 28px);
    stroke: #737b84;
    stroke-width: 1.8;
    fill: none;
    flex-shrink: 0;
}

.stat-label {
    margin-top: 4px;
    font-size: clamp(10px, 2.2vw, 22px);
    color: #777;
    white-space: nowrap;
}

/* GitHub 图标 */
.github-link {
    position: absolute;
    right: 4.5%;
    bottom: 11%;
    width: clamp(23px, 4.3vw, 43px);
    aspect-ratio: 1;
    color: #8291a6;
}

.github-link svg {
    width: 100%;
    height: 100%;
    fill: currentColor;
}

/* 底部真实编程语言比例条 */
.bottom-bar {
    position: absolute;
    height: 4%;
    min-height: 5px;
    left: 0;
    right: 0;
    bottom: 0;
    display: flex;
    overflow: hidden;
    border-radius: 0;
    background: #e5e7eb;
    isolation: isolate;
}

.bottom-bar .language {
    height: 100%;
    flex-shrink: 0;
    min-width: 0;
    transition: filter 0.2s ease;
    cursor: default;
}

.bottom-bar .language:hover {
    filter: brightness(0.85);
}

/* 手机屏幕 */
@media (max-width: 600px) {

    body {
        padding: 8px;
    }

    .github-card {
        width: 100%;
        aspect-ratio: 1.91 / 1;
        border-radius: 18px;
    }

    .card-content {
        padding: 7% 4.5%;
    }

    .avatar {
        top: 13%;
        right: 4.5%;
        width: 18%;
        border-radius: 9px;
    }

    .repo-name {
        width: 76%;
        font-size: clamp(23px, 6.5vw, 39px);
        letter-spacing: -0.8px;
    }

    .desc {
        width: 78%;
        margin-top: 3%;
        font-size: clamp(11px, 2.8vw, 17px);
        line-height: 1.4;
    }

    .stats {
        left: 4.5%;
        bottom: 12%;
        right: 13%;
        justify-content: space-between;
        gap: 3px;
    }

    .stat-item {
        min-width: 0;
    }

    .stat-top {
        gap: 4px;
        min-height: 20px;
        font-size: clamp(12px, 3.8vw, 19px);
    }

    .stat-top svg {
        width: clamp(13px, 4vw, 20px);
        height: clamp(13px, 4vw, 20px);
    }

    .stat-label {
        font-size: clamp(9px, 2.8vw, 14px);
        margin-top: 2px;
    }

    .github-link {
        right: 3%;
        bottom: 12%;
        width: 6%;
    }
}
</style>
</head>

<body>

<div class="github-card" id="card"></div>

<script>
const params = new URLSearchParams(location.search);
const repoPath = params.get("repo");
const card = document.getElementById("card");

/* 没有参数时保持完全空白 */
if (repoPath && repoPath.trim()) {
    renderCard(repoPath.trim());
}

/* HTML 转义 */
function escapeHTML(str) {
    return String(str ?? "").replace(/[&<>"']/g, c => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[c]);
}

/* API 请求 */
async function fetchJSON(url) {
    const response = await fetch(url);

    if (!response.ok) {
        throw new Error("HTTP " + response.status);
    }

    return response.json();
}

/* 获取贡献者数量 */
async function getContributorCount(repo) {
    try {
        const response = await fetch(
            repo.contributors_url + "?per_page=100"
        );

        if (!response.ok) return 0;

        const data = await response.json();

        if (!Array.isArray(data)) return 0;

        const link = response.headers.get("Link");

        if (link) {
            const match = link.match(
                /[?&]page=(\d+)[^>]*>;\s*rel="last"/
            );

            if (match) {
                const totalPages = Number(match[1]);

                if (totalPages > 1) {
                    const lastResponse = await fetch(
                        repo.contributors_url +
                        "?per_page=100&page=" + totalPages
                    );

                    if (lastResponse.ok) {
                        const lastData =
                            await lastResponse.json();

                        if (Array.isArray(lastData)) {
                            return (totalPages - 1) * 100 +
                                lastData.length;
                        }
                    }
                }
            }
        }

        return data.length;

    } catch (error) {
        console.error(error);
        return 0;
    }
}

/* GitHub 编程语言颜色 */
const languageColors = {
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Python": "#3572A5",
    "Java": "#b07219",
    "C": "#555555",
    "C++": "#f34b7d",
    "C#": "#178600",
    "Go": "#00ADD8",
    "Rust": "#dea584",
    "Swift": "#F05138",
    "Kotlin": "#A97BFF",
    "PHP": "#4F5D95",
    "Ruby": "#701516",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Shell": "#89e051",
    "Dart": "#00B4AB",
    "Objective-C": "#438eff",
    "Vue": "#41b883",
    "SCSS": "#c6538c",
    "Lua": "#000080",
    "CMake": "#DA3434",
    "Makefile": "#427819",
    "R": "#198CE7",
    "Perl": "#0298c3",
    "Assembly": "#6E4C13",
    "Jupyter Notebook": "#DA5B0B"
};

/* 获取仓库真实编程语言比例 */
async function getLanguageBar(repo) {
    try {
        const languages = await fetchJSON(repo.languages_url);

        const entries = Object.entries(languages)
            .sort((a, b) => b[1] - a[1]);

        const total = entries.reduce(
            (sum, item) => sum + item[1], 0
        );

        if (!total) return "";

        return entries.map(([name, bytes]) => {
            const percentage = bytes / total * 100;

            const color = languageColors[name] || "#858585";

            return `
                <div
                    class="language"
                    title="${escapeHTML(name)}: ${percentage.toFixed(2)}%"
                    style="width:${percentage}%;background:${color}">
                </div>
            `;
        }).join("");

    } catch (error) {
        console.error(error);
        return "";
    }
}

/* SVG 图标 */
const icons = {
    contributors: `
    <svg viewBox="0 0 24 24">
        <path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
        <circle cx="10" cy="7" r="4"/>
        <path d="M20 21v-2a4 4 0 0 0-3-3.87"/>
        <path d="M16 3.13a4 4 0 0 1 0 7.75"/>
    </svg>`,

    issues: `
    <svg viewBox="0 0 24 24">
        <circle cx="12" cy="12" r="10"/>
        <circle cx="12" cy="12" r="1"/>
    </svg>`,

    stars: `
    <svg viewBox="0 0 24 24">
        <path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.3-6.2 3.3 1.2-6.8-5-4.9 6.9-1z"/>
    </svg>`,

    forks: `
    <svg viewBox="0 0 24 24">
        <circle cx="6" cy="5" r="2"/>
        <circle cx="18" cy="5" r="2"/>
        <circle cx="12" cy="19" r="2"/>
        <path d="M6 7v4a4 4 0 0 0 4 4h2"/>
        <path d="M18 7v4a4 4 0 0 1-4 4h-2"/>
        <path d="M12 15v2"/>
    </svg>`
};

/* 统计项目 */
function stat(icon, number, label) {
    return `
        <div class="stat-item">
            <div class="stat-top">
                ${icon}
                <span>${number}</span>
            </div>
            <div class="stat-label">${label}</div>
        </div>
    `;
}

/* GitHub 图标 */
const githubIcon = `
<svg viewBox="0 0 24 24">
    <path d="M12 .8a11.2 11.2 0 0 0-3.54 21.83c.56.1.77-.24.77-.54v-2.1c-3.14.68-3.8-1.33-3.8-1.33-.51-1.3-1.25-1.65-1.25-1.65-1.03-.7.08-.69.08-.69 1.14.08 1.74 1.17 1.74 1.17 1.02 1.74 2.67 1.24 3.32.95.1-.74.4-1.24.72-1.52-2.5-.29-5.13-1.25-5.13-5.56 0-1.23.44-2.24 1.16-3.03-.12-.29-.5-1.44.11-2.99 0 0 .95-.3 3.08 1.16a10.7 10.7 0 0 1 5.6 0c2.14-1.46 3.08-1.16 3.08-1.16.62 1.55.23 2.7.12 2.99.72.79 1.15 1.8 1.15 3.03 0 4.32-2.63 5.27-5.14 5.55.41.36.77 1.03.77 2.08v3.1c0 .3.2.65.78.54A11.2 11.2 0 0 0 12 .8z"/>
</svg>`;

/* 渲染卡片 */
async function renderCard(path) {
    try {
        const parts = path.split("/");

        if (parts.length !== 2 ||
            !parts[0] || !parts[1]) {
            throw new Error("仓库参数格式错误");
        }

        const repo = await fetchJSON(
            "https://api.github.com/repos/" +
            parts.map(encodeURIComponent).join("/")
        );

        const contributorCount =
            await getContributorCount(repo);

        const languageBar =
            await getLanguageBar(repo);

        const owner = escapeHTML(repo.owner.login);
        const project = escapeHTML(repo.name);
        const description = escapeHTML(
            repo.description || "暂无描述"
        );

        const avatar = escapeHTML(repo.owner.avatar_url);
        const repoURL = escapeHTML(repo.html_url);

        card.innerHTML = `
            <div class="card-content">

                <img class="avatar"
                    src="${avatar}"
                    alt="${owner}"
                    referrerpolicy="no-referrer">

                <h1 class="repo-name">
                    <a href="${repoURL}"
                       target="_blank"
                       rel="noopener noreferrer">
                        <span class="owner">${owner}/</span><span class="project">${project}</span>
                    </a>
                </h1>

                <p class="desc">${description}</p>

                <div class="stats">
                    ${stat(icons.contributors,
                        contributorCount, "Contributor")}

                    ${stat(icons.issues,
                        repo.open_issues_count ?? 0, "Issue")}

                    ${stat(icons.stars,
                        repo.stargazers_count ?? 0, "Stars")}

                    ${stat(icons.forks,
                        repo.forks_count ?? 0, "Forks")}
                </div>

                <a class="github-link"
                   href="${repoURL}"
                   target="_blank"
                   rel="noopener noreferrer">
                    ${githubIcon}
                </a>

            </div>

            <div class="bottom-bar">
                ${languageBar}
            </div>
        `;

    } catch (error) {
        console.error(error);
        card.innerHTML = "";
    }
}
</script>

</body>
</html>
