import {HebrewCalendar, Location, flags} from '@hebcal/core';
import fs from 'fs';
const loc = new Location(25.9565, -80.1392, false, 'America/New_York', 'Aventura, FL', 'US');
const events = HebrewCalendar.calendar({
  start: new Date(2027, 1, 18), end: new Date(2028, 1, 20),
  location: loc, candlelighting: true, candleLightingMins: 18, havdalahDeg: 8.5,
  sedrot: true, il: false, noMinorFast: true, noModern: true, noRoshChodesh: true, noSpecialShabbat: true,
});
const out = events.map(ev => ({
  date: ev.getDate().greg().toISOString().slice(0, 10),
  dow: ev.getDate().greg().getDay(),
  desc: ev.getDesc(),
  render: ev.render('en'),
  time: ev.eventTimeStr || null,
  flags: ev.getFlags(),
}));
fs.writeFileSync(process.argv[2] || 'times.json', JSON.stringify(out, null, 1));
for (const e of out) console.log(e.date, e.dow, e.desc, '|', e.render, e.time ?? '');
