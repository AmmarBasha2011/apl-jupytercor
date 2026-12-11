"""مولّد تلقائياً — مكتبة jupytercor لـ APL.

مكتبة jupytercor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupytercor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTERCOR_FUNCS = {
    "جوبيتيركور_وتيلس_كلين_ماركدون": "jupytercor.utils.clean_markdown",
    "جوبيتيركور_وتيلس_هل_فاليد_ورل": "jupytercor.utils.is_valid_url",
    "جوبيتيركور_يكستراكت_64_يكستراكت_اتاتشيمنت_يماج": "jupytercor.extract64.extract_attachemnt_image",
    "جوبيتيركور_يكستراكت_64_يكستراكت_يماج_64": "jupytercor.extract64.extract_image_64",
    "جوبيتيركور_يماجيس_بروسيس_اتاتشيمنتس": "jupytercor.images.process_attachemnts",
    "جوبيتيركور_يماجيس_بروسيس_يماجيس": "jupytercor.images.process_images",
    "جوبيتيركور_يماجيس_تيست_أساس_64": "jupytercor.images.test_base64",
    "جوبيتيركور_يماجيس_دونلود_يماج": "jupytercor.images.download_image",
    "جوبيتيركور_يماجيس_ريبلاك_ورل": "jupytercor.images.replace_url",
    "جوبيتيركور_يماجيس_يمج_يكستراكتور": "jupytercor.images.ImgExtractor",
    "جوبيتيركور_يماجيس_يمج_يكستراكتور_شغّل": "jupytercor.images.ImgExtractor.run",
    "جوبيتيركور_يماجيس_يمج_يكستينسيون": "jupytercor.images.ImgExtension",
    "جوبيتيركور_يماجيس_يمج_يكستينسيون_مدّد_ماركدون": "jupytercor.images.ImgExtension.extendMarkdown",
}

JUPYTERCOR_CONSTS = {
}

IMPORT_MODULES = ['jupytercor', 'jupytercor.extract64', 'jupytercor.images', 'jupytercor.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupytercor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTERCOR_HELP = [
    "# jupytercor - مكتبة jupytercor للغة APL",
]

_JUPYTERCOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupytercor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTERCOR_CONSTS:
        return JUPYTERCOR_CONSTS[word]
    if word in JUPYTERCOR_FUNCS:
        return JUPYTERCOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTERCOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTERCOR_TOKEN.sub(_jupytercor_replace, text)
