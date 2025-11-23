import datetime
from decimal import Decimal
DATE_FORMAT = '%Y-%m-%d'


goods = {
    'Пельмени Универсальные': [
        {'amount': Decimal('0.5'), 'expiration_date': datetime.date(2023, 7, 15)},
        {'amount': Decimal('2'), 'expiration_date': datetime.date(2023, 8, 1)},
    ],
    'Вода': [
        {'amount': Decimal('1.5'), 'expiration_date': None}
    ],
}


def add(items, title, amount, expiration_date=None):
    if expiration_date != None:
        dateit = datetime.datetime.strptime(expiration_date, DATE_FORMAT).date()
    else:
        dateit = None
    if title in items:
        items[title].append({'amount': Decimal(str(amount)), 'expiration_date': dateit})
    else:
        items[title] = [{'amount': Decimal(str(amount)), 'expiration_date': dateit}]


def add_by_note(items, note):
    notes = note.split()
    if '-' in notes[-1]:
        expiration_date = notes.pop(-1)
    else:
        expiration_date = None
    amount = Decimal(notes.pop(-1))
    title = ' '.join(notes)

    add(items, title, amount, expiration_date)


def find(items, needle):
    ITEMS = {key.lower(): value for key, value in items.items()}
    needle = needle.lower()
    h = []
    g = list(dict.keys(ITEMS))
    l = len(g)
    if l>=1:
        for i in range(l):
            if needle in g[i]:
                h.append(list(dict.keys(items))[i])
        return h
    else:
        return h
        

def amount(items, needle):
    ITEMS = {key.lower(): value for key, value in items.items()}
    needle = needle.lower()
    total = Decimal('0')
    for a, b in ITEMS.items():
        if needle in a:
            for item in b:
                total+=Decimal(str(item['amount']))
    return total