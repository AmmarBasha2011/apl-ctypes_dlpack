"""مولّد تلقائياً — مكتبة ctypes_dlpack لـ APL.

مكتبة ctypes_dlpack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ctypes_dlpack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CTYPES_DLPACK_FUNCS = {
    "كتيبيس_دلباك_DL_باك_فيرسيون": "ctypes_dlpack.DLPackVersion",
    "كتيبيس_دلباك_DL_باك_يكستشانج_API": "ctypes_dlpack.DLPackExchangeAPI",
    "كتيبيس_دلباك_DL_باك_يكستشانج_API_هيدير": "ctypes_dlpack.DLPackExchangeAPIHeader",
    "كتيبيس_دلباك_DL_بيانات_نوع": "ctypes_dlpack.DLDataType",
    "كتيبيس_دلباك_DL_بيانات_نوع_كود": "ctypes_dlpack.DLDataTypeCode",
    "كتيبيس_دلباك_DL_تينسور": "ctypes_dlpack.DLTensor",
    "كتيبيس_دلباك_DL_ديفيك": "ctypes_dlpack.DLDevice",
    "كتيبيس_دلباك_DL_ديفيك_نوع": "ctypes_dlpack.DLDeviceType",
    "كتيبيس_دلباك_DL_ماناجيد_تينسور": "ctypes_dlpack.DLManagedTensor",
    "كتيبيس_دلباك_DL_ماناجيد_تينسور_فيرسيونيد": "ctypes_dlpack.DLManagedTensorVersioned",
}

CTYPES_DLPACK_CONSTS = {
    "كتيبيس_دلباك_دلباك_FLAG_بيتماسك_IS_سوبيت_TYPE_باديد": "ctypes_dlpack.DLPACK_FLAG_BITMASK_IS_SUBBYTE_TYPE_PADDED",
    "كتيبيس_دلباك_دلباك_FLAG_بيتماسك_IS_كوبيد": "ctypes_dlpack.DLPACK_FLAG_BITMASK_IS_COPIED",
    "كتيبيس_دلباك_دلباك_FLAG_بيتماسك_READ_ONLY": "ctypes_dlpack.DLPACK_FLAG_BITMASK_READ_ONLY",
    "كتيبيس_دلباك_دلباك_MAJOR_فيرسيون": "ctypes_dlpack.DLPACK_MAJOR_VERSION",
    "كتيبيس_دلباك_دلباك_MINOR_فيرسيون": "ctypes_dlpack.DLPACK_MINOR_VERSION",
}

IMPORT_MODULES = ['ctypes_dlpack']
IMPORT_CHECK = r"(?<![\w.])(?:ctypes_dlpack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CTYPES_DLPACK_HELP = [
    "# ctypes_dlpack - مكتبة ctypes_dlpack للغة APL",
]

_CTYPES_DLPACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ctypes_dlpack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CTYPES_DLPACK_CONSTS:
        return CTYPES_DLPACK_CONSTS[word]
    if word in CTYPES_DLPACK_FUNCS:
        return CTYPES_DLPACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CTYPES_DLPACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CTYPES_DLPACK_TOKEN.sub(_ctypes_dlpack_replace, text)
