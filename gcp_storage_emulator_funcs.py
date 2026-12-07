"""مولّد تلقائياً — مكتبة gcp_storage_emulator لـ APL.

مكتبة gcp_storage_emulator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gcp_storage_emulator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCP_STORAGE_EMULATOR_FUNCS = {
    "جكب_ستوراج_يمولاتور_جكس_جلوب_جكس_جلوب_طابق": "gcp_storage_emulator.gcs_glob.gcs_glob_match",
    "جكب_ستوراج_يمولاتور_جكس_جلوب_يكسباند_براسيس": "gcp_storage_emulator.gcs_glob.expand_braces",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج": "gcp_storage_emulator.storage.Storage",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_أضف_إلى_ريسومابل_وبلود": "gcp_storage_emulator.storage.Storage.add_to_resumable_upload",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_إنشاء_بوكيت": "gcp_storage_emulator.storage.Storage.create_bucket",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_إنشاء_ريسومابل_وبلود": "gcp_storage_emulator.storage.Storage.create_resumable_upload",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_إنشاء_ملف": "gcp_storage_emulator.storage.Storage.create_file",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_احذف_بوكيت": "gcp_storage_emulator.storage.Storage.delete_bucket",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_احذف_ريسومابل_ملف_وبج": "gcp_storage_emulator.storage.Storage.delete_resumable_file_obj",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_احذف_ملف": "gcp_storage_emulator.storage.Storage.delete_file",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_باتش_وبجيكت": "gcp_storage_emulator.storage.Storage.patch_object",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_بوكيت": "gcp_storage_emulator.storage.Storage.get_bucket",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_بوكيت_يام_بوليسي": "gcp_storage_emulator.storage.Storage.get_bucket_iam_policy",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ريسومابل_بيت_عدد": "gcp_storage_emulator.storage.Storage.get_resumable_byte_count",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ريسومابل_ملف_وبج": "gcp_storage_emulator.storage.Storage.get_resumable_file_obj",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ستوراج_أساس": "gcp_storage_emulator.storage.Storage.get_storage_base",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_سوفت_ديليتيد_ملف": "gcp_storage_emulator.storage.Storage.get_soft_deleted_file",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_سوفت_ديليتيد_ملف_وبج": "gcp_storage_emulator.storage.Storage.get_soft_deleted_file_obj",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ملف": "gcp_storage_emulator.storage.Storage.get_file",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ملف_قائمة": "gcp_storage_emulator.storage.Storage.get_file_list",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_جلب_ملف_وبج": "gcp_storage_emulator.storage.Storage.get_file_obj",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_ريستور_سوفت_ديليتيد_ملف": "gcp_storage_emulator.storage.Storage.restore_soft_deleted_file",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_ساف_يد": "gcp_storage_emulator.storage.Storage.safe_id",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_ضبط_بوكيت_يام_بوليسي": "gcp_storage_emulator.storage.Storage.set_bucket_iam_policy",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_ويب": "gcp_storage_emulator.storage.Storage.wipe",
    "جكب_ستوراج_يمولاتور_سيرفير_API_ثريد": "gcp_storage_emulator.server.APIThread",
    "جكب_ستوراج_يمولاتور_سيرفير_API_ثريد_اربط": "gcp_storage_emulator.server.APIThread.join",
    "جكب_ستوراج_يمولاتور_سيرفير_API_ثريد_شغّل": "gcp_storage_emulator.server.APIThread.run",
    "جكب_ستوراج_يمولاتور_سيرفير_إنشاء_سيرفير": "gcp_storage_emulator.server.create_server",
    "جكب_ستوراج_يمولاتور_سيرفير_راوتير": "gcp_storage_emulator.server.Router",
    "جكب_ستوراج_يمولاتور_سيرفير_راوتير_هاندل": "gcp_storage_emulator.server.Router.handle",
    "جكب_ستوراج_يمولاتور_سيرفير_ريسبونس": "gcp_storage_emulator.server.Response",
    "جكب_ستوراج_يمولاتور_سيرفير_ريسبونس_أغلق": "gcp_storage_emulator.server.Response.close",
    "جكب_ستوراج_يمولاتور_سيرفير_ريسبونس_اكتب": "gcp_storage_emulator.server.Response.write",
    "جكب_ستوراج_يمولاتور_سيرفير_ريسبونس_اكتب_ملف": "gcp_storage_emulator.server.Response.write_file",
    "جكب_ستوراج_يمولاتور_سيرفير_ريسبونس_جسون": "gcp_storage_emulator.server.Response.json",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست": "gcp_storage_emulator.server.Request",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_جلب_هيدير": "gcp_storage_emulator.server.Request.get_header",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_ضبط_طابق": "gcp_storage_emulator.server.Request.set_match",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير": "gcp_storage_emulator.server.RequestHandler",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_دو_GET": "gcp_storage_emulator.server.RequestHandler.do_GET",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_دو_PATCH": "gcp_storage_emulator.server.RequestHandler.do_PATCH",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_دو_POST": "gcp_storage_emulator.server.RequestHandler.do_POST",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_دو_PUT": "gcp_storage_emulator.server.RequestHandler.do_PUT",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_دو_احذف": "gcp_storage_emulator.server.RequestHandler.do_DELETE",
    "جكب_ستوراج_يمولاتور_سيرفير_ريكويست_هاندلير_سجل_ميساج": "gcp_storage_emulator.server.RequestHandler.log_message",
    "جكب_ستوراج_يمولاتور_سيرفير_سيرفير": "gcp_storage_emulator.server.Server",
    "جكب_ستوراج_يمولاتور_سيرفير_سيرفير_إيقاف": "gcp_storage_emulator.server.Server.stop",
    "جكب_ستوراج_يمولاتور_سيرفير_سيرفير_بدء": "gcp_storage_emulator.server.Server.start",
    "جكب_ستوراج_يمولاتور_سيرفير_سيرفير_شغّل": "gcp_storage_emulator.server.Server.run",
    "جكب_ستوراج_يمولاتور_سيرفير_سيرفير_ويب": "gcp_storage_emulator.server.Server.wipe",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_أدرج": "gcp_storage_emulator.handlers.buckets.insert",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_إنشاء_بوكيت": "gcp_storage_emulator.handlers.buckets.create_bucket",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_احذف": "gcp_storage_emulator.handlers.buckets.delete",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_افتراضي_وبجيكت_اكل_قائمة": "gcp_storage_emulator.handlers.buckets.default_object_acl_list",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_اكل_قائمة": "gcp_storage_emulator.handlers.buckets.acl_list",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_باتش": "gcp_storage_emulator.handlers.buckets.patch",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_تيست_يام_بيرميسيونس": "gcp_storage_emulator.handlers.buckets.test_iam_permissions",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_جلب": "gcp_storage_emulator.handlers.buckets.get",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_جلب_يام_بوليسي": "gcp_storage_emulator.handlers.buckets.get_iam_policy",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_ضبط_يام_بوليسي": "gcp_storage_emulator.handlers.buckets.set_iam_policy",
    "جكب_ستوراج_يمولاتور_هاندليرس_بوكيتس_لس": "gcp_storage_emulator.handlers.buckets.ls",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_أدرج": "gcp_storage_emulator.handlers.objects.insert",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_احذف": "gcp_storage_emulator.handlers.objects.delete",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_اكل_قائمة": "gcp_storage_emulator.handlers.objects.acl_list",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_انسخ": "gcp_storage_emulator.handlers.objects.copy",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_باتش": "gcp_storage_emulator.handlers.objects.batch",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_باتش_2": "gcp_storage_emulator.handlers.objects.patch",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_جلب": "gcp_storage_emulator.handlers.objects.get",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_جوجل_HTTP_ستاتوس": "gcp_storage_emulator.handlers.objects.GoogleHTTPStatus",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_دونلود": "gcp_storage_emulator.handlers.objects.download",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_ريستور": "gcp_storage_emulator.handlers.objects.restore",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_ريوريت": "gcp_storage_emulator.handlers.objects.rewrite",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_كسمل_وبلود": "gcp_storage_emulator.handlers.objects.xml_upload",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_كومبوس": "gcp_storage_emulator.handlers.objects.compose",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_لس": "gcp_storage_emulator.handlers.objects.ls",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_وبلود_بارتيال": "gcp_storage_emulator.handlers.objects.upload_partial",
    "جكب_ستوراج_يمولاتور_يكسيبتيونس_باد_ريكويست": "gcp_storage_emulator.exceptions.BadRequest",
    "جكب_ستوراج_يمولاتور_يكسيبتيونس_كونفليكت": "gcp_storage_emulator.exceptions.Conflict",
    "جكب_ستوراج_يمولاتور_يكسيبتيونس_نوت_فاوند": "gcp_storage_emulator.exceptions.NotFound",
}

GCP_STORAGE_EMULATOR_CONSTS = {
    "جكب_ستوراج_يمولاتور_ستوراج_SOFT_احذف_DIR": "gcp_storage_emulator.storage.SOFT_DELETE_DIR",
    "جكب_ستوراج_يمولاتور_ستوراج_افتراضي_SOFT_احذف_ريتينتيون_ثوانٍ": "gcp_storage_emulator.storage.DEFAULT_SOFT_DELETE_RETENTION_SECONDS",
    "جكب_ستوراج_يمولاتور_ستوراج_افتراضي_بروجيكت_رقم": "gcp_storage_emulator.storage.DEFAULT_PROJECT_NUMBER",
    "جكب_ستوراج_يمولاتور_ستوراج_ريسومابل_DIR": "gcp_storage_emulator.storage.RESUMABLE_DIR",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_BASE": "gcp_storage_emulator.storage.STORAGE_BASE",
    "جكب_ستوراج_يمولاتور_ستوراج_ستوراج_DIR": "gcp_storage_emulator.storage.STORAGE_DIR",
    "جكب_ستوراج_يمولاتور_سيتينجس_API_يندبوينت": "gcp_storage_emulator.settings.API_ENDPOINT",
    "جكب_ستوراج_يمولاتور_سيتينجس_BATCH_API_يندبوينت": "gcp_storage_emulator.settings.BATCH_API_ENDPOINT",
    "جكب_ستوراج_يمولاتور_سيتينجس_افتراضي_بروجيكت_رقم": "gcp_storage_emulator.settings.DEFAULT_PROJECT_NUMBER",
    "جكب_ستوراج_يمولاتور_سيتينجس_دونلود_API_يندبوينت": "gcp_storage_emulator.settings.DOWNLOAD_API_ENDPOINT",
    "جكب_ستوراج_يمولاتور_سيتينجس_ستوراج_BASE": "gcp_storage_emulator.settings.STORAGE_BASE",
    "جكب_ستوراج_يمولاتور_سيتينجس_ستوراج_DIR": "gcp_storage_emulator.settings.STORAGE_DIR",
    "جكب_ستوراج_يمولاتور_سيتينجس_وبلود_API_يندبوينت": "gcp_storage_emulator.settings.UPLOAD_API_ENDPOINT",
    "جكب_ستوراج_يمولاتور_سيرفير_GET": "gcp_storage_emulator.server.GET",
    "جكب_ستوراج_يمولاتور_سيرفير_PATCH": "gcp_storage_emulator.server.PATCH",
    "جكب_ستوراج_يمولاتور_سيرفير_POST": "gcp_storage_emulator.server.POST",
    "جكب_ستوراج_يمولاتور_سيرفير_PUT": "gcp_storage_emulator.server.PUT",
    "جكب_ستوراج_يمولاتور_سيرفير_احذف": "gcp_storage_emulator.server.DELETE",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_MD5_تشيكسوم_ERROR": "gcp_storage_emulator.handlers.objects.MD5_CHECKSUM_ERROR",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_جوجل_HTTP_ستاتوس_ريسوم_ينكومبليت": "gcp_storage_emulator.handlers.objects.GoogleHTTPStatus.RESUME_INCOMPLETE",
    "جكب_ستوراج_يمولاتور_هاندليرس_وبجيكتس_كرك32ك_تشيكسوم_ERROR": "gcp_storage_emulator.handlers.objects.CRC32C_CHECKSUM_ERROR",
}

IMPORT_MODULES = ['gcp_storage_emulator', 'gcp_storage_emulator.exceptions', 'gcp_storage_emulator.gcs_glob', 'gcp_storage_emulator.handlers.buckets', 'gcp_storage_emulator.handlers.objects', 'gcp_storage_emulator.server', 'gcp_storage_emulator.settings', 'gcp_storage_emulator.storage']
IMPORT_CHECK = r"(?<![\w.])(?:gcp_storage_emulator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCP_STORAGE_EMULATOR_HELP = [
    "# gcp_storage_emulator - مكتبة gcp_storage_emulator للغة APL",
]

_GCP_STORAGE_EMULATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcp_storage_emulator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCP_STORAGE_EMULATOR_CONSTS:
        return GCP_STORAGE_EMULATOR_CONSTS[word]
    if word in GCP_STORAGE_EMULATOR_FUNCS:
        return GCP_STORAGE_EMULATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCP_STORAGE_EMULATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCP_STORAGE_EMULATOR_TOKEN.sub(_gcp_storage_emulator_replace, text)
