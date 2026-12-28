// Bloque la mise en ligne si une donnée privée se retrouve dans le site construit.
// Les termes propres à une personne ou à un client vont dans .private-terms (un par ligne, jamais publié).
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
const banned = [[/(\+33|\b0033)[\s().]*\d|\b0[1-79]([\s.-]?\d{2}){4}\b/, 'numéro de téléphone']];
if (existsSync('.private-terms')) {
  readFileSync('.private-terms', 'utf8').split('\n').map((t) => t.trim()).filter(Boolean)
    .forEach((t, i) => banned.push([new RegExp(t, 'i'), `terme privé, ligne ${i + 1}`]));
}
const files = (d) => readdirSync(d).flatMap((f) => {
  const p = join(d, f);
  return statSync(p).isDirectory() ? files(p) : [p];
});
let bad = 0;
for (const f of files('dist').filter((f) => /\.(html|js|json|txt|xml|svg)$/.test(f))) {
  const t = readFileSync(f, 'utf8');
  for (const [re, why] of banned) if (re.test(t)) { console.error(`${f}: ${why}`); bad++; }
}
if (bad) process.exit(1);
console.log(`Aucune donnée privée dans dist/ (${banned.length} règles).`);
