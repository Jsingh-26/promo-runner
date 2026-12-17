#!/usr/bin/env node
// Promo credit ledger. Usage:
//   node scripts/ledger.js status            -> grant, spent since as_of, left
//   node scripts/ledger.js guard <budget>    -> prints the cap to use, exits 1 if the credit is used up
//   node scripts/ledger.js add <label> <model> <summary.json>
//   node scripts/ledger.js set-left <usd>    -> new figure from the Console page; counts spend from now
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const creditPath = path.join(root, 'credit.json');
const ledgerPath = path.join(root, 'ledger.csv');
const credit = JSON.parse(fs.readFileSync(creditPath, 'utf8'));

function rows() {
  if (!fs.existsSync(ledgerPath)) return [];
  return fs.readFileSync(ledgerPath, 'utf8').trim().split('\n').slice(1).filter(Boolean).map(l => {
    const [time, label, model, cost, is_error, turns] = l.split(',');
    return { time, label, model, cost: Number(cost) || 0, is_error, turns };
  });
}
function spentSince() {
  const t0 = Date.parse(credit.as_of);
  return rows().filter(r => Date.parse(r.time) >= t0).reduce((s, r) => s + r.cost, 0);
}
const fmt = n => n.toFixed(2);
const [cmd, ...args] = process.argv.slice(2);

if (cmd === 'status') {
  const spent = spentSince();
  const left = credit.grant_usd - spent;
  const runs = rows().filter(r => Date.parse(r.time) >= Date.parse(credit.as_of));
  console.log(`Promo credit: $${fmt(credit.grant_usd)} as of ${credit.as_of}; spent since $${fmt(spent)} in ${runs.length} runs; left about $${fmt(left)}`);
  for (const r of runs.slice(-10)) console.log(`  ${r.time}  ${r.label}  ${r.model}  $${fmt(r.cost)}${r.is_error === 'true' ? '  (error)' : ''}`);
} else if (cmd === 'guard') {
  const budget = Number(args[0]);
  const left = credit.grant_usd - spentSince();
  if (!(budget > 0)) { console.error('Bad budget'); process.exit(1); }
  if (left < credit.min_left_usd) { console.error(`Promo credit used up (about $${fmt(left)} left). Stopping.`); process.exit(1); }
  console.log(fmt(Math.min(budget, left - 0.05)));
} else if (cmd === 'add') {
  const [label, model, summaryPath] = args;
  let s = {};
  try { s = JSON.parse(fs.readFileSync(summaryPath, 'utf8')); } catch {}
  const line = [new Date().toISOString(), label, model, fmt(Number(s.cost_usd) || 0), String(!!s.is_error), s.num_turns ?? ''].join(',');
  fs.appendFileSync(ledgerPath, line + '\n');
} else if (cmd === 'set-left') {
  const usd = Number(args[0]);
  if (!(usd >= 0)) { console.error('Bad amount'); process.exit(1); }
  credit.grant_usd = usd; credit.as_of = new Date().toISOString();
  fs.writeFileSync(creditPath, JSON.stringify(credit, null, 2) + '\n');
  console.log(`Set: $${fmt(usd)} left as of ${credit.as_of}`);
} else {
  console.error('Commands: status | guard <budget> | add <label> <model> <summary.json> | set-left <usd>');
  process.exit(1);
}
