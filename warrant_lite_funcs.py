"""مولّد تلقائياً — مكتبة warrant_lite لـ APL.

مكتبة warrant_lite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية warrant_lite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WARRANT_LITE_FUNCS = {
    "وارانت_ليت_توكين_فيريفيكاتيون_استثناء": "warrant_lite.TokenVerificationException",
    "وارانت_ليت_تيمب_لغة": "warrant_lite.temp_locale",
    "وارانت_ليت_جلب_عشوائي": "warrant_lite.get_random",
    "وارانت_ليت_حشو_هيكس": "warrant_lite.pad_hex",
    "وارانت_ليت_فورك_تشانج_باسورد_استثناء": "warrant_lite.ForceChangePasswordException",
    "وارانت_ليت_كالكولات_و": "warrant_lite.calculate_u",
    "وارانت_ليت_كومبوت_هكدف": "warrant_lite.compute_hkdf",
    "وارانت_ليت_لونج_إلى_هيكس": "warrant_lite.long_to_hex",
    "وارانت_ليت_هاش_شا_256": "warrant_lite.hash_sha256",
    "وارانت_ليت_هيكس_إلى_لونج": "warrant_lite.hex_to_long",
    "وارانت_ليت_هيكس_هاش": "warrant_lite.hex_hash",
    "وارانت_ليت_وارانت_ليت": "warrant_lite.WarrantLite",
    "وارانت_ليت_وارانت_ليت_اوثينتيكات_وسير": "warrant_lite.WarrantLite.authenticate_user",
    "وارانت_ليت_وارانت_ليت_بروسيس_تشالينج": "warrant_lite.WarrantLite.process_challenge",
    "وارانت_ليت_وارانت_ليت_جلب_اوث_بارامس": "warrant_lite.WarrantLite.get_auth_params",
    "وارانت_ليت_وارانت_ليت_جلب_باسورد_اوثينتيكاتيون_مفتاح": "warrant_lite.WarrantLite.get_password_authentication_key",
    "وارانت_ليت_وارانت_ليت_جلب_سيكريت_هاش": "warrant_lite.WarrantLite.get_secret_hash",
    "وارانت_ليت_وارانت_ليت_جلب_مفاتيح": "warrant_lite.WarrantLite.get_keys",
    "وارانت_ليت_وارانت_ليت_جلب_مفتاح": "warrant_lite.WarrantLite.get_key",
    "وارانت_ليت_وارانت_ليت_جينيرات_عشوائي_سمال_ا": "warrant_lite.WarrantLite.generate_random_small_a",
    "وارانت_ليت_وارانت_ليت_ضبط_جديد_باسورد_تشالينج": "warrant_lite.WarrantLite.set_new_password_challenge",
    "وارانت_ليت_وارانت_ليت_فيريفي_توكين": "warrant_lite.WarrantLite.verify_token",
    "وارانت_ليت_وارانت_ليت_كالكولات_ا": "warrant_lite.WarrantLite.calculate_a",
}

WARRANT_LITE_CONSTS = {
    "وارانت_ليت_وارانت_ليت_NEW_باسورد_ريكويريد_تشالينج": "warrant_lite.WarrantLite.NEW_PASSWORD_REQUIRED_CHALLENGE",
    "وارانت_ليت_وارانت_ليت_باسورد_فيريفير_تشالينج": "warrant_lite.WarrantLite.PASSWORD_VERIFIER_CHALLENGE",
}

IMPORT_MODULES = ['warrant_lite']
IMPORT_CHECK = r"(?<![\w.])(?:warrant_lite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WARRANT_LITE_HELP = [
    "# warrant_lite - مكتبة warrant_lite للغة APL",
]

_WARRANT_LITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _warrant_lite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WARRANT_LITE_CONSTS:
        return WARRANT_LITE_CONSTS[word]
    if word in WARRANT_LITE_FUNCS:
        return WARRANT_LITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WARRANT_LITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WARRANT_LITE_TOKEN.sub(_warrant_lite_replace, text)
