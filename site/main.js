const motionQuery = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
const clampUnit = value => Math.min(1, Math.max(0, value));

for (const row of document.querySelectorAll('.package')) {
  let frame;
  let pointerX;
  let pointerY;

  row.addEventListener('pointermove', event => {
    if (!motionQuery.matches || event.pointerType !== 'mouse') return;
    pointerX = event.clientX;
    pointerY = event.clientY;
    if (frame !== undefined) return;

    frame = requestAnimationFrame(() => {
      frame = undefined;
      if (!motionQuery.matches) return;
      const bounds = row.getBoundingClientRect();
      const x = clampUnit((pointerX - bounds.left) / bounds.width);
      const y = clampUnit((pointerY - bounds.top) / bounds.height);
      row.style.setProperty('--spot-x', `${x * 100}%`);
      row.style.setProperty('--spot-y', `${y * 100}%`);
      row.style.setProperty('--tilt-x', `${(0.5 - y) * 10}deg`);
      row.style.setProperty('--tilt-y', `${(x - 0.5) * 12}deg`);
    });
  });

  row.addEventListener('pointerleave', () => {
    if (frame === undefined) return;
    cancelAnimationFrame(frame);
    frame = undefined;
  });
}
