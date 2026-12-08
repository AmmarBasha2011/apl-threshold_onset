"""مولّد تلقائياً — مكتبة threshold_onset لـ APL.

مكتبة phase0 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phase0، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THRESHOLD_ONSET_FUNCS = {
    "فاس_0_اكتيون_بيرسيست": "phase0.action.persist",
    "فاس_0_اكتيون_يكسيكوت": "phase0.action.execute",
    "فاس_0_اكتيون_ينتيراكت": "phase0.action.interact",
    "فاس_0_اكتيونس_باونديد_والك": "phase0.actions.BoundedWalk",
    "فاس_0_اكتيونس_ديكي_نويس": "phase0.actions.DecayNoise",
    "فاس_0_اكتيونس_ضعيف_وسيلاتور": "phase0.actions.WeakOscillator",
    "فاس_0_اكتيونس_فينيت_اكتيون": "phase0.actions.FiniteAction",
    "فاس_0_اكتيونس_ينيرتيا_اكتيون": "phase0.actions.InertiaAction",
    "فاس_0_تراك_باتيرن": "phase0.trace.pattern",
    "فاس_0_تراك_ريكورد": "phase0.trace.record",
    "فاس_0_تراك_ينفاريانت": "phase0.trace.invariant",
    "فاس_0_ريبيتيتيون_ستابيليز": "phase0.repetition.stabilize",
    "فاس_0_ريبيتيتيون_سورفيف": "phase0.repetition.survive",
    "فاس_0_ريبيتيتيون_كرر": "phase0.repetition.repeat",
}

THRESHOLD_ONSET_CONSTS = {
}

IMPORT_MODULES = ['phase0', 'phase0.action', 'phase0.actions', 'phase0.phase0', 'phase0.repetition', 'phase0.trace']
IMPORT_CHECK = r"(?<![\w.])(?:phase0)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THRESHOLD_ONSET_HELP = [
    "# threshold_onset - مكتبة phase0 للغة APL",
]

_THRESHOLD_ONSET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _threshold_onset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THRESHOLD_ONSET_CONSTS:
        return THRESHOLD_ONSET_CONSTS[word]
    if word in THRESHOLD_ONSET_FUNCS:
        return THRESHOLD_ONSET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THRESHOLD_ONSET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THRESHOLD_ONSET_TOKEN.sub(_threshold_onset_replace, text)
