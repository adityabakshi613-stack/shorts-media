// YouTube Studio scheduler for the Gaming Sane 100-shorts plan. Loaded into a Studio tab with fetch+eval.
window.GS = window.GS || {};
Object.assign(GS, {
SHA: '757ef4cff23465164188133b6936948c1010efbb',
sleep: ms => new Promise(r => setTimeout(r, ms)),
norm: s => (s || '').replace(/\s+/g, ' ').trim(),
vis: e => !!e && e.getBoundingClientRect().height > 0,
});
GS.waitFor = async (fn, max = 30000) => { const t0 = Date.now(); while (Date.now() - t0 < max) { let v; try { v = fn() } catch (e) {} if (v) return v; await GS.sleep(400); } return null; };
GS.setField = (el, text) => { el.focus(); const s = getSelection(), r = document.createRange(); r.selectNodeContents(el); s.removeAllRanges(); s.addRange(r); document.execCommand('insertText', false, text); };
GS.fmt = (date, time) => { const [y, m, d] = date.split('-').map(Number); let [h, mi] = time.split(':').map(Number); mi = Math.round(mi / 15) * 15; if (mi == 60) { mi = 0; h += 1; } const ap = h >= 12 ? 'PM' : 'AM'; const h12 = ((h + 11) % 12) + 1; return { ds: ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m - 1] + ' ' + d + ', ' + y, ts: `${h12}:${String(mi).padStart(2, '0')} ${ap}` }; };
GS.timeItems = () => [...document.querySelectorAll('tp-yt-paper-item')].filter(e => /^\d+:\d\d [AP]M$/.test(GS.norm(e.innerText)));
GS.timeVal = () => GS.norm(([...document.querySelectorAll('#time-of-day-container input')].find(GS.vis) || {}).value);
GS.shownDate = () => { const p = [...document.querySelectorAll('ytcp-datetime-picker')].find(GS.vis); return p ? GS.norm(p.innerText.split('\n')[0]) : ''; };
GS.pickTime = async ts => { const ti = [...document.querySelectorAll('#time-of-day-container input')].find(GS.vis); if (!ti) return ''; for (let k = 0; k < 3 && !GS.timeItems().some(GS.vis); k++) { ti.click(); await GS.sleep(900); } const it = GS.timeItems().find(e => GS.norm(e.innerText) === ts); if (it) { it.click(); await GS.sleep(700); } return GS.timeVal(); };
GS.pickDate = async ds => { const [mon, day, yr] = ds.replace(',', '').split(' ');
  for (let k = 0; k < 6 && GS.shownDate() !== ds; k++) { let cal = [...document.querySelectorAll('ytcp-scrollable-calendar')].find(GS.vis);
    if (!cal) { const t = [...document.querySelectorAll('#datepicker-trigger')].find(GS.vis); if (t) t.click(); cal = await GS.waitFor(() => [...document.querySelectorAll('ytcp-scrollable-calendar')].find(GS.vis), 5000); }
    if (!cal) continue; await GS.sleep(700);
    const box = [...cal.querySelectorAll('[aria-label]')].find(e => e.getAttribute('aria-label') === `${mon} ${yr}`);
    const sp = box && [...box.querySelectorAll('span.calendar-day')].find(e => GS.norm(e.innerText) === day);
    if (sp) { sp.scrollIntoView({ block: 'center' }); await GS.sleep(400); sp.click(); await GS.sleep(1000); } else { document.body.click(); await GS.sleep(1000); } }
  return GS.shownDate(); };
GS.dlgs = () => [...document.querySelectorAll('tp-yt-paper-dialog, ytcp-dialog')].filter(GS.vis);
GS.closeScheduled = async () => { const d = GS.dlgs().find(x => /^Video (scheduled|published)/.test(GS.norm(x.innerText))); if (!d) return false;
  const c = [...d.querySelectorAll('ytcp-button, ytcp-icon-button, button')].find(b => GS.vis(b) && /close/i.test((b.id || '') + ' ' + (b.getAttribute('aria-label') || '') + ' ' + GS.norm(b.innerText))); if (c) c.click(); await GS.sleep(1500); return true; };
GS.dismiss = async () => { const bs = [...document.querySelectorAll('ytcp-button#primary-action-button')].filter(x => GS.vis(x) && /^got it$/i.test(GS.norm(x.innerText))); for (const b of bs) { b.click(); await GS.sleep(1000); } return bs.length; };
GS.finish = async () => { for (let k = 0; k < 40; k++) {
  if (await GS.closeScheduled()) return true;
  if (await GS.dismiss()) { await GS.sleep(1500); continue; }
  const only = GS.dlgs().length <= 1; const done = [...document.querySelectorAll('#done-button')].find(x => GS.vis(x) && !x.hasAttribute('disabled'));
  if (done && only) { done.click(); await GS.sleep(3000); continue; }
  if (!done && !GS.dlgs().length) return true;
  await GS.sleep(1500); } return false; };
GS.openUpload = async () => { const q = () => [...document.querySelectorAll('ytcp-uploads-dialog input[type=file], input[type=file]')][0]; if (q() && GS.dlgs().some(d => /Upload videos/.test(GS.norm(d.innerText)))) return q();
  if (!GS.vis(document.querySelector('#text-item-0'))) { const btn = [...document.querySelectorAll('ytcp-button')].find(b => /^create$/i.test(GS.norm(b.innerText))); if (btn) { btn.click(); await GS.sleep(1000); } }
  const u = document.querySelector('#text-item-0'); if (u) { u.click(); await GS.sleep(1500); } return await GS.waitFor(q, 15000); };
GS.closeUpload = async () => { for (let k = 0; k < 4 && GS.dlgs().length; k++) { await GS.dismiss(); await GS.closeScheduled(); const x = [...document.querySelectorAll('ytcp-button#close-button, #close-button, #ytcp-uploads-dialog-close-button, ytcp-icon-button#close-icon-button')].find(GS.vis); if (x) x.click(); await GS.sleep(1500); const c = [...document.querySelectorAll('ytcp-button, button')].find(b => GS.vis(b) && /^(close|discard|leave)$/i.test(GS.norm(b.innerText))); if (c) c.click(); await GS.sleep(1500); } };
GS.done = () => JSON.parse(localStorage.GS_done || '[]');
GS.markDone = f => { const d = GS.done(); if (!d.includes(f)) d.push(f); localStorage.GS_done = JSON.stringify(d); };
GS.log = GS.log || [];
GS.uploadOne = async it => { const L = m => { GS.log.push(it.file + ': ' + m); localStorage.GS_log = JSON.stringify(GS.log.slice(-150)); };
  await GS.dismiss(); const inp = await GS.openUpload(); if (!inp) { L('no input'); return 'noinput'; }
  const blob = await fetch(`https://raw.githubusercontent.com/adityabakshi613-stack/shorts-media/${GS.SHA}/${it.file}`).then(r => r.blob());
  const dt = new DataTransfer(); dt.items.add(new File([blob], it.file, { type: 'video/mp4' })); inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true }));
  const b = await GS.waitFor(() => { if (/daily upload limit/i.test(document.body.innerText)) return 'LIMIT'; const x = [...document.querySelectorAll('#textbox')].filter(e => e.isContentEditable && GS.vis(e)); return x.length >= 2 ? x : null; }, 90000);
  if (b === 'LIMIT') { L('LIMIT'); return 'limit'; } if (!b) { L('no details'); return 'nodetails'; }
  await GS.sleep(1500);
  for (let k = 0; k < 3; k++) { if (!GS.norm(b[0].innerText).startsWith(GS.norm(it.yt_title).slice(0, 20))) GS.setField(b[0], it.yt_title); await GS.sleep(400); document.body.click();
    if (!GS.norm(b[1].innerText).startsWith(GS.norm(it.yt_desc).slice(0, 20))) GS.setField(b[1], it.yt_desc); await GS.sleep(600); document.body.click(); }
  const descOK = GS.norm(b[1].innerText).startsWith(GS.norm(it.yt_desc).slice(0, 20));
  const kids = await GS.waitFor(() => [...document.querySelectorAll('tp-yt-paper-radio-button')].find(e => GS.vis(e) && /not made for kids/i.test(e.textContent))); if (kids) kids.click();
  for (let i = 0; i < 3; i++) { const n = await GS.waitFor(() => [...document.querySelectorAll('#next-button')].find(x => GS.vis(x) && !x.hasAttribute('disabled')), 20000); if (n) { n.click(); await GS.sleep(1800); } }
  const exp = await GS.waitFor(() => [...document.querySelectorAll('#second-container-expand-button')].find(GS.vis)); if (exp) { exp.click(); await GS.sleep(2500); }
  const f = GS.fmt(it.date, it.time);
  for (let q = 0; q < 3 && (GS.shownDate() !== f.ds || GS.timeVal() !== f.ts); q++) { await GS.pickDate(f.ds); await GS.pickTime(f.ts); }
  if (GS.shownDate() !== f.ds || GS.timeVal() !== f.ts) { L(`MISMATCH ${GS.shownDate()} ${GS.timeVal()}`); return 'mismatch'; }
  const ok = await GS.finish(); L(`${ok ? 'scheduled' : 'FINISH-FAIL'} ${f.ds} ${f.ts}${descOK ? '' : ' (desc?)'}`); if (ok) GS.markDone(it.file); return ok ? 'ok' : 'finishfail'; };
GS.run = async (start, end) => { const tok = GS.tok = Math.random(); GS.running = true; GS.stopped = null;
  for (let i = start; i < end && GS.tok === tok; i++) { const it = GS.sched[i]; if (GS.done().includes(it.file)) continue; localStorage.GS_idx = i; let r;
    try { r = await GS.uploadOne(it); } catch (e) { r = 'err ' + e; GS.log.push(it.file + ': ' + r); }
    if (r === 'limit') { GS.stopped = i + ':limit'; break; }
    if (r !== 'ok') { GS.fails = (GS.fails || 0) + 1; if (GS.fails > 6) { GS.stopped = i + ':' + r; break; } await GS.closeUpload(); }
    await GS.sleep(3000); }
  GS.running = false; localStorage.GS_stop = GS.stopped || 'done'; };
