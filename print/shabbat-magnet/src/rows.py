"""Build the magnet table rows (chronological) from hebcal output."""
import json, datetime as dt, sys
ev = json.load(open(sys.argv[1]))

def t12(s):
    h, m = map(int, s.split(':')); return f"{(h-1)%12+1}:{m:02d}"

by = {}
for e in ev:
    by.setdefault(e['date'], []).append(e)

def get(date, desc):
    for e in by.get(date, []):
        if e['desc'] == desc: return e
    return None

def D(s): return dt.date.fromisoformat(s)
def fmt(d): return d.strftime('%b ') + str(d.day)

rows = []
# weekly rows: every Friday from 2027-02-19 to 2028-02-18
d = D('2027-02-19')
labels = {  # Saturdays without a parasha
    '2027-04-24': 'Shabbat Pesach', '2027-06-12': 'Shavuot II',
    '2027-10-02': 'Erev Rosh Hashanah', '2027-10-16': 'Erev Sukkot', '2027-10-23': 'Erev Shemini Atzeret',
}
existing_flame_fri = {'2027-04-23', '2027-06-11'}  # Friday is Yom Tov: light from an existing flame
while d <= D('2028-02-18'):
    f, s = d.isoformat(), (d + dt.timedelta(days=1)).isoformat()
    c = get(f, 'Candle lighting'); h = get(s, 'Havdalah')
    par = next((e['desc'].replace('Parashat ', '') for e in by.get(s, []) if e['desc'].startswith('Parashat')), None)
    name = par or labels.get(s, '')
    if f in labels.values(): pass
    if f == '2027-10-01': name = 'Erev Rosh Hashanah'
    if f == '2027-10-15': name = 'Erev Sukkot'
    if f == '2027-10-22': name = 'Erev Shemini Atzeret'
    if s == '2027-04-24': name = 'Shabbat Pesach'
    if s == '2027-06-12': name = 'Shavuot'
    note = ''
    if f == '2027-12-24': note = 'Chanukah'
    rows.append(dict(kind='shabbat', date=fmt(d), name=name, note=note,
                     candles=t12(c['time']) + ('*' if f in existing_flame_fri else ''),
                     havdalah=t12(h['time']) if h else '—'))
    d += dt.timedelta(days=7)

# holiday rows (candle lighting on a day other than Friday)
H = [
    ('2027-04-21', 'Erev Pesach', 'Wed', None, None),
    ('2027-04-22', 'Pesach · 2nd night', 'Thu', '*', None),
    ('2027-04-27', 'Pesach · 7th day', 'Tue', None, None),
    ('2027-04-28', 'Pesach · 8th day', 'Wed', '*', '2027-04-29'),
    ('2027-06-10', 'Erev Shavuot', 'Thu', None, None),
    ('2027-10-02', 'Rosh Hashanah II', 'Sat', '*', '2027-10-03'),
    ('2027-10-10', 'Yom Kippur', 'Sun', None, '2027-10-11'),
    ('2027-10-16', 'Sukkot II', 'Sat', '*', '2027-10-17'),
    ('2027-10-23', 'Simchat Torah', 'Sat', '*', '2027-10-24'),
]
for date, name, dow, star, end in H:
    c = get(date, 'Candle lighting')
    h = get(end, 'Havdalah') if end else None
    rows.append(dict(kind='holiday', date=fmt(D(date)), dow=dow, name=name, note='',
                     candles=t12(c['time']) + (star or ''), havdalah=t12(h['time']) if h else '—',
                     _iso=date))
# sort chronologically
def iso(r):
    if '_iso' in r: return r['_iso']
    return dt.datetime.strptime(r['date'] + (' 2028' if r['date'].startswith(('Jan', 'Feb')) and rows.index(r) > 30 else ' 2027'), '%b %d %Y').date().isoformat()
for r in rows:
    r['_iso'] = r.get('_iso') or iso(r)
rows.sort(key=lambda r: (r['_iso'], r['kind'] != 'shabbat'))
json.dump(rows, open(sys.argv[2], 'w'), indent=1)
for r in rows: print(r['_iso'], r['kind'][0], r['date'], r.get('dow', ''), r['name'], r['note'], r['candles'], r['havdalah'])
print(len(rows))
