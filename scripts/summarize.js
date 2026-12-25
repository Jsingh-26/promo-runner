#!/usr/bin/env node
// Reads Claude Code's --output-format json result, writes summary.json, prints RESULT.md text.
const fs = require('fs');
const [outPath, summaryPath, label, model] = process.argv.slice(2);
const raw = fs.existsSync(outPath) ? fs.readFileSync(outPath, 'utf8') : '';
const start = raw.indexOf('{');
let j = {};
try { j = JSON.parse(raw.slice(start)); } catch { j = { is_error: true, result: raw.slice(0, 4000) || 'No output' }; }
const summary = {
  label, model,
  effort: process.env.EFFORT || null,
  cost_usd: j.total_cost_usd ?? 0,
  is_error: !!j.is_error,
  subtype: j.subtype ?? null,
  num_turns: j.num_turns ?? null,
  duration_ms: j.duration_ms ?? null,
  duration_api_ms: j.duration_api_ms ?? null,
  usage: j.usage ? {
    input: j.usage.input_tokens, output: j.usage.output_tokens,
    thinking: j.usage.output_tokens_details?.thinking_tokens ?? null,
    cache_write: j.usage.cache_creation_input_tokens, cache_read: j.usage.cache_read_input_tokens,
  } : null,
  model_usage: j.modelUsage ?? null,
  session_id: j.session_id ?? null,
  permission_denials: (j.permission_denials || []).length,
};
fs.writeFileSync(summaryPath, JSON.stringify(summary, null, 2) + '\n');
console.log(`# ${label}\n\nModel: ${model}. Cost: $${Number(summary.cost_usd).toFixed(2)}. Turns: ${summary.num_turns}. Error: ${summary.is_error}${summary.subtype ? ` (${summary.subtype})` : ''}.\n`);
console.log(String(j.result ?? '').trim());
