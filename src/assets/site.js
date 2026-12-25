/* GSR FTL: load helper, quote form (opens Telegram with a ready message), copy buttons, menu. No dependencies, nothing is stored. */
{
const cfgEl = document.getElementById('cfg');
const C = cfgEl ? JSON.parse(cfgEl.textContent) : null;
const $ = id => document.getElementById(id);

/* close the mobile menu after a tap on an in-page link */
document.querySelectorAll('.mnav nav a').forEach(a => a.addEventListener('click', () => {
  const d = a.closest('details');
  if (d) d.open = false;
}));

/* copy buttons (China warehouse addresses) */
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', () => {
  const el = $(b.dataset.copy);
  if (!el || !navigator.clipboard) return;
  navigator.clipboard.writeText(el.innerText.trim()).then(() => {
    const s = b.querySelector('span');
    const old = s.textContent;
    s.textContent = '✓';
    setTimeout(() => { s.textContent = old; }, 1600);
  });
}));

if (C) {
  const T = C.t;
  const nf = new Intl.NumberFormat(C.loc, {maximumFractionDigits: 1});
  const fmt = v => new Intl.NumberFormat(C.loc, {maximumFractionDigits: 0}).format(Math.round(v / 50) * 50);
  const money = v => C.cur === 'pre' ? '$' + fmt(v) : fmt(v) + '\u00a0$';
  const mrange = (a, b) => C.cur === 'pre' ? '$' + fmt(a) + '–' + fmt(b) : fmt(a) + '–' + fmt(b) + '\u00a0$';
  const num = id => {
    const el = $(id);
    if (!el) return 0;
    const v = parseFloat(String(el.value).replace(/\s/g, '').replace(',', '.'));
    return isFinite(v) && v > 0 ? v : 0;
  };
  const set = (id, html) => { const el = $(id); if (el) el.innerHTML = html; };
  const show = (id, on) => { const el = $(id); if (el) el.hidden = !on; };

  /* load helper: which unit fits the volume and weight */
  const calc = $('calc');
  if (calc) {
    const U = C.caps;
    const P20 = C.cont.find(r => r[0] === '20GP'), P40 = C.cont.find(r => r[0] === '40HQ');
    const run = () => {
      const v = num('cv'), w = num('cw');
      const small = v > 0 && v < 10 && w < 4;
      /* truck */
      const nt = Math.max(1, Math.ceil(Math.max(v / U.truck[0], w / U.truck[1])));
      set('o-truck-t', nt + ' × ' + T.truck);
      set('o-truck-s', T.truckSub);
      set('o-truck-p', C.ftl ? T.fromFmt.replace('{}', money(nt * C.ftl)) + '<small>' + T.perAll + '</small>' : T.inQuote + '<small>' + T.quoteSub + '</small>');
      /* containers: as many 40HQ as needed, the last one may be a 20GP */
      let n40 = 0, n20 = 0;
      if (v <= U.c20[0] && w <= U.c20[1]) { n20 = 1; }
      else {
        n40 = Math.max(1, Math.ceil(Math.max(v / U.c40[0], w / U.c40[1])));
        const rv = v - (n40 - 1) * U.c40[0], rw = w - (n40 - 1) * U.c40[1];
        if (n40 > 1 && rv <= U.c20[0] && rw <= U.c20[1]) { n40 -= 1; n20 = 1; }
      }
      const parts = [];
      if (n40) parts.push(n40 + ' × 40HQ');
      if (n20) parts.push(n20 + ' × 20GP');
      set('o-cont-t', parts.join(' + '));
      set('o-cont-s', T.contSub);
      const priced = P20 && P40 && P20[1] != null && P40[1] != null;
      set('o-cont-p', priced
        ? mrange(n40 * P40[1] + n20 * P20[1], n40 * P40[2] + n20 * P20[2]) + '<small>' + T.approx + '</small>'
        : T.inQuote + '<small>' + T.quoteSub + '</small>');
      /* air: only for loads a plane makes sense for */
      const kg = w * 1000;
      show('o-air', kg >= C.aviaMin && w <= 10);
      set('o-air-t', T.air);
      set('o-air-s', T.airSub);
      set('o-air-p', '<a href="' + C.avia + '" target="_blank" rel="noopener">' + T.airLink + '</a>');
      /* small loads go to consolidated cargo on the parent site */
      show('o-lcl', small);
      set('o-lcl-t', T.lcl);
      set('o-lcl-s', T.lclSub);
      set('o-lcl-p', '<a href="' + C.lcl + '" target="_blank" rel="noopener">gsrlogistics.uz</a>');
      document.querySelectorAll('.opt').forEach(o => o.classList.remove('best'));
      if (small) $('o-lcl').classList.add('best');
      set('ctip', small ? T.tipSmall : (v > 0 || w > 0 ? T.tip : ''));
    };
    calc.addEventListener('input', run);
    run();
    const go = $('cgo');
    if (go) go.addEventListener('click', () => {
      if ($('qv') && num('cv')) $('qv').value = nf.format(num('cv'));
      if ($('qw') && num('cw')) $('qw').value = nf.format(num('cw'));
    });
  }

  /* "ask the price" links (manifest card): pick that transport in the quote form */
  document.querySelectorAll('[data-qm]').forEach(a => a.addEventListener('click', () => {
    const r = document.querySelector('input[name="qm"][value="' + a.dataset.qm + '"]');
    if (r) r.checked = true;
  }));

  /* quote form: builds a message and opens the sales manager in Telegram */
  const lead = $('lead');
  if (lead) {
    let last = '';
    lead.addEventListener('submit', e => {
      e.preventDefault();
      const val = id => ($(id) && $(id).value || '').trim();
      const phone = val('qp');
      const err = $('qerr');
      if (phone.replace(/\D/g, '').length < 7) {
        err.classList.add('on');
        $('qp').focus();
        return;
      }
      err.classList.remove('on');
      const m = lead.querySelector('input[name="qm"]:checked');
      const lines = [T.msgHead];
      const add = (label, v) => { if (v) lines.push(label + ': ' + v); };
      add(T.mMode, m ? m.nextElementSibling.textContent : '');
      add(T.mFrom, val('qo'));
      add(T.mCargo, val('qc'));
      const vol = val('qv'), wt = val('qw');
      add(T.mSize, [vol ? vol + ' m³' : '', wt ? wt + ' ' + T.tShort : ''].filter(Boolean).join(', '));
      add(T.mDate, val('qd'));
      add(T.mName, val('qn'));
      add(T.mPhone, phone);
      last = lines.join('\n');
      $('msg').textContent = last;
      const url = 'https://t.me/' + C.tg + '?text=' + encodeURIComponent(last);
      $('lgo').href = url;
      $('sent').classList.add('on');
      window.open(url, '_blank', 'noopener');
    });
    const cp = $('lcp');
    if (cp) cp.addEventListener('click', () => {
      if (!navigator.clipboard || !last) return;
      navigator.clipboard.writeText(last).then(() => {
        const old = cp.textContent;
        cp.textContent = '✓';
        setTimeout(() => { cp.textContent = old; }, 1600);
      });
    });
  }
}
}
