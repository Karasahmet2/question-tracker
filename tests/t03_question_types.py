# Updates 3, 4 and 6: the type menu on Home, list and map. The final-exam guide has only
# Homework (16) and Recitation (10) questions, so Examples must not appear in the menu.
# Run from the app folder:  python3 tests/t03_question_types.py
import http.server, threading, functools, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, 'tests', 'shots')
os.makedirs(SHOTS, exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/'

errors, passed = [], []
def check(name, cond):
    (passed if cond else errors).append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

def choose(page, ids):
    """Open the type menu, tick exactly these types (none = all), close it with Escape."""
    ids = ids or ['hw', 'rec']
    page.click('[data-type-btn]')
    page.wait_for_selector('#typemenu')
    # Tick first, then untick, the way a person switches from one type to another.
    for want in (True, False):
        for t in ['hw', 'rec']:
            box = page.locator(f'#typemenu input[data-type={t}]')
            if (t in ids) == want and box.is_checked() != want:
                page.click(f'#typemenu label:has(input[data-type={t}])')
                page.wait_for_selector('#typemenu')
    page.keyboard.press('Escape')
    page.wait_for_selector('#typemenu', state='detached')

LABEL = '[data-type-btn]'

with sync_playwright() as p:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    b = p.chromium.launch(executable_path=exe)
    page = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
    console = []
    page.on('pageerror', lambda e: console.append(str(e)))
    page.goto(URL)
    page.wait_for_selector('h1')

    counts = page.evaluate("['ex','hw','rec'].map(t => QUESTIONS.filter(q => q.type === t).length)")
    check('types: 0 examples, 16 homework, 10 recitation', counts == [0, 16, 10])
    shorts = page.evaluate("['7.01','7.02','7.07','9.03'].map(id => QUESTIONS.find(q => q.id === id).short)")
    check('short sources read well', shorts == ['HW6 Q1', 'Rec 5 · P7.3', 'HW7 Q3(a)', 'Rec 5 · P9.11'])
    check('home says EM Final', 'EM Final' in page.inner_text('header'))
    check('button starts on All types', page.inner_text(LABEL) == 'All types' and 'on' not in page.get_attribute('.typepick', 'class'))
    page.click(LABEL)
    check('all types shows both boxes ticked', page.locator('#typemenu input:checked').count() == 2)
    check('menu has only Homework and Recitation', page.locator('#typemenu .typeopt').count() == 2 and 'Examples' not in page.inner_text('#typemenu'))
    check('show all is off when nothing is filtered', page.is_disabled('#typemenu .typeall'))
    page.mouse.click(8, 420)
    page.wait_for_selector('#typemenu', state='detached')
    check('tapping outside closes the menu', True)

    # Home
    choose(page, ['hw'])
    check('home counts homework only', 'of 16 solved' in page.inner_text('h1'))
    check('up next is a homework question', page.inner_text('.next .dim.small').split('·')[1].strip().startswith('HW'))
    nums = page.locator('.chapter .num').all_inner_texts()
    check('chapter cards count homework (8, 4, 4)', [n.split('/')[1].strip() for n in nums] == ['8', '4', '4'])
    for i in range(4):
        page.click('#skip')
        if not page.inner_text('.next .dim.small').split('·')[1].strip().startswith('HW'):
            break
    check('skipping stays inside homework', page.inner_text('.next .dim.small').split('·')[1].strip().startswith('HW'))
    page.screenshot(path=f'{SHOTS}/v6-home-hw.png')

    # The choice carries to the list
    page.click('.tab:has-text("Questions")')
    page.wait_for_selector('.qrow')
    check('list remembers homework', page.inner_text(LABEL) == 'Homework' and page.locator('.qrow').count() == 8)
    check('list header names the type', '8 homework' in page.inner_text('header'))
    choose(page, ['rec'])
    check('recitation in chapter 7 shows 5', page.locator('.qrow').count() == 5)
    check('rows show the short source', 'Rec 5 · P7.3' in page.inner_text('a.qrow[href="#/q/7.02"]'))
    page.click('.chip[data-f=todo]')
    check('type and chip filters combine', page.locator('.qrow').count() == 5)
    page.click('.chip[data-f=hard]')
    check('empty message when nothing matches', 'Nothing here' in page.inner_text('main'))
    page.click('.chip[data-f=all]')
    page.click('.seg:has-text("Ch 9")')
    page.wait_for_selector('h1:has-text("Radiation")')
    check('chapter 9 recitation shows 2', page.locator('.qrow').count() == 2)
    page.screenshot(path=f'{SHOTS}/v6-list-rec.png')

    # Sheet shows where the question is in the guide
    page.click('a.qrow[href="#/q/9.03"]')
    page.wait_for_selector('.sheet')
    head = page.inner_text('.sheet-head')
    check('sheet shows source and guide number', 'Recitation 5, Problem 9.11' in head and 'guide Q1.3' in head)
    check('open guide points at page 72', page.get_attribute('.sheet a.btn.outline', 'href').endswith('EM_Final_Chapters_7-9_Study_Guide.pdf#page=72'))
    page.screenshot(path=f'{SHOTS}/v6-sheet.png')
    page.go_back()
    page.wait_for_selector('#sheet', state='hidden')

    # Map: other types fade, grid keeps its shape
    page.click('.tab:has-text("Map")')
    page.wait_for_selector('.tile')
    check('map keeps all 26 tiles', page.locator('.tiles .tile').count() == 26)
    check('16 homework tiles faded', page.locator('.tiles .tile.off').count() == 16)
    check('map says others are faded', 'faded' in page.inner_text('header'))
    check('map chapter count scoped', '0 / 5 solved' in page.inner_text('.mapch'))
    page.screenshot(path=f'{SHOTS}/v6-map-rec.png')

    choose(page, ['hw'])
    page.reload()
    page.wait_for_selector('.tile')
    check('choice survives reload', page.inner_text(LABEL) == 'Homework' and page.locator('.tiles .tile.off').count() == 10)

    # Both ticked is all types
    page.click(LABEL)
    page.wait_for_selector('#typemenu')
    page.click('#typemenu label:has(input[data-type=rec])')
    page.wait_for_selector('#typemenu')
    check('ticking both means all types', page.inner_text(LABEL) == 'All types' and page.locator('.tiles .tile.off').count() == 0)
    check('menu stays open while ticking', page.locator('#typemenu').count() == 1)
    page.click('#typemenu label:has(input[data-type=hw])')
    page.click('#typemenu .typeall')
    check('show all types resets', page.inner_text(LABEL) == 'All types')
    page.click('#typemenu label:has(input[data-type=hw])')
    page.click('#typemenu label:has(input[data-type=rec])')
    check('unticking the last box goes back to all types', page.inner_text(LABEL) == 'All types' and page.locator('#typemenu input:checked').count() == 2)
    page.keyboard.press('Escape')

    # Choices saved by older versions
    page.evaluate("const d = JSON.parse(localStorage.getItem('question-tracker')); delete d.prefs.types; d.prefs.type = 'ex'; localStorage.setItem('question-tracker', JSON.stringify(d))")
    page.reload()
    page.wait_for_selector('.tile')
    check('an old Examples choice falls back to all types', page.inner_text(LABEL) == 'All types' and page.locator('.tiles .tile.off').count() == 0)
    page.evaluate("const d = JSON.parse(localStorage.getItem('question-tracker')); d.prefs.types = ['ex', 'rec']; localStorage.setItem('question-tracker', JSON.stringify(d))")
    page.reload()
    page.wait_for_selector('.tile')
    check('an old Ex + Rec choice keeps Recitation', page.inner_text(LABEL) == 'Recitation' and page.locator('.tiles .tile.off').count() == 16)
    choose(page, [])
    page.goto(URL + '#/')
    page.wait_for_selector('h1')
    check('home back to 26', 'of 26 solved' in page.inner_text('h1'))
    page.screenshot(path=f'{SHOTS}/v6-home-all.png')

    # Fits on a narrow phone without overflowing sideways
    page.set_viewport_size({'width': 340, 'height': 740})
    for h in ['#/', '#/ch/7', '#/ch/8', '#/ch/9', '#/map']:
        page.goto(URL + h)
        page.wait_for_selector('.tabs')
        w = page.evaluate('document.documentElement.scrollWidth')
        check(f'no sideways scroll at 340px on {h}', w <= 340)

    check('no script errors', not console)
    if console: print(console)
    b.close()

srv.shutdown()
print(f'\n{len(passed)} passed, {len(errors)} failed')
sys.exit(1 if errors else 0)
