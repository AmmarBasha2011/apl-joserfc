Last updated: 2026-12-10

# مكتبة joserfc للغة APL

مكتبة joserfc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `joserfc`.

## التثبيت

```
عمار مكتبة تحميل joserfc
```

أو من داخل مشروعك:

```apl
استورد joserfc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `joserfc`، فلازم تكون متسطبة:

```
pip install joserfc
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 82، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوسيرفك_جو_ديكريبت_جسون` | `joserfc.jwe.decrypt_json` | دالة |
| `جوسيرفك_جو_ديكريبت_كومباكت` | `joserfc.jwe.decrypt_compact` | دالة |
| `جوسيرفك_جو_ينكريبت_جسون` | `joserfc.jwe.encrypt_json` | دالة |
| `جوسيرفك_جو_ينكريبت_كومباكت` | `joserfc.jwe.encrypt_compact` | دالة |
| `جوسيرفك_جوا_سيتوب_جو_الجوريثمس` | `joserfc.jwa.setup_jwe_algorithms` | دالة |
| `جوسيرفك_جوا_سيتوب_جوس_الجوريثمس` | `joserfc.jwa.setup_jws_algorithms` | دالة |
| `جوسيرفك_جوت_توكين` | `joserfc.jwt.Token` | دالة |
| `جوسيرفك_جوت_ديكود` | `joserfc.jwt.decode` | دالة |
| `جوسيرفك_جوت_ينكود` | `joserfc.jwt.encode` | دالة |
| `جوسيرفك_جوس_ديتاتش_كونتينت` | `joserfc.jws.detach_content` | دالة |
| `جوسيرفك_جوس_ديسيرياليز_جسون` | `joserfc.jws.deserialize_json` | دالة |
| `جوسيرفك_جوس_ديسيرياليز_كومباكت` | `joserfc.jws.deserialize_compact` | دالة |
| `جوسيرفك_جوس_سيرياليز_جسون` | `joserfc.jws.serialize_json` | دالة |
| `جوسيرفك_جوس_سيرياليز_كومباكت` | `joserfc.jws.serialize_compact` | دالة |
| `جوسيرفك_جوس_فاليدات_كومباكت` | `joserfc.jws.validate_compact` | دالة |
| `جوسيرفك_جوك_جويس_مفتاح` | `joserfc.jwk.guess_key` | دالة |
| `جوسيرفك_جوك_جويست_بروتوكول` | `joserfc.jwk.GuestProtocol` | دالة |
| `جوسيرفك_جوك_جويست_بروتوكول_ضبط_كيد` | `joserfc.jwk.GuestProtocol.set_kid` | دالة |
| `جوسيرفك_جوك_جويست_بروتوكول_هيديرس` | `joserfc.jwk.GuestProtocol.headers` | دالة |
| `جوسيرفك_جوك_جينيرات_مفتاح` | `joserfc.jwk.generate_key` | دالة |
| `جوسيرفك_جوك_يمبورت_مفتاح` | `joserfc.jwk.import_key` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل` | `joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ديكريبت_اجريد_وبون_مفتاح` | `joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.decrypt_agreed_upon_key` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ديكريبت_اجريد_وبون_مفتاح_ويث_تاج` | `joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.decrypt_agreed_upon_key_with_tag` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ينكريبت_اجريد_وبون_مفتاح` | `joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.encrypt_agreed_upon_key` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ECDH_1_PU_الج_موديل_ينكريبت_اجريد_وبون_مفتاح_ويث_تاج` | `joserfc.drafts.jwe_ecdh_1pu.ECDH1PUAlgModel.encrypt_agreed_upon_key_with_tag` | دالة |
| `جوسيرفك_درافتس_جو_يكده_1_بو_ريجيستير_يكده_1_بو` | `joserfc.drafts.jwe_ecdh_1pu.register_ecdh_1pu` | دالة |
| `جوسيرفك_ريجيستري_تشيك_ريجيستري_هيدير` | `joserfc.registry.check_registry_header` | دالة |
| `جوسيرفك_ريجيستري_تشيك_سوبورتيد_هيدير` | `joserfc.registry.check_supported_header` | دالة |
| `جوسيرفك_ريجيستري_تشيك_كريت_هيدير` | `joserfc.registry.check_crit_header` | دالة |
| `جوسيرفك_ريجيستري_ريجيكت_ونبروتيكتيد_كريت_هيدير` | `joserfc.registry.reject_unprotected_crit_header` | دالة |
| `جوسيرفك_ريجيستري_مفتاح_باراميتير` | `joserfc.registry.KeyParameter` | دالة |
| `جوسيرفك_ريجيستري_مفتاح_وبيراتيون` | `joserfc.registry.KeyOperation` | دالة |
| `جوسيرفك_ريجيستري_نوت_سوبورت` | `joserfc.registry.not_support` | دالة |
| `جوسيرفك_ريجيستري_هل_جوك` | `joserfc.registry.is_jwk` | دالة |
| `جوسيرفك_ريجيستري_هل_صحيح` | `joserfc.registry.is_int` | دالة |
| `جوسيرفك_ريجيستري_هل_قائمة_نص` | `joserfc.registry.is_list_str` | دالة |
| `جوسيرفك_ريجيستري_هل_منطقي` | `joserfc.registry.is_bool` | دالة |
| `جوسيرفك_ريجيستري_هل_نص` | `joserfc.registry.is_str` | دالة |
| `جوسيرفك_ريجيستري_هل_ورل` | `joserfc.registry.is_url` | دالة |
| `جوسيرفك_ريجيستري_هيدير_باراميتير` | `joserfc.registry.HeaderParameter` | دالة |
| `جوسيرفك_ريجيستري_ين_تشويسيس` | `joserfc.registry.in_choices` | دالة |
| `جوسيرفك_وتيل_أساس_64_إلى_صحيح` | `joserfc.util.base64_to_int` | دالة |
| `جوسيرفك_وتيل_إلى_بايتات` | `joserfc.util.to_bytes` | دالة |
| `جوسيرفك_وتيل_إلى_نص` | `joserfc.util.to_str` | دالة |
| `جوسيرفك_وتيل_جسون_ب_64_ديكود` | `joserfc.util.json_b64decode` | دالة |
| `جوسيرفك_وتيل_جسون_ب_64_ينكود` | `joserfc.util.json_b64encode` | دالة |
| `جوسيرفك_وتيل_صحيح_إلى_أساس_64` | `joserfc.util.int_to_base64` | دالة |
| `جوسيرفك_وتيل_ورلساف_ب_64_ديكود` | `joserfc.util.urlsafe_b64decode` | دالة |
| `جوسيرفك_وتيل_ورلساف_ب_64_ينكود` | `joserfc.util.urlsafe_b64encode` | دالة |
| `جوسيرفك_يرورس_باد_سيجناتور_خطأ` | `joserfc.errors.BadSignatureError` | دالة |
| `جوسيرفك_يرورس_جوس_خطأ` | `joserfc.errors.JoseError` | دالة |
| `جوسيرفك_يرورس_ديكود_خطأ` | `joserfc.errors.DecodeError` | دالة |
| `جوسيرفك_يرورس_سيكوريتي_وارنينج` | `joserfc.errors.SecurityWarning` | دالة |
| `جوسيرفك_يرورس_كليم_خطأ` | `joserfc.errors.ClaimError` | دالة |
| `جوسيرفك_يرورس_كونفليكت_الجوريثم_خطأ` | `joserfc.errors.ConflictAlgorithmError` | دالة |
| `جوسيرفك_يرورس_مفتاح_باراميتير_خطأ` | `joserfc.errors.KeyParameterError` | دالة |
| `جوسيرفك_يرورس_منتهي_توكين_خطأ` | `joserfc.errors.ExpiredTokenError` | دالة |
| `جوسيرفك_يرورس_ميسينج_الجوريثم_خطأ` | `joserfc.errors.MissingAlgorithmError` | دالة |
| `جوسيرفك_يرورس_ميسينج_كريت_هيدير_خطأ` | `joserfc.errors.MissingCritHeaderError` | دالة |
| `جوسيرفك_يرورس_ميسينج_كليم_خطأ` | `joserfc.errors.MissingClaimError` | دالة |
| `جوسيرفك_يرورس_ميسينج_مفتاح_خطأ` | `joserfc.errors.MissingKeyError` | دالة |
| `جوسيرفك_يرورس_ميسينج_مفتاح_نوع_خطأ` | `joserfc.errors.MissingKeyTypeError` | دالة |
| `جوسيرفك_يرورس_ميسينج_هيدير_خطأ` | `joserfc.errors.MissingHeaderError` | دالة |
| `جوسيرفك_يرورس_ميسينج_ينكريبتيون_خطأ` | `joserfc.errors.MissingEncryptionError` | دالة |
| `جوسيرفك_يرورس_ونسوبورتيد_الجوريثم_خطأ` | `joserfc.errors.UnsupportedAlgorithmError` | دالة |
| `جوسيرفك_يرورس_ونسوبورتيد_مفتاح_الجوريثم_خطأ` | `joserfc.errors.UnsupportedKeyAlgorithmError` | دالة |
| `جوسيرفك_يرورس_ونسوبورتيد_مفتاح_وبيراتيون_خطأ` | `joserfc.errors.UnsupportedKeyOperationError` | دالة |
| `جوسيرفك_يرورس_ونسوبورتيد_مفتاح_وس_خطأ` | `joserfc.errors.UnsupportedKeyUseError` | دالة |
| `جوسيرفك_يرورس_ونسوبورتيد_هيدير_خطأ` | `joserfc.errors.UnsupportedHeaderError` | دالة |
| `جوسيرفك_يرورس_يكسيديد_حجم_خطأ` | `joserfc.errors.ExceededSizeError` | دالة |
| `جوسيرفك_يرورس_ينسيكور_كليم_خطأ` | `joserfc.errors.InsecureClaimError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_بيلود_خطأ` | `joserfc.errors.InvalidPayloadError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_كليم_خطأ` | `joserfc.errors.InvalidClaimError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_مفتاح_طول_خطأ` | `joserfc.errors.InvalidKeyLengthError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_مفتاح_كورف_خطأ` | `joserfc.errors.InvalidKeyCurveError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_مفتاح_نوع_خطأ` | `joserfc.errors.InvalidKeyTypeError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_مفتاح_يد_خطأ` | `joserfc.errors.InvalidKeyIdError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_هيدير_قيمة_خطأ` | `joserfc.errors.InvalidHeaderValueError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_يكستشانج_مفتاح_خطأ` | `joserfc.errors.InvalidExchangeKeyError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_ينكريبتيد_مفتاح_خطأ` | `joserfc.errors.InvalidEncryptedKeyError` | دالة |
| `جوسيرفك_يرورس_ينفاليد_ينكريبتيون_الجوريثم_خطأ` | `joserfc.errors.InvalidEncryptionAlgorithmError` | دالة |
