<div align="center">

<img src="assets/banner.svg" alt="3D Portfolio" width="100%"/>

</div>

<div align="center">

![Three.js](https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)
![WebGL](https://img.shields.io/badge/WebGL-990000?style=for-the-badge&logo=webgl&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)

**Portfolio of Sana Yaswanth Raj Mouli, Software Engineer focused on Go, Python/FastAPI, TypeScript and multi-model AI systems.**

</div>

## What is here

| Path | What it is |
|---|---|
| `index.html` | Single-page portfolio (sections: hero, gate, pathways, lessons, eternity). Zero build step. |
| `project.html` | Project detail page |
| `resume.html` | Resume page; PDFs in `downloads/` and `assets/resume.pdf` |
| `landing-pages/` | Standalone WebGL landing pages, including the holographic resume card |
| `public/landing-pages/` | Same pages plus `kage.html` and a vendored `three.min.js` |
| `src/shaders/` | React and ThreeUI shader components: landing-page frame, recipes, typography, holo card |
| `src/Scene.tsx` | Entry component that mounts the landing page with configured typography and colors |
| `assets/projects/` | Project preview images |
| `scripts/generate_fire_resume.py` | Script that generates the themed resume PDF |

> The preview images in `assets/projects/` are design mockups for the portfolio, not captures of the running apps.

## Option 1: standalone HTML

Open `index.html` in a browser, or deploy the folder as-is to Vercel, Netlify, GitHub Pages or Render.

```bash
git clone https://github.com/yash249114/portfolio.git
cd portfolio
python3 -m http.server 8000     # then open http://localhost:8000
```

## Option 2: React / ThreeUI integration

1. Copy `public/landing-pages/` into your React/Vite project's `public/`.
2. Copy `src/shaders/` and `src/Scene.tsx` into your project's `src/`.
3. Render `<Scene />` from `src/Scene.tsx`, which mounts `<KageLandingPage />` with your typography and color props.

## Featured projects

| Project | Repo |
|---|---|
| Loom, local-first multi-model AI coding agent | [yash249114/loom](https://github.com/yash249114/loom) |
| FinFlow, AI-native financial intelligence platform | [yash249114/finflow](https://github.com/yash249114/finflow) |
| Albus, AI-proctored coding assessments | [yash249114/ai-proctoring-platform](https://github.com/yash249114/ai-proctoring-platform) |
