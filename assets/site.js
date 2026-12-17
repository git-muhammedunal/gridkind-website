// Gridkind sitesi: levhaların belirmesi ve ana sayfadaki üç basamaklı ipucu demosu.
(function () {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- belirme ----------
  const rises = document.querySelectorAll('.rise');
  if (reduce || !('IntersectionObserver' in window)) {
    rises.forEach((el) => el.classList.add('in'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    rises.forEach((el) => io.observe(el));
  }

  // ---------- ipucu demosu ----------
  const root = document.querySelector('[data-demo]');
  if (!root) return;
  const data = JSON.parse(root.dataset.demo);
  const cells = Array.from(root.querySelectorAll('.c'));
  const cellAt = (i) => cells.find((c) => Number(c.dataset.i) === i);
  const box = root.querySelector(`.box[data-box="${data.box}"]`);
  const target = cellAt(data.cell);
  const sameDigit = cells.filter((c) => Number(c.dataset.d) === data.digit);
  const stepItems = Array.from(root.querySelectorAll('.steps li'));
  const say = root.querySelector('.say');
  const btn = root.querySelector('.hint-btn');
  const btnLabel = btn.querySelector('span');
  const STEP_MS = 3600, END_MS = 4200;
  let step = 0, timer = null, auto = !reduce, visible = false;

  function speak(text) {
    say.textContent = text;
    say.classList.remove('fresh');
    void say.offsetWidth;
    say.classList.add('fresh');
  }

  function render() {
    box.classList.toggle('focus', step >= 1);
    target.classList.toggle('sel', step >= 2);
    target.classList.toggle('ring', step === 2);
    sameDigit.forEach((c) => c.classList.toggle('same', step === 2));
    target.querySelector('b').textContent = step >= 3 ? String(data.digit) : '';
    target.classList.toggle('placed', step >= 3);
    if (step >= 3 && !reduce) {
      // Birim parıltısı (oyun §6.6): hedefe uzaklığa göre dalga
      const tr = Math.floor(data.cell / 9), tc = data.cell % 9;
      box.querySelectorAll('.c').forEach((c) => {
        const i = Number(c.dataset.i);
        const d = Math.max(Math.abs(Math.floor(i / 9) - tr), Math.abs((i % 9) - tc));
        c.style.setProperty('--delay', (d * 0.045 + 0.15) + 's');
        c.classList.remove('spark'); void c.offsetWidth; c.classList.add('spark');
      });
    } else {
      box.querySelectorAll('.c').forEach((c) => c.classList.remove('spark'));
    }
    stepItems.forEach((li, n) => li.classList.toggle('on', n < step));
    speak(step === 0 ? data.idle : data.lines[step - 1]);
    btnLabel.textContent = step === 3 ? data.again : data.hint;
  }

  function advance() { step = step === 3 ? 0 : step + 1; render(); }

  function schedule() {
    clearTimeout(timer);
    if (!auto || !visible || document.hidden) return;
    timer = setTimeout(() => { advance(); schedule(); }, step === 3 ? END_MS : STEP_MS);
  }

  btn.addEventListener('click', () => { auto = false; clearTimeout(timer); advance(); });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      visible = entries[0].isIntersecting;
      visible ? schedule() : clearTimeout(timer);
    }, { threshold: 0.5 }).observe(root);
  }
  document.addEventListener('visibilitychange', schedule);
  render();
})();
