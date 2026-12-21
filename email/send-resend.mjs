#!/usr/bin/env node
// Send email/tickets-on-sale.html through Resend.
//
//   RESEND_API_KEY=re_... node email/send-resend.mjs test --from "Hebraica <hebraica@marjcc.org>" --to you@example.com
//   RESEND_API_KEY=re_... node email/send-resend.mjs broadcast --from "..." --audience <audience_id>          (creates a draft only)
//   RESEND_API_KEY=re_... node email/send-resend.mjs broadcast --from "..." --audience <audience_id> --send   (creates and sends)
//
// Optional: --subject "...", --reply-to addr
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const [mode, ...rest] = process.argv.slice(2);
const opt = {};
for (let i = 0; i < rest.length; i++) {
  const k = rest[i].replace(/^--/, '');
  const v = rest[i + 1] && !rest[i + 1].startsWith('--') ? rest[++i] : true;
  opt[k] = v;
}

const key = process.env.RESEND_API_KEY || 're_proxy';
const subject = opt.subject || 'Tickets are on sale · 9th Annual Challah Bake ✨';
let html = readFileSync(join(here, 'tickets-on-sale.html'), 'utf8');

async function api(path, body) {
  const r = await fetch('https://api.resend.com' + path, {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { console.error(r.status, j); process.exit(1); }
  return j;
}

if (!opt.from || !['test', 'broadcast'].includes(mode)) {
  console.error('usage: send-resend.mjs test|broadcast --from "Name <addr>" (--to addr | --audience id [--send])');
  process.exit(1);
}

if (mode === 'test') {
  if (!opt.to) { console.error('--to is required'); process.exit(1); }
  html = html.replaceAll('{{{RESEND_UNSUBSCRIBE_URL}}}', '#');
  const body = { from: opt.from, to: String(opt.to).split(','), subject: '[TEST] ' + subject, html };
  if (opt['reply-to']) body.reply_to = opt['reply-to'];
  const j = await api('/emails', body);
  console.log('test sent:', j.id);
} else {
  if (!opt.audience) { console.error('--audience is required'); process.exit(1); }
  const body = { audience_id: opt.audience, from: opt.from, subject, html, name: '9th Challah Bake · Tickets on sale' };
  if (opt['reply-to']) body.reply_to = opt['reply-to'];
  const b = await api('/broadcasts', body);
  console.log('broadcast draft created:', b.id);
  if (opt.send === true) {
    const s = await api('/broadcasts/' + b.id + '/send', {});
    console.log('broadcast sent:', s.id || b.id);
  } else {
    console.log('not sent. Review it in Resend > Broadcasts, or rerun with --send.');
  }
}
