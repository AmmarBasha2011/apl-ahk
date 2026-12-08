"""مولّد تلقائياً — مكتبة ahk لـ APL.

مكتبة ahk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ahk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AHK_FUNCS = {
    "اهك_ديريكتيفيس_أقصى_ثريدس": "ahk.directives.MaxThreads",
    "اهك_ديريكتيفيس_أقصى_ثريدس_بوفير": "ahk.directives.MaxThreadsBuffer",
    "اهك_ديريكتيفيس_أقصى_ثريدس_بير_هوتكي": "ahk.directives.MaxThreadsPerHotkey",
    "اهك_ديريكتيفيس_أقصى_ميم": "ahk.directives.MaxMem",
    "اهك_ديريكتيفيس_أقصى_هوتكيس_بير_ينتيرفال": "ahk.directives.MaxHotkeysPerInterval",
    "اهك_ديريكتيفيس_الو_سام_سطر_كومينتس": "ahk.directives.AllowSameLineComments",
    "اهك_ديريكتيفيس_تضمين": "ahk.directives.Include",
    "اهك_ديريكتيفيس_تضمين_اجين": "ahk.directives.IncludeAgain",
    "اهك_ديريكتيفيس_خطأ_ستد_اوت": "ahk.directives.ErrorStdOut",
    "اهك_ديريكتيفيس_ديريكتيف": "ahk.directives.Directive",
    "اهك_ديريكتيفيس_ديريكتيف_ميتا": "ahk.directives.DirectiveMeta",
    "اهك_ديريكتيفيس_كليبورد_مهلة": "ahk.directives.ClipboardTimeout",
    "اهك_ديريكتيفيس_مفتاح_هيستوري": "ahk.directives.KeyHistory",
    "اهك_ديريكتيفيس_مينو_ماسك_مفتاح": "ahk.directives.MenuMaskKey",
    "اهك_ديريكتيفيس_نو_تري_يكون": "ahk.directives.NoTrayIcon",
    "اهك_ديريكتيفيس_هوت_مفتاح_موديفير_مهلة": "ahk.directives.HotKeyModifierTimeout",
    "اهك_ديريكتيفيس_هوت_مفتاح_ينتيرفال": "ahk.directives.HotKeyInterval",
    "اهك_ديريكتيفيس_وارن": "ahk.directives.Warn",
    "اهك_ديريكتيفيس_وس_هوك": "ahk.directives.UseHook",
    "اهك_ديريكتيفيس_وين_فعّل_فورك": "ahk.directives.WinActivateForce",
    "اهك_ديريكتيفيس_ينبوت_ليفيل": "ahk.directives.InputLevel",
    "اهك_ديريكتيفيس_ينستال_كيبد_هوك": "ahk.directives.InstallKeybdHook",
    "اهك_ديريكتيفيس_ينستال_ماوس_هوك": "ahk.directives.InstallMouseHook",
    "اهك_مفاتيح_KEYS": "ahk.keys.KEYS",
    "اهك_مفاتيح_سترينجابل": "ahk.keys.Stringable",
    "اهك_مفاتيح_مفتاح": "ahk.keys.Key",
    "اهك_مفاتيح_مفتاح_كومبو": "ahk.keys.KeyCombo",
    "اهك_مفاتيح_مفتاح_موديفير": "ahk.keys.KeyModifier",
    "اهك_ميساج_B_64_بيناري_ريسبونس_ميساج": "ahk.message.B64BinaryResponseMessage",
    "اهك_ميساج_B_64_بيناري_ريسبونس_ميساج_ونباك": "ahk.message.B64BinaryResponseMessage.unpack",
    "اهك_ميساج_استثناء_ريسبونس_ميساج": "ahk.message.ExceptionResponseMessage",
    "اهك_ميساج_استثناء_ريسبونس_ميساج_ونباك": "ahk.message.ExceptionResponseMessage.unpack",
    "اهك_ميساج_اوت_من_ميساج_أنواع": "ahk.message.OutOfMessageTypes",
    "اهك_ميساج_بايتات_سطر_ريدابل": "ahk.message.BytesLineReadable",
    "اهك_ميساج_بايتات_سطر_ريدابل_ريدلين": "ahk.message.BytesLineReadable.readline",
    "اهك_ميساج_بوسيتيون_ريسبونس_ميساج": "ahk.message.PositionResponseMessage",
    "اهك_ميساج_بوسيتيون_ريسبونس_ميساج_ونباك": "ahk.message.PositionResponseMessage.unpack",
    "اهك_ميساج_بولين_ريسبونس_ميساج": "ahk.message.BooleanResponseMessage",
    "اهك_ميساج_بولين_ريسبونس_ميساج_ونباك": "ahk.message.BooleanResponseMessage.unpack",
    "اهك_ميساج_توم_جينيراتور": "ahk.message.tom_generator",
    "اهك_ميساج_ريسبونس_ميساج": "ahk.message.ResponseMessage",
    "اهك_ميساج_ريسبونس_ميساج_إلى_بايتات": "ahk.message.ResponseMessage.to_bytes",
    "اهك_ميساج_ريسبونس_ميساج_فروم_بايتات": "ahk.message.ResponseMessage.from_bytes",
    "اهك_ميساج_ريسبونس_ميساج_فقن": "ahk.message.ResponseMessage.fqn",
    "اهك_ميساج_ريسبونس_ميساج_ونباك": "ahk.message.ResponseMessage.unpack",
    "اهك_ميساج_ريكويست_ميساج": "ahk.message.RequestMessage",
    "اهك_ميساج_ريكويست_ميساج_فورمات": "ahk.message.RequestMessage.format",
    "اهك_ميساج_صف_ريسبونس_ميساج": "ahk.message.TupleResponseMessage",
    "اهك_ميساج_صف_ريسبونس_ميساج_ونباك": "ahk.message.TupleResponseMessage.unpack",
    "اهك_ميساج_عشري_ريسبونس_ميساج": "ahk.message.FloatResponseMessage",
    "اهك_ميساج_عشري_ريسبونس_ميساج_ونباك": "ahk.message.FloatResponseMessage.unpack",
    "اهك_ميساج_كوردينات_ريسبونس_ميساج": "ahk.message.CoordinateResponseMessage",
    "اهك_ميساج_كوردينات_ريسبونس_ميساج_ونباك": "ahk.message.CoordinateResponseMessage.unpack",
    "اهك_ميساج_مهلة_ريسبونس_ميساج": "ahk.message.TimeoutResponseMessage",
    "اهك_ميساج_نافذة_ريسبونس_ميساج": "ahk.message.WindowResponseMessage",
    "اهك_ميساج_نافذة_ريسبونس_ميساج_ونباك": "ahk.message.WindowResponseMessage.unpack",
    "اهك_ميساج_نافذة_قائمة_ريسبونس_ميساج": "ahk.message.WindowListResponseMessage",
    "اهك_ميساج_نافذة_قائمة_ريسبونس_ميساج_ونباك": "ahk.message.WindowListResponseMessage.unpack",
    "اهك_ميساج_نافذة_كونترول_قائمة_ريسبونس_ميساج": "ahk.message.WindowControlListResponseMessage",
    "اهك_ميساج_نافذة_كونترول_قائمة_ريسبونس_ميساج_ونباك": "ahk.message.WindowControlListResponseMessage.unpack",
    "اهك_ميساج_نص_ريسبونس_ميساج": "ahk.message.StringResponseMessage",
    "اهك_ميساج_نص_ريسبونس_ميساج_ونباك": "ahk.message.StringResponseMessage.unpack",
    "اهك_ميساج_نو_قيمة_ريسبونس_ميساج": "ahk.message.NoValueResponseMessage",
    "اهك_ميساج_نو_قيمة_ريسبونس_ميساج_ونباك": "ahk.message.NoValueResponseMessage.unpack",
    "اهك_ميساج_هل_نافذة_كونترول_قائمة_ريسبونس": "ahk.message.is_window_control_list_response",
    "اهك_ميساج_هل_وينجيت_ريسبونس_نوع": "ahk.message.is_winget_response_type",
    "اهك_ميساج_ينتيجير_ريسبونس_ميساج": "ahk.message.IntegerResponseMessage",
    "اهك_ميساج_ينتيجير_ريسبونس_ميساج_ونباك": "ahk.message.IntegerResponseMessage.unpack",
    "اهك_يكستينسيونس_يكستينسيون": "ahk.extensions.Extension",
    "اهك_يكستينسيونس_يكستينسيون_ريجيستير": "ahk.extensions.Extension.register",
    "اهك_يكستينسيونس_يكستينسيون_ريجيستير_ميثود": "ahk.extensions.Extension.register_method",
    "اهك_يكستينسيونس_يكستينسيون_ريجيستير_نافذة_ميثود": "ahk.extensions.Extension.register_window_method",
    "اهك_يكسيبتيونس_AHK_أساس_استثناء": "ahk.exceptions.AHKBaseException",
    "اهك_يكسيبتيونس_AHK_بروتوكول_خطأ": "ahk.exceptions.AHKProtocolError",
    "اهك_يكسيبتيونس_AHK_يكسيكوتيون_استثناء": "ahk.exceptions.AHKExecutionException",
    "اهك_يكسيبتيونس_اهك_يكسيكوتابل_نوت_فاوند_خطأ": "ahk.exceptions.AhkExecutableNotFoundError",
    "اهك_يكسيبتيونس_نافذة_نوت_فاوند_استثناء": "ahk.exceptions.WindowNotFoundException",
}

AHK_CONSTS = {
    "اهك_ميساج_TYPE_تشيكينج": "ahk.message.TYPE_CHECKING",
}

IMPORT_MODULES = ['ahk', 'ahk.directives', 'ahk.exceptions', 'ahk.extensions', 'ahk.keys', 'ahk.message']
IMPORT_CHECK = r"(?<![\w.])(?:ahk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AHK_HELP = [
    "# ahk - مكتبة ahk للغة APL",
]

_AHK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ahk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AHK_CONSTS:
        return AHK_CONSTS[word]
    if word in AHK_FUNCS:
        return AHK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AHK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AHK_TOKEN.sub(_ahk_replace, text)
