# 李冠毅 · 个人主页

一个中英双语、单页的学术主页，纯手写 HTML / CSS / JavaScript，无框架、无外部字体、无追踪脚本。
托管在 GitHub Pages 后地址为 **https://lgy917.github.io/**。

---

## 文件结构

```
.
├── index.html              页面内容（中英文成对出现）
├── favicon.svg             浏览器标签页图标（朱红“李”印）
├── .nojekyll               告诉 GitHub Pages 不要跑 Jekyll
├── assets/
│   ├── css/style.css       全部样式
│   ├── js/main.js          语言切换、导航、滚动出现动画
│   └── img/
│       ├── subdiffusion.svg   首屏图（真实数值解，脚本生成）
│       └── og.png             分享到微信 / Twitter 时的预览图
├── tools/
│   ├── make_figure.py      生成首屏图
│   └── social-card.html    生成 og.png 的源文件
└── README.md
```

---

## 本地查看

直接双击 `index.html` 即可。若想模拟线上环境：

```bash
python -m http.server 8000
# 打开 http://localhost:8000/
# 英文版直达：http://localhost:8000/?lang=en
```

---

## 内容怎么改

### 中英文

每一段文字都是成对的：

```html
<span class="zh">中文内容</span>
<span class="en">English text</span>
```

改中文时请顺手改英文，否则切换语言后会看到旧内容。

### 常用位置

| 想改什么 | 在哪里 |
| --- | --- |
| 姓名、身份、一句话简介 | `index.html` 的 `<!-- HERO -->` 区块 |
| 邮箱、GitHub | 首屏按钮、`contact` 区块、`<head>` 里的 JSON-LD |
| 研究方向卡片 | `#research` 里的 `<article class="card">`，复制一个即可新增 |
| 论文 | `#work` 里的 `<article class="pub">` |
| 项目 | `#work` 里的 `<article class="project">` |
| 配色、字号、间距 | `assets/css/style.css` 顶部的 `:root` 变量 |
| 浏览器标题、分享文案 | `<head>` 里的 `<title>`、`meta`；英文标题在 `main.js` 顶部 `META` |

### 语言

默认中文。右上角按钮切换中英文，选择会记在浏览器 `localStorage` 里。链接加 `?lang=en` 可直接打开英文版。

---

## 发布到 GitHub Pages（网页版，不用命令行）

1. 打开 <https://github.com/new>。
2. **Repository name** 填 `lgy917.github.io`（必须与用户名一致，且小写），可见性选 **Public**，不要勾选 README / .gitignore，点 **Create repository**。
3. 在空仓库页面点 **uploading an existing file**。
4. 把本项目里的 **所有文件和文件夹**（`index.html`、`assets/`、`favicon.svg`、`README.md` 等）拖进去，点 **Commit changes**。
5. 进入仓库 **Settings → Pages**：
   - **Source** 选 *Deploy from a branch*
   - **Branch** 选 `main`，目录选 `/ (root)`，点 **Save**。
6. 等 1–2 分钟，访问 <https://lgy917.github.io/>。

> `.nojekyll` 是隐藏文件，拖拽上传时可能看不到。没有它也能正常显示（本站没有以下划线开头的目录），可以忽略。

以后修改内容：在仓库里点开 `index.html` → 铅笔图标 → 改完 **Commit changes**，一分钟左右自动更新。

## 发布到 GitHub Pages（命令行）

```bash
git init
git add .
git commit -m "Personal homepage"
git branch -M main
git remote add origin https://github.com/LGY917/LGY917.github.io.git
git push -u origin main
```

推送时需要 GitHub 的 Personal Access Token（Settings → Developer settings → Personal access tokens），不能用账号密码。

---

## 首屏那张图是怎么来的

`tools/make_figure.py` 用 L1 格式求解时间分数阶扩散方程

```
D_t^α u = λ u_xx,   λ = π⁻²,   u(x,0) = sin(πx),   0 < x < 1
```

取 `α = 0.4, 0.7, 1.0`，网格 `NX = 160`，时间步 `τ = 2/400`，输出 `t = 2` 的解，并直接写成与页面风格一致的 SVG。
`α = 1` 时数值峰值与解析解 `exp(−2) ≈ 0.1353` 相差小于 `1e-3`，可作为代码正确性的自检。

重新生成：

```bash
python tools/make_figure.py
```

这张图是**示意性的数值实验**，不是论文中的结果；如果不想让它看起来像研究成果，可以在图注里加一句“示意图”。

---

## 上线前请核对

- [ ] 邮箱是否为常用邮箱（页面目前用的是 `202618375@mail.sdu.edu.cn`）。
- [ ] 论文 `Production Decision Model Based on Dynamic Programming Algorithm` 的会议名称：目前写的是 “CPCI 会议论文集”，建议换成确切的会议/论文集名称。
- [ ] “GPA 前 3.5%”、获奖名称是否愿意公开；不想公开就删掉 `#about` 里的 `.facts` 或 `.honors` 区块。
- [ ] 硕士起止时间（目前写 2026–2029）。
- [ ] 如果 GitHub 用户名不是 `LGY917`，全局替换链接与 `<head>` 里的 `og:url`、JSON-LD。

---

## 设计说明

- 配色：暖纸色 `#f8f5ee` + 墨色 + 藏青 `#22377c` + 朱红 `#a83b2c`（印章）。
- 字体：标题用衬线（Palatino / 宋体），正文用系统无衬线，不加载任何网络字体，国内访问不受影响。
- 响应式：≥900px 双栏，手机单栏；导航在 860px 以下收进菜单按钮。
- 无障碍：跳转链接、键盘焦点样式、`aria` 标签、`prefers-reduced-motion` 降级；关闭 JavaScript 时内容仍完整显示。
