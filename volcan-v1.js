/* ============================================
   ESTACIÓN VOLCÁN — Scene Manager & Interactions
   ============================================ */

// ----- Generate particle layer -----
function spawnParticles() {
  const layer = document.querySelector('.scene-particles');
  if (!layer) return;
  const count = 28;
  for (let i = 0; i < count; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    const x = Math.random() * 100;
    const dur = 6 + Math.random() * 10;
    const delay = -Math.random() * dur;
    const drift = (Math.random() - 0.5) * 120;
    const scale = 0.5 + Math.random() * 1.5;
    p.style.setProperty('--x', x + '%');
    p.style.setProperty('--dur', dur + 's');
    p.style.setProperty('--delay', delay + 's');
    p.style.setProperty('--drift', drift + 'px');
    p.style.transform = `scale(${scale})`;
    // Tint variation: most embers, some yellow
    if (Math.random() > 0.7) {
      p.style.background = '#f5d23a';
      p.style.boxShadow = '0 0 6px #f5d23a, 0 0 12px #c4a52a';
    }
    layer.appendChild(p);
  }
}

// ----- Scene observer -----
function setupSceneObserver() {
  const sections = document.querySelectorAll('[data-scene-name]');
  const indicators = document.querySelectorAll('.scene-dot');
  const navLinks = document.querySelectorAll('.nav-links a');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting && entry.intersectionRatio > 0.35) {
        const scene = entry.target.dataset.sceneName;
        document.body.dataset.scene = scene;

        // Update indicator
        indicators.forEach((d) => {
          d.classList.toggle('active', d.dataset.scene === scene);
        });

        // Update nav
        navLinks.forEach((l) => {
          const href = l.getAttribute('href');
          l.classList.toggle('active', href === '#' + scene);
        });

        // Trigger reveal
        entry.target.querySelectorAll('.reveal').forEach((el, i) => {
          setTimeout(() => el.classList.add('in'), i * 80);
        });
      }
    });
  }, { threshold: [0.35, 0.5, 0.7] });

  sections.forEach((s) => observer.observe(s));
}

// ----- Nav scroll state -----
function setupNavScroll() {
  const nav = document.querySelector('.nav');
  if (!nav) return;
  const update = () => {
    nav.classList.toggle('scrolled', window.scrollY > 30);
  };
  window.addEventListener('scroll', update, { passive: true });
  update();
}

// ----- Indicator click navigation -----
function setupIndicatorClicks() {
  document.querySelectorAll('.scene-dot').forEach((dot) => {
    dot.addEventListener('click', () => {
      const target = document.querySelector(`[data-scene-name="${dot.dataset.scene}"]`);
      if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
}

// ----- Fuel selector -----
function setupFuelSelector() {
  const fuels = document.querySelectorAll('.fuel');
  const gaugeNum = document.querySelector('.gauge-readout .num');
  const gaugeLabel = document.querySelector('.gauge-readout .label');
  const gaugeNeedle = document.querySelector('.gauge-needle');

  fuels.forEach((fuel) => {
    fuel.addEventListener('click', () => {
      fuels.forEach((f) => f.classList.remove('active'));
      fuel.classList.add('active');
      const price = fuel.dataset.price;
      const name = fuel.dataset.name;
      const angle = parseFloat(fuel.dataset.angle || 0);

      if (gaugeNum) {
        // Animate number
        const start = parseFloat(gaugeNum.textContent) || 0;
        const end = parseFloat(price);
        const dur = 500;
        const t0 = performance.now();
        const step = (t) => {
          const k = Math.min(1, (t - t0) / dur);
          const ease = 1 - Math.pow(1 - k, 3);
          gaugeNum.textContent = (start + (end - start) * ease).toFixed(2);
          if (k < 1) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
      }
      if (gaugeLabel) gaugeLabel.textContent = name;
      if (gaugeNeedle) gaugeNeedle.style.transform = `rotate(${angle}deg)`;
    });
  });
}

// ----- Location selector -----
function setupLocations() {
  const locs = document.querySelectorAll('.location');
  const pins = document.querySelectorAll('.map-pin');
  const coords = document.querySelector('.map-coords');

  locs.forEach((loc) => {
    loc.addEventListener('click', () => {
      locs.forEach((l) => l.classList.remove('active'));
      loc.classList.add('active');
      const id = loc.dataset.id;
      pins.forEach((p) => p.classList.toggle('active', p.dataset.id === id));
      if (coords) coords.textContent = loc.dataset.coords || '';
    });
  });
}

// ----- Init -----
document.addEventListener('DOMContentLoaded', () => {
  spawnParticles();
  setupSceneObserver();
  setupNavScroll();
  setupIndicatorClicks();
  setupFuelSelector();
  setupLocations();

  // Set initial scene
  document.body.dataset.scene = 'hero';
  document.querySelectorAll('.hero .reveal').forEach((el, i) => {
    setTimeout(() => el.classList.add('in'), 100 + i * 100);
  });
});
