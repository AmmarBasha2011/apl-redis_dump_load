"""مولّد تلقائياً — مكتبة redis_dump_load لـ APL.

مكتبة redisdl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redisdl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDIS_DUMP_LOAD_FUNCS = {
    "ريديسدل_إنشاء_لودير": "redisdl.create_loader",
    "ريديسدل_بايتات_اقرأ_غلاف": "redisdl.BytesReadWrapper",
    "ريديسدل_بايتات_اقرأ_غلاف_اقرأ": "redisdl.BytesReadWrapper.read",
    "ريديسدل_بايتات_اكتب_غلاف": "redisdl.BytesWriteWrapper",
    "ريديسدل_بايتات_اكتب_غلاف_اكتب": "redisdl.BytesWriteWrapper.write",
    "ريديسدل_جلب_يجسون": "redisdl.get_ijson",
    "ريديسدل_حمّل": "redisdl.load",
    "ريديسدل_حمّل_ستريمينج": "redisdl.load_streaming",
    "ريديسدل_حمّل_لومب": "redisdl.load_lump",
    "ريديسدل_دومبس": "redisdl.dumps",
    "ريديسدل_ريديس_غلاف": "redisdl.RedisWrapper",
    "ريديسدل_ريديس_غلاف_بتل_ور_مدة_حياة": "redisdl.RedisWrapper.pttl_or_ttl",
    "ريديسدل_ريديس_غلاف_بتل_ور_مدة_حياة_بيبيلين": "redisdl.RedisWrapper.pttl_or_ttl_pipeline",
    "ريديسدل_ريديس_غلاف_بيكسبير_ور_انتهاء": "redisdl.RedisWrapper.pexpire_or_expire",
    "ريديسدل_ريديس_غلاف_بيكسبير_ور_انتهاء_بيبيلين": "redisdl.RedisWrapper.pexpire_or_expire_pipeline",
    "ريديسدل_ريديس_غلاف_بيكسبيريت_ور_يكسبيريت": "redisdl.RedisWrapper.pexpireat_or_expireat",
    "ريديسدل_ريديس_غلاف_بيكسبيريت_ور_يكسبيريت_بيبيلين": "redisdl.RedisWrapper.pexpireat_or_expireat_pipeline",
    "ريديسدل_ريديس_غلاف_ديكود_بتل_ور_مدة_حياة_بيبيلين_قيمة": "redisdl.RedisWrapper.decode_pttl_or_ttl_pipeline_value",
    "ريديسدل_زسيت_ريدير": "redisdl.ZsetReader",
    "ريديسدل_زسيت_ريدير_سيند_كوماند": "redisdl.ZsetReader.send_command",
    "ريديسدل_زسيت_ريدير_هاندل_ريسبونس": "redisdl.ZsetReader.handle_response",
    "ريديسدل_ضبط_ريدير": "redisdl.SetReader",
    "ريديسدل_ضبط_ريدير_سيند_كوماند": "redisdl.SetReader.send_command",
    "ريديسدل_ضبط_ريدير_هاندل_ريسبونس": "redisdl.SetReader.handle_response",
    "ريديسدل_فرّغ": "redisdl.dump",
    "ريديسدل_قائمة_ريدير": "redisdl.ListReader",
    "ريديسدل_قائمة_ريدير_سيند_كوماند": "redisdl.ListReader.send_command",
    "ريديسدل_قائمة_ريدير_هاندل_ريسبونس": "redisdl.ListReader.handle_response",
    "ريديسدل_كلينت": "redisdl.client",
    "ريديسدل_كونكورينت_موديفيكاتيون_خطأ": "redisdl.ConcurrentModificationError",
    "ريديسدل_لودس": "redisdl.loads",
    "ريديسدل_مفتاح_ديليتيد_خطأ": "redisdl.KeyDeletedError",
    "ريديسدل_مفتاح_نوع_تشانجيد_خطأ": "redisdl.KeyTypeChangedError",
    "ريديسدل_مين": "redisdl.main",
    "ريديسدل_نص_اقرأ_غلاف": "redisdl.TextReadWrapper",
    "ريديسدل_نص_اقرأ_غلاف_اقرأ": "redisdl.TextReadWrapper.read",
    "ريديسدل_نص_ريدير": "redisdl.StringReader",
    "ريديسدل_نص_ريدير_سيند_كوماند": "redisdl.StringReader.send_command",
    "ريديسدل_نص_ريدير_هاندل_ريسبونس": "redisdl.StringReader.handle_response",
    "ريديسدل_هاش_ريدير": "redisdl.HashReader",
    "ريديسدل_هاش_ريدير_سيند_كوماند": "redisdl.HashReader.send_command",
    "ريديسدل_هاش_ريدير_هاندل_ريسبونس": "redisdl.HashReader.handle_response",
    "ريديسدل_ونكنون_نوع_خطأ": "redisdl.UnknownTypeError",
    "ريديسدل_يجسون_توب_ليفيل_عناصر": "redisdl.ijson_top_level_items",
}

REDIS_DUMP_LOAD_CONSTS = {
}

IMPORT_MODULES = ['redisdl']
IMPORT_CHECK = r"(?<![\w.])(?:redisdl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDIS_DUMP_LOAD_HELP = [
    "# redis_dump_load - مكتبة redisdl للغة APL",
]

_REDIS_DUMP_LOAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redis_dump_load_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDIS_DUMP_LOAD_CONSTS:
        return REDIS_DUMP_LOAD_CONSTS[word]
    if word in REDIS_DUMP_LOAD_FUNCS:
        return REDIS_DUMP_LOAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDIS_DUMP_LOAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDIS_DUMP_LOAD_TOKEN.sub(_redis_dump_load_replace, text)
