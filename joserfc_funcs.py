"""مولّد تلقائياً — مكتبة joserfc لـ APL.

مكتبة joserfc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية joserfc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JOSERFC_FUNCS = {
    "جوسيرفك_جو_ديكريبت_جسون": "joserfc.jwe.decrypt_json",
    "جوسيرفك_جو_ديكريبت_كومباكت": "joserfc.jwe.decrypt_compact",
    "جوسيرفك_جو_ينكريبت_جسون": "joserfc.jwe.encrypt_json",
    "جوسيرفك_جو_ينكريبت_كومباكت": "joserfc.jwe.encrypt_compact",
    "جوسيرفك_جوا_سيتوب_جو_الجوريثمس": "joserfc.jwa.setup_jwe_algorithms",
    "جوسيرفك_جوا_سيتوب_جوس_الجوريثمس": "joserfc.jwa.setup_jws_algorithms",
    "جوسيرفك_جوت_توكين": "joserfc.jwt.Token",
    "جوسيرفك_جوت_ديكود": "joserfc.jwt.decode",
    "جوسيرفك_جوت_ينكود": "joserfc.jwt.encode",
    "جوسيرفك_جوس_ديتاتش_كونتينت": "joserfc.jws.detach_content",
    "جوسيرفك_جوس_ديسيرياليز_جسون": "joserfc.jws.deserialize_json",
    "جوسيرفك_جوس_ديسيرياليز_كومباكت": "joserfc.jws.deserialize_compact",
    "جوسيرفك_جوس_سيرياليز_جسون": "joserfc.jws.serialize_json",
    "جوسيرفك_جوس_سيرياليز_كومباكت": "joserfc.jws.serialize_compact",
    "جوسيرفك_جوس_فاليدات_كومباكت": "joserfc.jws.validate_compact",
    "جوسيرفك_جوك_جويس_مفتاح": "joserfc.jwk.guess_key",
    "جوسيرفك_جوك_جويست_بروتوكول": "joserfc.jwk.GuestProtocol",
    "جوسيرفك_جوك_جويست_بروتوكول_ضبط_كيد": "joserfc.jwk.GuestProtocol.set_kid",
    "جوسيرفك_جوك_جويست_بروتوكول_هيديرس": "joserfc.jwk.GuestProtocol.headers",
    "جوسيرفك_جوك_جينيرات_مفتاح": "joserfc.jwk.generate_key",
    "جوسيرفك_جوك_يمبورت_مفتاح": "joserfc.jwk.import_key",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل": "joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ديكريبت_اجريد_وبون_مفتاح": "joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.decrypt_agreed_upon_key",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ديكريبت_اجريد_وبون_مفتاح_ويث_تاج": "joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.decrypt_agreed_upon_key_with_tag",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ينكريبت_اجريد_وبون_مفتاح": "joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.encrypt_agreed_upon_key",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ينكريبت_اجريد_وبون_مفتاح_ويث_تاج": "joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.encrypt_agreed_upon_key_with_tag",
    "جوسيرفك_درافتس_جو_يكده_1_بو_ريجيستير_يكده_1_بو": "joserfc.drafts.jwe_ecdh_1pu.register_ecdh_1pu",
    "جوسيرفك_ريجيستري_تشيك_ريجيستري_هيدير": "joserfc.registry.check_registry_header",
    "جوسيرفك_ريجيستري_تشيك_سوبورتيد_هيدير": "joserfc.registry.check_supported_header",
    "جوسيرفك_ريجيستري_تشيك_كريت_هيدير": "joserfc.registry.check_crit_header",
    "جوسيرفك_ريجيستري_ريجيكت_ونبروتيكتيد_كريت_هيدير": "joserfc.registry.reject_unprotected_crit_header",
    "جوسيرفك_ريجيستري_مفتاح_باراميتير": "joserfc.registry.KeyParameter",
    "جوسيرفك_ريجيستري_مفتاح_وبيراتيون": "joserfc.registry.KeyOperation",
    "جوسيرفك_ريجيستري_نوت_سوبورت": "joserfc.registry.not_support",
    "جوسيرفك_ريجيستري_هل_جوك": "joserfc.registry.is_jwk",
    "جوسيرفك_ريجيستري_هل_صحيح": "joserfc.registry.is_int",
    "جوسيرفك_ريجيستري_هل_قائمة_نص": "joserfc.registry.is_list_str",
    "جوسيرفك_ريجيستري_هل_منطقي": "joserfc.registry.is_bool",
    "جوسيرفك_ريجيستري_هل_نص": "joserfc.registry.is_str",
    "جوسيرفك_ريجيستري_هل_ورل": "joserfc.registry.is_url",
    "جوسيرفك_ريجيستري_هيدير_باراميتير": "joserfc.registry.HeaderParameter",
    "جوسيرفك_ريجيستري_ين_تشويسيس": "joserfc.registry.in_choices",
    "جوسيرفك_وتيل_أساس_64_إلى_صحيح": "joserfc.util.base64_to_int",
    "جوسيرفك_وتيل_إلى_بايتات": "joserfc.util.to_bytes",
    "جوسيرفك_وتيل_إلى_نص": "joserfc.util.to_str",
    "جوسيرفك_وتيل_جسون_ب_64_ديكود": "joserfc.util.json_b64decode",
    "جوسيرفك_وتيل_جسون_ب_64_ينكود": "joserfc.util.json_b64encode",
    "جوسيرفك_وتيل_صحيح_إلى_أساس_64": "joserfc.util.int_to_base64",
    "جوسيرفك_وتيل_ورلساف_ب_64_ديكود": "joserfc.util.urlsafe_b64decode",
    "جوسيرفك_وتيل_ورلساف_ب_64_ينكود": "joserfc.util.urlsafe_b64encode",
    "جوسيرفك_يرورس_باد_سيجناتور_خطأ": "joserfc.errors.BadSignatureError",
    "جوسيرفك_يرورس_جوس_خطأ": "joserfc.errors.JoseError",
    "جوسيرفك_يرورس_ديكود_خطأ": "joserfc.errors.DecodeError",
    "جوسيرفك_يرورس_سيكوريتي_وارنينج": "joserfc.errors.SecurityWarning",
    "جوسيرفك_يرورس_كليم_خطأ": "joserfc.errors.ClaimError",
    "جوسيرفك_يرورس_كونفليكت_الجوريثم_خطأ": "joserfc.errors.ConflictAlgorithmError",
    "جوسيرفك_يرورس_مفتاح_باراميتير_خطأ": "joserfc.errors.KeyParameterError",
    "جوسيرفك_يرورس_منتهي_توكين_خطأ": "joserfc.errors.ExpiredTokenError",
    "جوسيرفك_يرورس_ميسينج_الجوريثم_خطأ": "joserfc.errors.MissingAlgorithmError",
    "جوسيرفك_يرورس_ميسينج_كريت_هيدير_خطأ": "joserfc.errors.MissingCritHeaderError",
    "جوسيرفك_يرورس_ميسينج_كليم_خطأ": "joserfc.errors.MissingClaimError",
    "جوسيرفك_يرورس_ميسينج_مفتاح_خطأ": "joserfc.errors.MissingKeyError",
    "جوسيرفك_يرورس_ميسينج_مفتاح_نوع_خطأ": "joserfc.errors.MissingKeyTypeError",
    "جوسيرفك_يرورس_ميسينج_هيدير_خطأ": "joserfc.errors.MissingHeaderError",
    "جوسيرفك_يرورس_ميسينج_ينكريبتيون_خطأ": "joserfc.errors.MissingEncryptionError",
    "جوسيرفك_يرورس_ونسوبورتيد_الجوريثم_خطأ": "joserfc.errors.UnsupportedAlgorithmError",
    "جوسيرفك_يرورس_ونسوبورتيد_مفتاح_الجوريثم_خطأ": "joserfc.errors.UnsupportedKeyAlgorithmError",
    "جوسيرفك_يرورس_ونسوبورتيد_مفتاح_وبيراتيون_خطأ": "joserfc.errors.UnsupportedKeyOperationError",
    "جوسيرفك_يرورس_ونسوبورتيد_مفتاح_وس_خطأ": "joserfc.errors.UnsupportedKeyUseError",
    "جوسيرفك_يرورس_ونسوبورتيد_هيدير_خطأ": "joserfc.errors.UnsupportedHeaderError",
    "جوسيرفك_يرورس_يكسيديد_حجم_خطأ": "joserfc.errors.ExceededSizeError",
    "جوسيرفك_يرورس_ينسيكور_كليم_خطأ": "joserfc.errors.InsecureClaimError",
    "جوسيرفك_يرورس_ينفاليد_بيلود_خطأ": "joserfc.errors.InvalidPayloadError",
    "جوسيرفك_يرورس_ينفاليد_كليم_خطأ": "joserfc.errors.InvalidClaimError",
    "جوسيرفك_يرورس_ينفاليد_مفتاح_طول_خطأ": "joserfc.errors.InvalidKeyLengthError",
    "جوسيرفك_يرورس_ينفاليد_مفتاح_كورف_خطأ": "joserfc.errors.InvalidKeyCurveError",
    "جوسيرفك_يرورس_ينفاليد_مفتاح_نوع_خطأ": "joserfc.errors.InvalidKeyTypeError",
    "جوسيرفك_يرورس_ينفاليد_مفتاح_يد_خطأ": "joserfc.errors.InvalidKeyIdError",
    "جوسيرفك_يرورس_ينفاليد_هيدير_قيمة_خطأ": "joserfc.errors.InvalidHeaderValueError",
    "جوسيرفك_يرورس_ينفاليد_يكستشانج_مفتاح_خطأ": "joserfc.errors.InvalidExchangeKeyError",
    "جوسيرفك_يرورس_ينفاليد_ينكريبتيد_مفتاح_خطأ": "joserfc.errors.InvalidEncryptedKeyError",
    "جوسيرفك_يرورس_ينفاليد_ينكريبتيون_الجوريثم_خطأ": "joserfc.errors.InvalidEncryptionAlgorithmError",
}

JOSERFC_CONSTS = {
}

IMPORT_MODULES = ['joserfc', 'joserfc.drafts.jwe_ecdh_1pu', 'joserfc.errors', 'joserfc.jwa', 'joserfc.jwe', 'joserfc.jwk', 'joserfc.jws', 'joserfc.jwt', 'joserfc.registry', 'joserfc.util']
IMPORT_CHECK = r"(?<![\w.])(?:joserfc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JOSERFC_HELP = [
    "# joserfc - مكتبة joserfc للغة APL",
]

_JOSERFC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _joserfc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JOSERFC_CONSTS:
        return JOSERFC_CONSTS[word]
    if word in JOSERFC_FUNCS:
        return JOSERFC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JOSERFC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JOSERFC_TOKEN.sub(_joserfc_replace, text)
