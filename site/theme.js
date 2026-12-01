(() => {
  const root = document.documentElement;
  const systemAppearance = matchMedia('(prefers-color-scheme: dark)');
  const key = 'alickx.appearance';
  let preference;

  try {
    const saved = localStorage.getItem(key);
    if (saved === 'light' || saved === 'dark') preference = saved;
  } catch {
    // The current page can still switch when browser storage is unavailable.
  }

  const apply = () => {
    root.dataset.appearance = preference ?? (systemAppearance.matches ? 'dark' : 'light');
  };
  apply(); // Resolve the saved or system appearance before rendering.

  document.addEventListener('DOMContentLoaded', () => {
    const toggle = document.querySelector('.appearance-toggle');
    const themeColor = document.querySelector('meta[name="theme-color"]');
    const sync = () => {
      apply();
      const isDark = root.dataset.appearance === 'dark';
      toggle.setAttribute('aria-pressed', String(isDark));
      toggle.title = isDark ? '切换到浅色模式' : '切换到深色模式';
      themeColor.content = getComputedStyle(root).getPropertyValue('--canvas').trim();
    };

    sync();
    toggle.hidden = false;
    toggle.addEventListener('click', () => {
      preference = root.dataset.appearance === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, preference); } catch { /* Use this page's preference. */ }
      sync();
    });
    systemAppearance.addEventListener('change', () => {
      if (!preference) sync();
    });
  });
})();
