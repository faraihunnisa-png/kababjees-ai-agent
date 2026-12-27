# 5. Business logic (exact values, no AI)
import csv, fcntl, os, re, uuid
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from app import config as C

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / 'database'
MENU_CSV = ROOT / 'knowledge_base' / 'menu.csv'
FIELDS = {
 'orders': 'order_id,name,email,address,items,quantity,total,status,created_at',
 'reservations': 'reservation_id,name,email,date,start_time,party_size,table_no,status',
 'complaints': 'complaint_id,order_id,description,status,created_at'}

def build_menu():
    if MENU_CSV.exists(): return          # keeps your manual corrections
    MENU_CSV.parent.mkdir(exist_ok=True)
    with open(MENU_CSV, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['item', 'category', 'price'])
        for line in C.MENU.strip().splitlines():
            category, entries = line.split(': ', 1)
            for entry in entries.split('; '):
                name, price = entry.split('=')
                if '@' in price:
                    prices, sizes = price.split('@')
                    for p, s in zip(prices.split('/'), sizes.split('/')):
                        w.writerow([f'{name} ({s})', category, p])
                else: w.writerow([name, category, price])

def menu():
    build_menu()
    with open(MENU_CSV) as f:
        return {r['item'].lower(): r for r in csv.DictReader(f)}

def search_menu(query):
    words = query.lower().split()
    hits = [r for r in menu().values()
            if all(w in f"{r['item']} {r['category']}".lower() for w in words)]
    return hits[:40]

def read(table):
    path = DB / f'{table}.csv'
    if not path.exists(): return []
    with open(path) as f: return list(csv.DictReader(f))

def _write(table, rows):
    with open(DB / f'{table}.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, FIELDS[table].split(','))
        w.writeheader(); w.writerows(rows)

class _Lock:
    def __enter__(self):
        DB.mkdir(exist_ok=True); self.f = open(DB / '.lock', 'w')
        fcntl.flock(self.f, fcntl.LOCK_EX)
    def __exit__(self, *a): self.f.close()

def new_id(prefix): return f'{prefix}-{uuid.uuid4().hex[:6].upper()}'
def now(): return datetime.now(ZoneInfo('Asia/Karachi')).replace(tzinfo=None)

def check_contact(name, email):
    if not name.strip(): raise ValueError('Name is required.')
    if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[A-Za-z]{2,}', email):
        raise ValueError('Invalid email address.')

def quote(items, address):
    """items: list of (exact item name, quantity)"""
    if not items: raise ValueError('The order is empty.')
    if not any(re.search(rf'\b{a}\b', address.lower()) for a in C.DELIVERY_AREAS):
        raise ValueError('We only deliver in DHA and Clifton (demo policy).')
    m, lines = menu(), []
    for name, qty in items:
        row = m.get(name.strip().lower())
        if not row: raise ValueError(f'Not on the menu: {name}')
        if not 1 <= qty <= 20: raise ValueError('Quantity must be 1 to 20.')
        lines.append((row['item'], qty, qty * int(row['price'])))
    subtotal = sum(l[2] for l in lines)
    tax = round(subtotal * C.SST)
    return {'lines': lines, 'subtotal': subtotal, 'sst': tax,
            'delivery': C.DELIVERY_FEE, 'total': subtotal + tax + C.DELIVERY_FEE}

def place_order(name, email, address, items):
    check_contact(name, email); q = quote(items, address)
    row = dict(order_id=new_id('ORD'), name=name, email=email.lower(), address=address,
        items='; '.join(l[0] for l in q['lines']),
        quantity='; '.join(str(l[1]) for l in q['lines']),
        total=q['total'], status='Confirmed', created_at=now().isoformat(timespec='seconds'))
    with _Lock(): _write('orders', read('orders') + [row])
    return row

def free_table(date, time, party):
    start = datetime.strptime(f'{date} {time}', '%Y-%m-%d %H:%M')
    if start <= now(): raise ValueError('That date and time is in the past.')
    if not C.OPEN <= start.strftime('%H:%M') <= C.LAST_SLOT:
        raise ValueError('Bookings start between 4:30 PM and 11:30 PM.')
    if not 1 <= party <= max(C.TABLES.values()):
        raise ValueError('Party size must be 1 to 10.')
    busy = set()
    for r in read('reservations'):
        if r['status'] != 'Confirmed': continue
        other = datetime.strptime(f"{r['date']} {r['start_time']}", '%Y-%m-%d %H:%M')
        if abs(other - start) < timedelta(minutes=90): busy.add(int(r['table_no']))
    for no, seats in sorted(C.TABLES.items(), key=lambda t: t[1]):
        if seats >= party and no not in busy: return no
    return None

def book(name, email, date, time, party):
    check_contact(name, email)
    with _Lock():
        table = free_table(date, time, party)
        if table is None: raise ValueError('No table free then. Try 90 minutes earlier or later.')
        row = dict(reservation_id=new_id('RES'), name=name, email=email.lower(), date=date,
            start_time=time, party_size=party, table_no=table, status='Confirmed')
        _write('reservations', read('reservations') + [row])
    return row

def find(table, record_id, email):
    key = FIELDS[table].split(',')[0]
    for r in read(table):
        if r[key] == record_id.strip().upper() and r['email'] == email.strip().lower():
            return r
    raise ValueError('No record matches that ID and email.')

def cancel(table, record_id, email):
    with _Lock():
        row = find(table, record_id, email)
        _write(table, [dict(r, status='Cancelled') if r == row else r for r in read(table)])
    return f'{record_id} cancelled.'

def complain(order_id, email, description):
    order = find('orders', order_id, email)
    if not description.strip(): raise ValueError('Please describe the problem.')
    row = dict(complaint_id=new_id('CMP'), order_id=order['order_id'],
        description=description, status='Recorded', created_at=now().isoformat(timespec='seconds'))
    with _Lock(): _write('complaints', read('complaints') + [row])
    return row
