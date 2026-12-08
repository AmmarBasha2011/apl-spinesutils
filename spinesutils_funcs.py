"""مولّد تلقائياً — مكتبة spinesutils لـ APL.

مكتبة spinesUtils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spinesUtils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPINESUTILS_FUNCS = {
    "سبينيس_وتيلس_تسجيل_لوجير": "spinesUtils.logging.Logger",
    "سبينيس_وتيلس_تسجيل_لوجير_خطأ": "spinesUtils.logging.Logger.error",
    "سبينيس_وتيلس_تسجيل_لوجير_ديبوج": "spinesUtils.logging.Logger.debug",
    "سبينيس_وتيلس_تسجيل_لوجير_سجل": "spinesUtils.logging.Logger.log",
    "سبينيس_وتيلس_تسجيل_لوجير_كريتيكال": "spinesUtils.logging.Logger.critical",
    "سبينيس_وتيلس_تسجيل_لوجير_معلومات": "spinesUtils.logging.Logger.info",
    "سبينيس_وتيلس_تسجيل_لوجير_وارنينج": "spinesUtils.logging.Logger.warning",
    "سبينيس_وتيلس_تيمير_تيمير": "spinesUtils.timer.Timer",
    "سبينيس_وتيلس_تيمير_تيمير_آخر_تيميستامب_ديف": "spinesUtils.timer.Timer.last_timestamp_diff",
    "سبينيس_وتيلس_تيمير_تيمير_إجمالي_منقضي_وقت": "spinesUtils.timer.Timer.total_elapsed_time",
    "سبينيس_وتيلس_تيمير_تيمير_امسح": "spinesUtils.timer.Timer.clear",
    "سبينيس_وتيلس_تيمير_تيمير_باوس": "spinesUtils.timer.Timer.pause",
    "سبينيس_وتيلس_تيمير_تيمير_بدء": "spinesUtils.timer.Timer.start",
    "سبينيس_وتيلس_تيمير_تيمير_تشيك_هل_ستارتيد": "spinesUtils.timer.Timer.check_is_started",
    "سبينيس_وتيلس_تيمير_تيمير_ريسوم": "spinesUtils.timer.Timer.resume",
    "سبينيس_وتيلس_تيمير_تيمير_سيسيون": "spinesUtils.timer.Timer.session",
    "سبينيس_وتيلس_تيمير_تيمير_سيسيون_2": "spinesUtils.timer.TimerSession",
    "سبينيس_وتيلس_تيمير_تيمير_ميدل_بوينت": "spinesUtils.timer.Timer.middle_point",
    "سبينيس_وتيلس_تيمير_تيمير_نهاية": "spinesUtils.timer.Timer.end",
    "سبينيس_وتيلس_تيمير_تيمير_نوم": "spinesUtils.timer.Timer.sleep",
    "سبينيس_وتيلس_ديكوراتورس_إعادة_محاولة": "spinesUtils.decorators.retry",
    "سبينيس_وتيلس_ديكوراتورس_تيمينج_مزخرف": "spinesUtils.decorators.timing_decorator",
    "سبينيس_وتيلس_ديكوراتورس_ديبريكاتيد": "spinesUtils.decorators.deprecated",
    "سبينيس_وتيلس_ديكوراتورس_سجل_يكسيكوتيون": "spinesUtils.decorators.log_execution",
    "سبينيس_وتيلس_ديكوراتورس_ميمويز": "spinesUtils.decorators.memoize",
    "سبينيس_وتيلس_موديلس_يمبالانسيد_كلاسيفير_مولتي_كلاس_بالانك_كلاسيفير": "spinesUtils.models.imbalanced_classifier.MultiClassBalanceClassifier",
    "سبينيس_وتيلس_موديلس_يمبالانسيد_كلاسيفير_مولتي_كلاس_بالانك_كلاسيفير_بريديكت": "spinesUtils.models.imbalanced_classifier.MultiClassBalanceClassifier.predict",
    "سبينيس_وتيلس_موديلس_يمبالانسيد_كلاسيفير_مولتي_كلاس_بالانك_كلاسيفير_ضبط_سكور_ريكويست": "spinesUtils.models.imbalanced_classifier.MultiClassBalanceClassifier.set_score_request",
    "سبينيس_وتيلس_موديلس_يمبالانسيد_كلاسيفير_مولتي_كلاس_بالانك_كلاسيفير_فيت": "spinesUtils.models.imbalanced_classifier.MultiClassBalanceClassifier.fit",
}

SPINESUTILS_CONSTS = {
}

IMPORT_MODULES = ['spinesUtils', 'spinesUtils.decorators', 'spinesUtils.logging', 'spinesUtils.models.imbalanced_classifier', 'spinesUtils.timer']
IMPORT_CHECK = r"(?<![\w.])(?:spinesUtils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPINESUTILS_HELP = [
    "# spinesutils - مكتبة spinesUtils للغة APL",
]

_SPINESUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spinesutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPINESUTILS_CONSTS:
        return SPINESUTILS_CONSTS[word]
    if word in SPINESUTILS_FUNCS:
        return SPINESUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPINESUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPINESUTILS_TOKEN.sub(_spinesutils_replace, text)
