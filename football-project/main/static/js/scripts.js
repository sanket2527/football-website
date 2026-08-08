document.addEventListener('DOMContentLoaded', () => {

  // ---- Mobile nav toggle ----
  const toggle  = document.querySelector('.nav-toggle');
  const navMenu = document.getElementById('nav-menu');
  if (toggle && navMenu) {
    toggle.addEventListener('click', () => navMenu.classList.toggle('open'));
    document.addEventListener('click', (e) => {
      if (!toggle.contains(e.target) && !navMenu.contains(e.target)) {
        navMenu.classList.remove('open');
      }
    });
  }

  // ---- Active nav link highlight ----
  const path = window.location.pathname;
  document.querySelectorAll('nav ul li a').forEach(link => {
    const href = link.getAttribute('href');
    if (href === path || (href !== '/' && path.startsWith(href))) {
      link.classList.add('active');
    }
  });

  // ---- Clickable table rows (data-href) ----
  document.querySelectorAll('tr.clickable-row[data-href]').forEach(row => {
    row.addEventListener('click', (e) => {
      // Don't navigate if user clicked an actual <a> inside the row
      if (e.target.closest('a')) return;
      window.location.href = row.dataset.href;
    });
  });

  // ---- Scroll-reveal animation ----
  if ('IntersectionObserver' in window) {
    const targets = document.querySelectorAll(
      '.card, .match-card, .news-card, .news-list-item, .scorer-row, .detail-list-row, tbody tr'
    );
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = '1';
          entry.target.style.transform = 'translateY(0)';
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.07 });

    targets.forEach((el, i) => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(12px)';
      el.style.transition = `opacity 0.4s ease ${i * 0.035}s, transform 0.4s ease ${i * 0.035}s`;
      observer.observe(el);
    });
  }

});
