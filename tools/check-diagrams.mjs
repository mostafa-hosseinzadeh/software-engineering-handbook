// Parse every Mermaid diagram in docs/ with Mermaid itself. Usage: node tools/check-diagrams.mjs docs
// Needs: npm install --no-save mermaid jsdom
import { JSDOM } from 'jsdom';
import fs from 'fs'; import path from 'path';
const dom = new JSDOM('<!doctype html><html><body></body></html>');
globalThis.window = dom.window; globalThis.document = dom.window.document;
globalThis.DOMParser = dom.window.DOMParser; globalThis.Element = dom.window.Element;
const mermaid = (await import('mermaid')).default;
mermaid.initialize({ startOnLoad: false });
const root = process.argv[2]; let bad = 0, n = 0;
function walk(d){ for (const f of fs.readdirSync(d,{withFileTypes:true})) { const p=path.join(d,f.name); if (f.isDirectory()) walk(p); else if (p.endsWith('.md')) files.push(p);} }
const files=[]; walk(root);
for (const f of files) {
  const t = fs.readFileSync(f,'utf8'); const re=/```mermaid\n([\s\S]*?)```/g; let m;
  while ((m = re.exec(t))) { n++; try { await mermaid.parse(m[1]); } catch (e) { bad++; console.log(f, String(e.message||e).split('\n').slice(0,3).join(' | ')); } }
}
console.log(`${n} diagrams, ${bad} errors`);
process.exit(bad ? 1 : 0);
