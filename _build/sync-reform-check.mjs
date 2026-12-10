// Holt die Check-Punkte aus dem Reform-Check-Generator (~/SMBL_Video/akquise/reform-check/index.html)
// und schreibt sie nach _build/reform-check-data.json. Danach `python3 _build/build.py`.
// Einzige Quelle der 20 Punkte, Verbesserungen und Reel-Ideen bleibt der Generator.
import { readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import vm from 'node:vm';
const src = process.argv[2] || `${homedir()}/SMBL_Video/akquise/reform-check/index.html`;
const html = readFileSync(src, 'utf8');
const m = html.match(/var AREAS=([\s\S]*?);\s*var \$=/);
if (!m) { console.error('AREAS/PRIO/IDEAS im Generator nicht gefunden:', src); process.exit(1); }
const ctx = {};
vm.runInNewContext('var AREAS=' + m[1] + ';this.out={AREAS:AREAS,PRIO:PRIO,IDEAS:IDEAS};', ctx);
const { AREAS, PRIO, IDEAS } = ctx.out;
const data = {
  quelle: '~/SMBL_Video/akquise/reform-check/index.html',
  stand: new Date().toISOString().slice(0, 10),
  areas: AREAS.map(a => ({ k: a.k, n: a.n, items: a.items.map(([check, fix, text]) => ({ check, fix, text })) })),
  prio: PRIO,
  ideas: IDEAS.map(([t, p]) => ({ t, p })),
};
writeFileSync(new URL('./reform-check-data.json', import.meta.url), JSON.stringify(data, null, 1) + '\n');
console.log('ok', data.areas.length, 'Bereiche,', data.areas.reduce((s, a) => s + a.items.length, 0), 'Punkte');
