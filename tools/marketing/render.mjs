import fs from 'fs'; import { browser } from './world.mjs';
// jobs: [{ out, w, h, html }] -> pictures (.png or .jpg), four at a time
export async function render(jobs, tmp = process.env.TMPDIR || '/tmp') {
  const b = await browser(); let i = 0; await Promise.all([0, 1, 2, 3].map(async (k) => { const p = await b.newPage(); while (i < jobs.length) { const j = jobs[i++]; const t = `${tmp}/_${process.pid}_${k}.html`; fs.writeFileSync(t, j.html); await p.setViewportSize({ width: j.w, height: j.h }); await p.goto('file://' + t); await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map((m) => m.decode().catch(() => { throw new Error('picture missing: ' + m.src); }))); }); await p.screenshot(j.out.endsWith('.jpg') ? { path: j.out, type: 'jpeg', quality: 93 } : { path: j.out, omitBackground: !!j.clear }); fs.unlinkSync(t); } })); await b.close();
}
