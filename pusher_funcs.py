"""مولّد تلقائياً — مكتبة pusher لـ APL.

مكتبة pusher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pusher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUSHER_FUNCS = {
    "بوشير_اوثينتيكاتيون_كلينت_اوثينتيكاتيون_كلينت": "pusher.authentication_client.AuthenticationClient",
    "بوشير_اوثينتيكاتيون_كلينت_اوثينتيكاتيون_كلينت_اوثينتيكات": "pusher.authentication_client.AuthenticationClient.authenticate",
    "بوشير_اوثينتيكاتيون_كلينت_اوثينتيكاتيون_كلينت_اوثينتيكات_وسير": "pusher.authentication_client.AuthenticationClient.authenticate_user",
    "بوشير_اوثينتيكاتيون_كلينت_اوثينتيكاتيون_كلينت_فاليدات_ويبهوك": "pusher.authentication_client.AuthenticationClient.validate_webhook",
    "بوشير_بوشير_بوشير": "pusher.pusher.Pusher",
    "بوشير_بوشير_بوشير_اوثينتيكات": "pusher.pusher.Pusher.authenticate",
    "بوشير_بوشير_بوشير_اوثينتيكات_وسير": "pusher.pusher.Pusher.authenticate_user",
    "بوشير_بوشير_بوشير_تريجير": "pusher.pusher.Pusher.trigger",
    "بوشير_بوشير_بوشير_تريجير_باتش": "pusher.pusher.Pusher.trigger_batch",
    "بوشير_بوشير_بوشير_تشانيل_معلومات": "pusher.pusher.Pusher.channel_info",
    "بوشير_بوشير_بوشير_تشانيلس_معلومات": "pusher.pusher.Pusher.channels_info",
    "بوشير_بوشير_بوشير_تيرمينات_وسير_كونيكتيونس": "pusher.pusher.Pusher.terminate_user_connections",
    "بوشير_بوشير_بوشير_سيند_إلى_وسير": "pusher.pusher.Pusher.send_to_user",
    "بوشير_بوشير_بوشير_فاليدات_ويبهوك": "pusher.pusher.Pusher.validate_webhook",
    "بوشير_بوشير_بوشير_فروم_ورل": "pusher.pusher.Pusher.from_url",
    "بوشير_بوشير_بوشير_فروم_ينف": "pusher.pusher.Pusher.from_env",
    "بوشير_بوشير_بوشير_وسيرس_معلومات": "pusher.pusher.Pusher.users_info",
    "بوشير_بوشير_كلينت_بوشير_كلينت": "pusher.pusher_client.PusherClient",
    "بوشير_تورنادو_تورنادو_باكيند": "pusher.tornado.TornadoBackend",
    "بوشير_تورنادو_تورنادو_باكيند_سيند_ريكويست": "pusher.tornado.TornadoBackend.send_request",
    "بوشير_ريكويستس_ريكويستس_باكيند": "pusher.requests.RequestsBackend",
    "بوشير_ريكويستس_ريكويستس_باكيند_سيند_ريكويست": "pusher.requests.RequestsBackend.send_request",
    "بوشير_سيجناتور_سيجن": "pusher.signature.sign",
    "بوشير_سيجناتور_فيريفي": "pusher.signature.verify",
    "بوشير_كريبتو_بارس_ماستير_مفتاح": "pusher.crypto.parse_master_key",
    "بوشير_كريبتو_جينيرات_شاريد_سيكريت": "pusher.crypto.generate_shared_secret",
    "بوشير_كريبتو_هل_ينكريبتيد_تشانيل": "pusher.crypto.is_encrypted_channel",
    "بوشير_كريبتو_ينكريبت": "pusher.crypto.encrypt",
    "بوشير_كلينت_كلينت": "pusher.client.Client",
    "بوشير_هتب_بروسيس_ريسبونس": "pusher.http.process_response",
    "بوشير_هتب_ريكويست": "pusher.http.Request",
    "بوشير_هتب_ريكويست_ميثود": "pusher.http.RequestMethod",
    "بوشير_هتب_ريكويست_ميثود_2": "pusher.http.request_method",
    "بوشير_هتب_ريكويست_ميثود_ماك_ريكويست": "pusher.http.RequestMethod.make_request",
    "بوشير_هتب_ماك_كويري_نص": "pusher.http.make_query_string",
    "بوشير_وتيل_اربط_اتريبوتيس": "pusher.util.join_attributes",
    "بوشير_وتيل_بيانات_إلى_نص": "pusher.util.data_to_string",
    "بوشير_وتيل_دوك_نص": "pusher.util.doc_string",
    "بوشير_وتيل_فاليدات_تشانيل": "pusher.util.validate_channel",
    "بوشير_وتيل_فاليدات_سوكيت_يد": "pusher.util.validate_socket_id",
    "بوشير_وتيل_فاليدات_وسير_بيانات": "pusher.util.validate_user_data",
    "بوشير_وتيل_فاليدات_وسير_يد": "pusher.util.validate_user_id",
    "بوشير_وتيل_هل_أساس_64": "pusher.util.is_base64",
    "بوشير_وتيل_ينسور_بيناري": "pusher.util.ensure_binary",
    "بوشير_وتيل_ينسور_نص": "pusher.util.ensure_text",
    "بوشير_يرورس_بوشير_باد_اوث": "pusher.errors.PusherBadAuth",
    "بوشير_يرورس_بوشير_باد_ريكويست": "pusher.errors.PusherBadRequest",
    "بوشير_يرورس_بوشير_باد_ستاتوس": "pusher.errors.PusherBadStatus",
    "بوشير_يرورس_بوشير_خطأ": "pusher.errors.PusherError",
    "بوشير_يرورس_بوشير_فوربيدين": "pusher.errors.PusherForbidden",
    "بوشير_يوهتب_اسينك_IO_باكيند": "pusher.aiohttp.AsyncIOBackend",
    "بوشير_يوهتب_اسينك_IO_باكيند_سيند_ريكويست": "pusher.aiohttp.AsyncIOBackend.send_request",
}

PUSHER_CONSTS = {
    "بوشير_اوثينتيكاتيون_كلينت_GET": "pusher.authentication_client.GET",
    "بوشير_اوثينتيكاتيون_كلينت_POST": "pusher.authentication_client.POST",
    "بوشير_اوثينتيكاتيون_كلينت_ينكريبتيد_بريفيكس": "pusher.authentication_client.ENCRYPTED_PREFIX",
    "بوشير_بوشير_كلينت_GET": "pusher.pusher_client.GET",
    "بوشير_بوشير_كلينت_POST": "pusher.pusher_client.POST",
    "بوشير_بوشير_كلينت_ينكريبتيد_بريفيكس": "pusher.pusher_client.ENCRYPTED_PREFIX",
    "بوشير_ريكويستس_CERT_PATH": "pusher.requests.CERT_PATH",
    "بوشير_فيرسيون_فيرسيون": "pusher.version.VERSION",
    "بوشير_كريبتو_ينكريبتيد_بريفيكس": "pusher.crypto.ENCRYPTED_PREFIX",
    "بوشير_هتب_GET": "pusher.http.GET",
    "بوشير_هتب_POST": "pusher.http.POST",
    "بوشير_هتب_PUT": "pusher.http.PUT",
    "بوشير_هتب_احذف": "pusher.http.DELETE",
    "بوشير_هتب_فيرسيون": "pusher.http.VERSION",
    "بوشير_وتيل_سيرفير_TO_USER_بريفيكس": "pusher.util.SERVER_TO_USER_PREFIX",
}

IMPORT_MODULES = ['pusher', 'pusher.aiohttp', 'pusher.authentication_client', 'pusher.client', 'pusher.crypto', 'pusher.errors', 'pusher.http', 'pusher.pusher', 'pusher.pusher_client', 'pusher.requests', 'pusher.signature', 'pusher.tornado', 'pusher.util', 'pusher.version']
IMPORT_CHECK = r"(?<![\w.])(?:pusher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUSHER_HELP = [
    "# pusher - مكتبة pusher للغة APL",
]

_PUSHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pusher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUSHER_CONSTS:
        return PUSHER_CONSTS[word]
    if word in PUSHER_FUNCS:
        return PUSHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUSHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUSHER_TOKEN.sub(_pusher_replace, text)
