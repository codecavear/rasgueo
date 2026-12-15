"""Genera mobile/store/screenshots.json con canciones de ejemplo (datos inventados) para las capturas."""
import json
from pathlib import Path

INK = '#1c1917'
T0 = 1765500000000

def chord(cell, frets, barre=None):
    """frets: 6 valores de E grave a e aguda: 'x', 'o' o (traste, dedo)."""
    marks = []
    for i, f in enumerate(frets):
        string = 5 - i  # datos: 0 = e aguda ... 5 = E grave
        if f == 'x':
            marks.append({'cell': cell, 'string': string, 'fret': 0, 'finger': 'X'})
        elif f == 'o':
            marks.append({'cell': cell, 'string': string, 'fret': 0, 'finger': 'O'})
        elif f:
            marks.append({'cell': cell, 'string': string, 'fret': f[0], 'finger': f[1]})
    barres = [{'cell': cell, 'fret': barre[0], 'from': barre[1], 'to': barre[2]}] if barre else []
    return marks, barres

CHORDS = {
    'Am': (['x', 'o', (2, 2), (2, 3), (1, 1), 'o'], None),
    'F': (['', (3, 3), (3, 4), (2, 2), '', ''], (1, 0, 5)),
    'C': (['x', (3, 3), (2, 2), 'o', (1, 1), 'o'], None),
    'G': ([(3, 2), (2, 1), 'o', 'o', 'o', (3, 3)], None),
    'Dm': (['x', 'x', 'o', (2, 2), (3, 3), (1, 1)], None),
    'E': (['o', (2, 2), (2, 3), (1, 1), 'o', 'o'], None),
    'D': (['x', 'x', 'o', (2, 1), (3, 3), (2, 2)], None),
    'Bm': (['x', '', (4, 3), (4, 4), (3, 2), ''], (2, 0, 4)),
    'Em': (['o', (2, 2), (2, 3), 'o', 'o', 'o'], None),
}

def song(sid, title, boxes, names, capo='', notes=(), locked=False, days=0):
    marks, barres, texts = [], [], {}
    for cell, n in enumerate(names):
        frets, barre = CHORDS[n]
        m, b = chord(cell, frets, barre)
        marks += m
        barres += b
        texts[f'name-{cell}'] = {'text': n, 'color': INK}
        if barre:
            texts[f'fret-{cell}'] = {'text': str(barre[0]), 'color': INK}
    texts['title'] = {'text': title, 'color': INK}
    if capo:
        texts['capo'] = {'text': capo, 'color': INK}
    for j, line in enumerate(notes):
        texts[f'note-{j}'] = {'text': line, 'color': INK}
    t = T0 - days * 86400000
    s = {'id': sid, 'title': title, 'boxes': boxes, 'strokes': [], 'marks': marks, 'barres': barres,
         'texts': texts, 'createdAt': t, 'updatedAt': t}
    if locked:
        s['locked'] = True
    return s

songs = [
    song('demo-zamba', 'Zamba del fogón', 9, ['Am', 'Dm', 'G', 'C', 'F', 'E', 'Am'], 'Capo 2',
         ['Rasgueo: abajo, abajo-arriba, arriba-abajo-arriba', 'Intro: Am Dm G C (x2)']),
    song('demo-practica', 'Canción para practicar', 6, ['G', 'D', 'Em', 'C'], '',
         ['Estrofa: G D Em C', 'Estribillo: C G D'], locked=True, days=1),
    song('demo-blues', 'Blues en La', 12, ['Am', 'Dm', 'E', 'F', 'G', 'C', 'Bm', 'D'], '', ['Shuffle lento'], days=3),
    song('demo-vals', 'Vals criollo', 6, ['C', 'G', 'F', 'Am'], 'Sin capo', ['3/4: bajo, rasguido, rasguido'], days=6),
]
seed = json.dumps({'app': 'cuaderno-acordes', 'version': 1, 'exportedAt': '2026-12-12T12:00:00.000Z', 'songs': songs},
                  ensure_ascii=False)
ls = {'rasgueo:seed': seed}

config = {
    'mobile': 'mobile',
    'locales': ['es-419'],
    'defaultLocale': 'es-419',
    'targets': ['play-phone', 'play-feature', 'ios-6.9', 'ipad-13'],
    'capture': {
        'viewport': {'width': 440, 'height': 956, 'scale': 3},
        'waitMs': 2500,
        'shots': [
            {'id': '01-hoja', 'localStorage': ls, 'path': '/#/c/demo-zamba'},
            {'id': '02-dedos', 'localStorage': ls, 'path': '/#/c/demo-blues',
             'steps': [{'click': [355, 488], 'wait': 500}]},
            {'id': '03-practica', 'localStorage': ls, 'path': '/#/c/demo-practica'},
            {'id': '04-biblioteca', 'localStorage': ls, 'path': '/'},
        ],
    },
    'brand': {
        'colors': {'bg': '#264653', 'bg2': '#16303a', 'accent': '#e9c46a', 'text': '#ffffff',
                   'bar': '#264653', 'bar-text': '#ffffff'},
        'fonts': [
            {'weight': 400, 'file': 'node_modules/@fontsource/outfit/files/outfit-latin-400-normal.woff2'},
            {'weight': 700, 'file': 'node_modules/@fontsource/outfit/files/outfit-latin-700-normal.woff2'},
            {'weight': 800, 'file': 'node_modules/@fontsource/outfit/files/outfit-latin-800-normal.woff2'},
        ],
        'icon': 'store/appstore-icon-1024.png',
    },
    'slides': [
        {'id': '01-hoja', 'shot': 'mobile/store/raw/{locale}/01-hoja.png',
         'headline': {'es-419': 'Tus acordes, *a mano*'},
         'subhead': {'es-419': 'Una hoja por canción, lista para llenar con el lápiz.'}},
        {'id': '02-dedos', 'shot': 'mobile/store/raw/{locale}/02-dedos.png',
         'headline': {'es-419': 'Tocá la cuerda, elegí el *dedo*'},
         'subhead': {'es-419': 'Dedos, cuerdas al aire y cejilla en dos toques.'}},
        {'id': '03-practica', 'shot': 'mobile/store/raw/{locale}/03-practica.png',
         'headline': {'es-419': 'Modo *práctica*'},
         'subhead': {'es-419': 'La hoja se bloquea y pasás de acorde con un toque o un pedal.'}},
        {'id': '04-biblioteca', 'shot': 'mobile/store/raw/{locale}/04-biblioteca.png',
         'headline': {'es-419': 'Todas tus *canciones*'},
         'subhead': {'es-419': 'Guardadas en tu equipo, sin cuentas y sin internet.'}},
    ],
    'feature': {'headline': {'es-419': 'Tus acordes, *a mano*'},
                'subhead': {'es-419': 'El cuaderno de guitarra para tu lápiz'}},
}
out = Path(__file__).resolve().parents[1] / 'screenshots.json'
out.write_text(json.dumps(config, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('ok', out)

# iPad 13": solo captura (la plantilla de la skill es para telefono). Las capturas crudas ya miden 2064x2752
# y se copian tal cual a screenshots/apple/2064x2752/ (ver listing.md).
ipad = json.loads(json.dumps(config))
ipad['targets'] = ['ipad-13']
ipad['frame'] = 'none'
ipad['capture']['viewport'] = {'width': 1032, 'height': 1376, 'scale': 2}
for shot in ipad['capture']['shots']:
    shot['id'] = 'ipad-' + shot['id']
ipad['capture']['shots'][1]['steps'] = [{'click': [822, 874], 'wait': 500}]
for slide in ipad['slides']:
    slide['shot'] = slide['shot'].replace('{locale}/', '{locale}/ipad-')
ipad.pop('feature')
config['targets'] = [t for t in config['targets'] if t != 'ipad-13']
out.write_text(json.dumps(config, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(out.parent / 'screenshots-ipad.json').write_text(json.dumps(ipad, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('ok ipad')
