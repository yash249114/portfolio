# Sana Yaswanth Raj Mouli — 3D Kage Portfolio

## Option 1: Standalone HTML (Zero Build Step)
Open `index.html` directly in any browser or deploy it to Vercel, Netlify, or GitHub Pages.

## Option 2: React / ThreeUI Component Integration
1. Copy `public/landing-pages/` into your React/Vite project's `public/` directory.
2. Copy `src/shaders/` and `src/Scene.tsx` into your project's `src/` directory.
3. Render `<Scene />` from `src/Scene.tsx` (which mounts `<KageLandingPage />` with your configured typography and color props).
