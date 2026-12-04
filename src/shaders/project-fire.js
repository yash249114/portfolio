(() => {
  const canvases = [...document.querySelectorAll('[data-fire-field]')];
  if (!canvases.length) return;

  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const active = new Set();
  const setups = new Map();
  let frame = 0;
  let previous = 0;

  const resize = (canvas) => {
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    const width = Math.max(1, Math.round(rect.width * dpr));
    const height = Math.max(1, Math.round(rect.height * dpr));
    if (canvas.width === width && canvas.height === height) return;
    canvas.width = width;
    canvas.height = height;
    const setup = setups.get(canvas);
    if (setup) setup.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };

  const seed = (width, height, initial = false) => ({
    x: Math.random() * width,
    y: initial ? Math.random() * height : height + Math.random() * 28,
    rise: 13 + Math.random() * 27,
    drift: (Math.random() - 0.5) * 12,
    size: 0.7 + Math.random() * 1.7,
    phase: Math.random() * Math.PI * 2,
    life: Math.random(),
  });

  const create = (canvas) => {
    const ctx = canvas.getContext('2d', { alpha: true, desynchronized: true });
    if (!ctx) return null;
    const setup = { ctx, sparks: [], width: 1, height: 1 };
    setups.set(canvas, setup);
    resize(canvas);
    const rect = canvas.getBoundingClientRect();
    setup.width = rect.width;
    setup.height = rect.height;
    const count = canvas.dataset.fireField === 'backdrop' ? 52 : canvas.dataset.fireField === 'visual' ? 22 : 15;
    setup.sparks = Array.from({ length: count }, () => seed(setup.width, setup.height, true));
    return setup;
  };

  const paint = (canvas, setup, delta, time) => {
    const rect = canvas.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    if (rect.width !== setup.width || rect.height !== setup.height) {
      setup.width = rect.width;
      setup.height = rect.height;
      resize(canvas);
    }
    const { ctx, width, height } = setup;
    ctx.clearRect(0, 0, width, height);
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    for (let i = 0; i < setup.sparks.length; i++) {
      const spark = setup.sparks[i];
      spark.life += delta * (0.12 + spark.rise / 250);
      spark.y -= spark.rise * delta;
      spark.x += (spark.drift + Math.sin(time * 0.0013 + spark.phase) * 5) * delta;
      if (spark.y < -18 || spark.life > 1.25 || spark.x < -12 || spark.x > width + 12) {
        setup.sparks[i] = seed(width, height);
        continue;
      }
      const alpha = Math.max(0, (1 - spark.life / 1.25) * (0.23 + Math.sin(time * 0.004 + spark.phase) * 0.11));
      ctx.strokeStyle = `rgba(255,${Math.round(95 + 105 * (1 - spark.life))},${Math.round(28 + 42 * (1 - spark.life))},${alpha})`;
      ctx.lineWidth = spark.size;
      ctx.beginPath();
      ctx.moveTo(spark.x, spark.y);
      ctx.lineTo(spark.x - spark.drift * 0.022, spark.y + spark.size * 3.2);
      ctx.stroke();
    }
    if (dpr > 1.5) ctx.setTransform(1.5, 0, 0, 1.5, 0, 0);
  };

  const tick = (time) => {
    frame = 0;
    const delta = previous ? Math.min((time - previous) / 1000, 0.05) : 1 / 60;
    previous = time;
    for (const canvas of active) {
      const setup = setups.get(canvas) || create(canvas);
      if (setup) paint(canvas, setup, delta, time);
    }
    if (active.size && !reducedMotion && !document.hidden) frame = requestAnimationFrame(tick);
  };

  const wake = () => {
    if (!frame && active.size && !reducedMotion && !document.hidden) frame = requestAnimationFrame(tick);
  };

  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      const canvas = entry.target;
      if (entry.isIntersecting) {
        if (!setups.has(canvas)) create(canvas);
        active.add(canvas);
      } else active.delete(canvas);
    }
    if (reducedMotion) {
      for (const canvas of active) {
        const setup = setups.get(canvas);
        if (setup) paint(canvas, setup, 0, performance.now());
      }
    } else wake();
  }, { rootMargin: '100px', threshold: 0.01 });

  canvases.forEach((canvas) => observer.observe(canvas));
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) { previous = 0; wake(); }
  });
  window.addEventListener('resize', () => {
    for (const canvas of active) resize(canvas);
    wake();
  }, { passive: true });
})();
