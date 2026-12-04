# 李冠毅 · 个人主页

中英双语的单页学术主页，纯手写 HTML / CSS / JavaScript，无框架、无外部字体、无追踪脚本。

线上地址：<https://lgy917.github.io/>

## 文件结构

```
.
├── index.html              页面内容（中英文成对出现）
├── favicon.svg             浏览器标签页图标
├── assets/
│   ├── css/style.css       全部样式
│   ├── js/main.js          语言切换、导航、滚动动画
│   └── img/
│       ├── subdiffusion.svg   首屏图（数值解，脚本生成）
│       └── og.png             分享预览图
├── tools/
│   ├── make_figure.py      生成首屏图
│   └── social-card.html    生成 og.png 的源文件
└── README.md
```

## 本地预览

```bash
python -m http.server 8000
# http://localhost:8000/
# 英文版：http://localhost:8000/?lang=en
```

## 维护说明

- 页面文字都在 `index.html`，中英文以 `.zh` / `.en` 成对出现，改一处记得改另一处。
- 配色与字号在 `assets/css/style.css` 顶部的 `:root` 里。
- 首屏图由 `tools/make_figure.py` 生成：用 L1 格式求解 `D_t^αu = λu_xx`，取 `λ = π⁻²`、初值 `sin(πx)`、`t = 2`。`α = 1` 时数值峰值与解析解 `exp(−2)` 相差小于 `1e-3`。
- 部署方式：GitHub Pages，`main` 分支根目录。推送后约一分钟自动更新。
