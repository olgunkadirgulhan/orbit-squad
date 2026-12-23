"""Planets as real 3D characters (Fennec Studio engine): one asks and explains, the planet talks back."""
import random, re, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core

PLACE = dict(space='ay', sunlit='mars', nebula='ay', ice='buzul', eclipse='lav', rings='ay', volcano='lav', party='mars', belt='mars', aurora='buzul')
VOICE = dict(SU='Algenib', ME='Puck', VE='Leda', EA='Kore', MO='Achird', MA='Fenrir', JU='Charon', SA='Orus', UR='Zephyr', NE='Algieba', PL='Laomedeia', TI='Zubenelgenubi', EU='Aoede', IO='Sadachbia', CE='Despina', GA='Umbriel', EN='Sulafat', ER='Puck', PB='Fenrir')


def tex(im):
    w, h = im.size; s = min(w, h); return im.convert('RGB').crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((720, 720), Image.LANCZOS)


def talk(t):
    t = re.sub(r'\s+', ' ', t).strip().lower(); t = re.sub(r"\bi\b", 'I', t); return re.sub(r'(^|[.!?]\s+)([a-z])', lambda m: m[1] + m[2].upper(), t)


def board(big, props, emoji):
    L = ([core.banner(big, '#ffbe3c', '#140b2e', 760, 92)] if big else []); E = [emoji(p, 250) for p in props]
    if E:
        r = Image.new('RGBA', (980, 270))
        x = (980 - sum(e.width for e in E) - 40 * (len(E) - 1)) // 2
        for e in E: r.alpha_composite(e, (x, (270 - e.height) // 2)); x += e.width + 40
        L.append(r)
    c = Image.new('RGBA', (980, sum(i.height for i in L) + 20 * (len(L) - 1))); y = 0
    for i in L: c.alpha_composite(i, ((980 - i.width) // 2, y)); y += i.height + 20
    return c


def cast(ep, balls):
    M = {}
    def key(c):
        if c not in M: M[c] = ep.ball(f'x{len(M) + 1}', balls.NAMES[c].title(), tex(balls.flag_img(c)), VOICE.get(c, 'Puck'), 'F2' if c in ('VE', 'EA', 'UR', 'PL', 'EU', 'CE', 'EN') else 'M4', {'SA': '#e6cf9c', 'UR': '#bfe9ee'}.get(c))
        return M[c]
    return key


def story(st, seed, out, balls, emoji, n=0):
    if not core.on(n): return None
    try:
        ep = core.Ep(Path(out) / 'ep', 'en', 'epik' if seed % 2 else 'lofi'); key = cast(ep, balls); leads = [b['who'][0][0] for b in st['beats'] if b['who']]
        host = 'EA' if leads.count('EA') < len(leads) / 2 else 'MO'; q = ep.pic(core.banner(st['q'], '#ffbe3c', '#140b2e'))
        for i, b in enumerate(st['beats']):
            who = [w for w in b['who']]; other = next((w for w in who if w[0] != host), None); pl = PLACE.get(b['bg'], 'ay'); pr = b.get('prop') or []; pr = [pr] if isinstance(pr, str) else list(pr)
            pic = [q] if i == 0 else [ep.pic(board(b.get('big'), pr[:3], emoji))] if (b.get('big') or pr) else None
            o = key(other[0]) if other else key(next((c for c in leads if c != host), 'MO' if host == 'EA' else 'EA')); ep.say(pl, key(host), o, b['say'], pic, i, b.get('cta') or '')
            t = other[2] if other and len(other) > 2 else ''
            if re.search(r'[A-Za-z]{2}', t or '') and len(ep.d['kart']) < 14: ep.say(pl, o, key(host), talk(t), pic, i)
        return core.make(ep, Path(out) / 'video.mp4')
    except Exception as e:
        print(f'::warning::3D episode failed, old look: {type(e).__name__} {str(e)[:200]}', flush=True); return None


def classic(plan, out, balls, n=0):
    if not core.on(n): return None
    try:
        root = Path(__file__).resolve().parent.parent; sit = balls.SITUATIONS[plan['situation']]; cs = plan['countries']; pl = PLACE.get(plan['scene'], 'ay')
        ep = core.Ep(Path(out) / 'ep', 'en', 'lofi'); key = cast(ep, balls); top = ep.pic(core.banner(sit['title'], '#ffbe3c', '#140b2e'))
        for i, c in enumerate(cs):
            wav = root / 'voices' / 'os' / c / f"{plan['situation']}.wav"; ep.say(pl, key(c), key(cs[i - 1] if i else cs[1]), sit['lines'][c][0], [top], 1, balls.NAMES[c], wav if wav.exists() else None)
        ep.say(pl, key(cs[0]), key(cs[-1]), 'Which planet would you visit first?', [top], 1); return core.make(ep, Path(out) / 'video.mp4')
    except Exception as e:
        print(f'::warning::3D episode failed, old look: {type(e).__name__} {str(e)[:200]}', flush=True); return None
