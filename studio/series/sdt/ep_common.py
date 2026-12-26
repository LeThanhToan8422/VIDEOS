"""Shared direction helpers for gold-series episodes (ep33+): lights, gesture and face rules, card helpers."""
import re
import stage

OPEN = (.25, -.3); WORRY = (.45, -.45)


def light(scene, a, b, tint, cap=.92):
    stage.LIGHT[scene] = dict(lights=[((.8, -.4), a, .9), ((-.8, -.15), b, .45)], tint=(tint, .2), halo=('dark', .3, .6), feet=1500, cap=cap)


def stat(kicker, big, *sub, **kw):
    return dict(type='stat', kicker=kicker, big=big, sub=list(sub), **kw)


def soft(cards):
    return [(a, b, dict(sp, soft=True)) for a, b, sp in cards]


def pose(i, text, brow):
    """Gesture follows the sentence."""
    if text.rstrip().endswith('?'): return 'wide'
    if re.search(r'giữ|cầm|cất|dự trữ|tiết kiệm|đám cưới', text): return 'hold'
    if re.search(r'\d|^Nhóm|^Một, |^Hai, |^Ba, |^Bốn, |Kịch bản', text): return 'point'
    if re.search(r'bạn|Hãy|đăng ký|chúng ta', text) and brow[0] < .4: return 'wide'
    return 'down'


WORRY_RE = re.compile(r'giảm|mất|lỗ|rủi ro|thiệt|buôn lậu|áp lực|khựng|chảy ra|sập|rơi|méo mó|thiếu hụt', re.I)
HAPPY_RE = re.compile(r'đăng ký|hiểu về|quay lại|tiếp theo|đám cưới|yên tâm|lãi', re.I)


def mood(text, part_eyes, part_brow):
    if text.rstrip().endswith('?'): return 'open', (.5, 0)
    if WORRY_RE.search(text): return 'open', WORRY
    if HAPPY_RE.search(text): return 'happy', (.2, -.3)
    return part_eyes, part_brow
