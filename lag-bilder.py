"""Lager PDF-ene i trykksaker/ og delingsbildet på nytt fra HTML-kildene.

Krever Playwright:  pip install playwright  &&  python -m playwright install chromium
Kjør:               python3 lag-bilder.py
"""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))


def url(*parts):
    return 'file://' + os.path.join(ROOT, *parts)


with sync_playwright() as p:
    b = p.chromium.launch()

    # Delingsbilde, 1200 x 630
    pg = b.new_page(viewport={'width': 1200, 'height': 630})
    pg.goto(url('delingsbilde', 'og.html'))
    pg.wait_for_timeout(800)
    pg.screenshot(path=os.path.join(ROOT, 'delingsbilde', 'og.png'))

    # Trykksaker, A4 uten marger
    for navn in sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, 'trykksaker')) if f.endswith('.html')):
        pg = b.new_page()
        pg.goto(url('trykksaker', navn + '.html'))
        pg.wait_for_timeout(800)
        pg.pdf(path=os.path.join(ROOT, 'trykksaker', navn + '.pdf'), format='A4',
               print_background=True,
               margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})

    b.close()
print('ferdig')
