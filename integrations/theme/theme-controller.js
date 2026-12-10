/* Optional web reference adapter. Load before first paint; use an authorized CSP nonce or external blocking script. */
(function () {
  'use strict';
  const key = 'app-theme-preference';
  const root = document.documentElement;
  const media = window.matchMedia('(prefers-color-scheme: dark)');
  const valid = value => value === 'light' || value === 'dark' || value === 'system';
  let preference = 'system';
  try { const saved = window.localStorage.getItem(key); if (valid(saved)) preference = saved; } catch (_) { /* storage unavailable */ }
  function apply() {
    root.dataset.theme = preference;
    root.dataset.resolvedTheme = preference === 'system' ? (media.matches ? 'dark' : 'light') : preference;
    window.dispatchEvent(new CustomEvent('app-theme-change', {detail: {preference: preference, resolved: root.dataset.resolvedTheme}}));
  }
  window.appTheme = Object.freeze({
    getPreference: () => preference,
    getResolved: () => root.dataset.resolvedTheme,
    setPreference: next => {
      if (!valid(next)) throw new TypeError('Expected light, dark or system');
      preference = next;
      try { window.localStorage.setItem(key, next); } catch (_) { /* still apply in memory */ }
      apply();
    }
  });
  media.addEventListener('change', () => { if (preference === 'system') apply(); });
  window.addEventListener('storage', event => { if (event.key === key || event.key === null) { preference = valid(event.newValue) ? event.newValue : 'system'; apply(); } });
  apply();
})();
