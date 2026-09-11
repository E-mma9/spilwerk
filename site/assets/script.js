// Spilwerk — minimal interactions
(() => {
  const PHONE_DISPLAY = '06-87433537';
  const PHONE_LINK = '+31687433537';
  const EMAIL = 'spillwerk@gmail.com';

  // ── Reveal-on-scroll ─────────────────────────────────────────────
  const els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || els.length === 0) {
    els.forEach(el => el.classList.add('is-in'));
  } else {
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      }
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.05 });
    els.forEach(el => io.observe(el));
  }

  // ── Mobiel menu ──────────────────────────────────────────────────
  const navToggle = document.querySelector('.nav-toggle');
  const siteNav = document.getElementById('site-nav');
  if (navToggle && siteNav) {
    const setNav = (open) => {
      siteNav.classList.toggle('is-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
      navToggle.setAttribute('aria-label', open ? 'Menu sluiten' : 'Menu openen');
    };
    navToggle.addEventListener('click', () => setNav(!siteNav.classList.contains('is-open')));
    siteNav.addEventListener('click', (e) => { if (e.target.tagName === 'A') setNav(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setNav(false); });
    document.addEventListener('click', (e) => {
      if (!siteNav.contains(e.target) && !navToggle.contains(e.target)) setNav(false);
    });
    // Het menu blijft in beeld bij het wisselen naar desktop-breedte
    window.addEventListener('resize', () => { if (window.innerWidth > 900) setNav(false); });
  }

  // ── Huidige pagina markeren in de nav ────────────────────────────
  const here = location.pathname.replace(/index\.html$/, '');
  document.querySelectorAll('.site-nav a').forEach(a => {
    const target = new URL(a.getAttribute('href'), location.href).pathname.replace(/index\.html$/, '');
    if (target === here) a.setAttribute('aria-current', 'page');
  });

  // ── Portret: val terug op initialen als de foto ontbreekt ────────
  document.querySelectorAll('.portrait img').forEach(img => {
    const fail = () => img.closest('.portrait').classList.add('no-photo');
    img.addEventListener('error', fail);
    if (img.complete && img.naturalWidth === 0) fail();
  });

  // ── Zwevend contact-widget ───────────────────────────────────────
  if (!document.body.hasAttribute('data-no-widget')) injectContactWidget();

  function injectContactWidget() {
    const channels = [
      { label: 'WhatsApp', sub: 'Direct chatten', external: true,
        href: `https://wa.me/${PHONE_LINK.replace(/\D/g, '')}?text=${encodeURIComponent('Hoi Emmanuel, ik kom van Spilwerk.nl — ')}` },
      { label: 'Bel direct', sub: PHONE_DISPLAY, href: `tel:${PHONE_LINK}` },
      { label: 'Mail', sub: EMAIL, href: `mailto:${EMAIL}?subject=${encodeURIComponent('Spilwerk — vraag')}` },
    ];

    const root = document.createElement('div');
    root.className = 'contact-widget';
    root.innerHTML = `
      <button type="button" class="contact-widget__toggle" aria-expanded="false" aria-controls="cw-menu" aria-label="Contact-opties openen">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
        <span class="contact-widget__label">Bel of app</span>
      </button>
      <ul class="contact-widget__menu" id="cw-menu" role="menu">
        ${channels.map(c => `
          <li role="none">
            <a role="menuitem" class="contact-widget__item" href="${c.href}"${c.external ? ' target="_blank" rel="noopener"' : ''}>
              <span class="contact-widget__item-label">${c.label}</span>
              <span class="contact-widget__item-sub">${c.sub}</span>
            </a>
          </li>
        `).join('')}
      </ul>
    `;
    document.body.appendChild(root);

    const toggle = root.querySelector('.contact-widget__toggle');
    const open = (state) => {
      const isOpen = state ?? !root.classList.contains('is-open');
      root.classList.toggle('is-open', isOpen);
      toggle.setAttribute('aria-expanded', String(isOpen));
    };
    toggle.addEventListener('click', () => open());
    document.addEventListener('click', (e) => { if (!root.contains(e.target)) open(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') open(false); });
  }
})();
