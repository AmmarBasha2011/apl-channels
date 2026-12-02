"""مولّد تلقائياً — مكتبة channels لـ APL.

ويب سوكت لجانغو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية channels، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHANNELS_FUNCS = {
    "تشانلز_ابس_تشانيلس_إعداد": "channels.apps.ChannelsConfig",
    "تشانلز_اوث_اوث_ميدليوار": "channels.auth.AuthMiddleware",
    "تشانلز_اوث_اوث_ميدليوار_بوبولات_سكوب": "channels.auth.AuthMiddleware.populate_scope",
    "تشانلز_اوث_اوث_ميدليوار_ريسولف_سكوب": "channels.auth.AuthMiddleware.resolve_scope",
    "تشانلز_اوث_اوث_ميدليوار_ستاك": "channels.auth.AuthMiddlewareStack",
    "تشانلز_اوث_وسير_كسول_وبجيكت": "channels.auth.UserLazyObject",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير": "channels.generic.http.AsyncHttpConsumer",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_ديسكونيكت": "channels.generic.http.AsyncHttpConsumer.disconnect",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_سيند_بودي": "channels.generic.http.AsyncHttpConsumer.send_body",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_سيند_ريسبونس": "channels.generic.http.AsyncHttpConsumer.send_response",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_سيند_هيديرس": "channels.generic.http.AsyncHttpConsumer.send_headers",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_هاندل": "channels.generic.http.AsyncHttpConsumer.handle",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_هتب_ديسكونيكت": "channels.generic.http.AsyncHttpConsumer.http_disconnect",
    "تشانلز_جينيريك_هتب_اسينك_هتب_كونسومير_هتب_ريكويست": "channels.generic.http.AsyncHttpConsumer.http_request",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير": "channels.generic.websocket.AsyncJsonWebsocketConsumer",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير_ديكود_جسون": "channels.generic.websocket.AsyncJsonWebsocketConsumer.decode_json",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير_ريسيف": "channels.generic.websocket.AsyncJsonWebsocketConsumer.receive",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير_ريسيف_جسون": "channels.generic.websocket.AsyncJsonWebsocketConsumer.receive_json",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير_سيند_جسون": "channels.generic.websocket.AsyncJsonWebsocketConsumer.send_json",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_جسون_ويبسوكيت_كونسومير_ينكود_جسون": "channels.generic.websocket.AsyncJsonWebsocketConsumer.encode_json",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير": "channels.generic.websocket.AsyncWebsocketConsumer",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_أغلق": "channels.generic.websocket.AsyncWebsocketConsumer.close",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_اكسيبت": "channels.generic.websocket.AsyncWebsocketConsumer.accept",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_ديسكونيكت": "channels.generic.websocket.AsyncWebsocketConsumer.disconnect",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_ريسيف": "channels.generic.websocket.AsyncWebsocketConsumer.receive",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_سيند": "channels.generic.websocket.AsyncWebsocketConsumer.send",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_كونيكت": "channels.generic.websocket.AsyncWebsocketConsumer.connect",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_ويبسوكيت_ديسكونيكت": "channels.generic.websocket.AsyncWebsocketConsumer.websocket_disconnect",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_ويبسوكيت_ريسيف": "channels.generic.websocket.AsyncWebsocketConsumer.websocket_receive",
    "تشانلز_جينيريك_ويبسوكيت_اسينك_ويبسوكيت_كونسومير_ويبسوكيت_كونيكت": "channels.generic.websocket.AsyncWebsocketConsumer.websocket_connect",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير": "channels.generic.websocket.JsonWebsocketConsumer",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير_ديكود_جسون": "channels.generic.websocket.JsonWebsocketConsumer.decode_json",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير_ريسيف": "channels.generic.websocket.JsonWebsocketConsumer.receive",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير_ريسيف_جسون": "channels.generic.websocket.JsonWebsocketConsumer.receive_json",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير_سيند_جسون": "channels.generic.websocket.JsonWebsocketConsumer.send_json",
    "تشانلز_جينيريك_ويبسوكيت_جسون_ويبسوكيت_كونسومير_ينكود_جسون": "channels.generic.websocket.JsonWebsocketConsumer.encode_json",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير": "channels.generic.websocket.WebsocketConsumer",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_أغلق": "channels.generic.websocket.WebsocketConsumer.close",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_اكسيبت": "channels.generic.websocket.WebsocketConsumer.accept",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_ديسكونيكت": "channels.generic.websocket.WebsocketConsumer.disconnect",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_ريسيف": "channels.generic.websocket.WebsocketConsumer.receive",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_سيند": "channels.generic.websocket.WebsocketConsumer.send",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_كونيكت": "channels.generic.websocket.WebsocketConsumer.connect",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_ويبسوكيت_ديسكونيكت": "channels.generic.websocket.WebsocketConsumer.websocket_disconnect",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_ويبسوكيت_ريسيف": "channels.generic.websocket.WebsocketConsumer.websocket_receive",
    "تشانلز_جينيريك_ويبسوكيت_ويبسوكيت_كونسومير_ويبسوكيت_كونيكت": "channels.generic.websocket.WebsocketConsumer.websocket_connect",
    "تشانلز_دب_اكلوس_ولد_كونيكتيونس": "channels.db.aclose_old_connections",
    "تشانلز_دب_داتاباس_تزامن_إلى_اسينك": "channels.db.DatabaseSyncToAsync",
    "تشانلز_دب_داتاباس_تزامن_إلى_اسينك_ثريد_هاندلير": "channels.db.DatabaseSyncToAsync.thread_handler",
    "تشانلز_راوتينج_URL_راوتير": "channels.routing.URLRouter",
    "تشانلز_راوتينج_بروتوكول_نوع_راوتير": "channels.routing.ProtocolTypeRouter",
    "تشانلز_راوتينج_تشانيل_اسم_راوتير": "channels.routing.ChannelNameRouter",
    "تشانلز_راوتينج_جلب_افتراضي_ابليكاتيون": "channels.routing.get_default_application",
    "تشانلز_سيسيونس_سيسيون_ميدليوار": "channels.sessions.SessionMiddleware",
    "تشانلز_سيسيونس_سيسيون_ميدليوار_ستاك": "channels.sessions.SessionMiddlewareStack",
    "تشانلز_سيسيونس_كوكي_ميدليوار": "channels.sessions.CookieMiddleware",
    "تشانلز_سيسيونس_كوكي_ميدليوار_احذف_كوكي": "channels.sessions.CookieMiddleware.delete_cookie",
    "تشانلز_سيسيونس_كوكي_ميدليوار_ضبط_كوكي": "channels.sessions.CookieMiddleware.set_cookie",
    "تشانلز_سيسيونس_ينستانك_سيسيون_غلاف": "channels.sessions.InstanceSessionWrapper",
    "تشانلز_سيسيونس_ينستانك_سيسيون_غلاف_ريسولف_سيسيون": "channels.sessions.InstanceSessionWrapper.resolve_session",
    "تشانلز_سيسيونس_ينستانك_سيسيون_غلاف_ساف_سيسيون": "channels.sessions.InstanceSessionWrapper.save_session",
    "تشانلز_سيسيونس_ينستانك_سيسيون_غلاف_سيند": "channels.sessions.InstanceSessionWrapper.send",
    "تشانلز_سيكوريتي_ويبسوكيت_الويد_هوستس_وريجين_فاليداتور": "channels.security.websocket.AllowedHostsOriginValidator",
    "تشانلز_سيكوريتي_ويبسوكيت_وريجين_فاليداتور": "channels.security.websocket.OriginValidator",
    "تشانلز_سيكوريتي_ويبسوكيت_وريجين_فاليداتور_جلب_وريجين_بورت": "channels.security.websocket.OriginValidator.get_origin_port",
    "تشانلز_سيكوريتي_ويبسوكيت_وريجين_فاليداتور_طابق_الويد_وريجين": "channels.security.websocket.OriginValidator.match_allowed_origin",
    "تشانلز_سيكوريتي_ويبسوكيت_وريجين_فاليداتور_فاليد_وريجين": "channels.security.websocket.OriginValidator.valid_origin",
    "تشانلز_سيكوريتي_ويبسوكيت_وريجين_فاليداتور_فاليدات_وريجين": "channels.security.websocket.OriginValidator.validate_origin",
    "تشانلز_سيكوريتي_ويبسوكيت_ويبسوكيت_دينير": "channels.security.websocket.WebsocketDenier",
    "تشانلز_سيكوريتي_ويبسوكيت_ويبسوكيت_دينير_كونيكت": "channels.security.websocket.WebsocketDenier.connect",
    "تشانلز_كونسومير_اسينك_كونسومير": "channels.consumer.AsyncConsumer",
    "تشانلز_كونسومير_اسينك_كونسومير_اس_اسجي": "channels.consumer.AsyncConsumer.as_asgi",
    "تشانلز_كونسومير_اسينك_كونسومير_ديسباتش": "channels.consumer.AsyncConsumer.dispatch",
    "تشانلز_كونسومير_اسينك_كونسومير_سيند": "channels.consumer.AsyncConsumer.send",
    "تشانلز_كونسومير_تزامن_كونسومير": "channels.consumer.SyncConsumer",
    "تشانلز_كونسومير_تزامن_كونسومير_ديسباتش": "channels.consumer.SyncConsumer.dispatch",
    "تشانلز_كونسومير_تزامن_كونسومير_سيند": "channels.consumer.SyncConsumer.send",
    "تشانلز_كونسومير_جلب_هاندلير_اسم": "channels.consumer.get_handler_name",
    "تشانلز_ليرس_أساس_تشانيل_لير": "channels.layers.BaseChannelLayer",
    "تشانلز_ليرس_أساس_تشانيل_لير_جديد_تشانيل": "channels.layers.BaseChannelLayer.new_channel",
    "تشانلز_ليرس_أساس_تشانيل_لير_جلب_كاباسيتي": "channels.layers.BaseChannelLayer.get_capacity",
    "تشانلز_ليرس_أساس_تشانيل_لير_جمّع_أضف": "channels.layers.BaseChannelLayer.group_add",
    "تشانلز_ليرس_أساس_تشانيل_لير_جمّع_تجاهل": "channels.layers.BaseChannelLayer.group_discard",
    "تشانلز_ليرس_أساس_تشانيل_لير_جمّع_سيند": "channels.layers.BaseChannelLayer.group_send",
    "تشانلز_ليرس_أساس_تشانيل_لير_ريسيف": "channels.layers.BaseChannelLayer.receive",
    "تشانلز_ليرس_أساس_تشانيل_لير_ريكوير_فاليد_تشانيل_اسم": "channels.layers.BaseChannelLayer.require_valid_channel_name",
    "تشانلز_ليرس_أساس_تشانيل_لير_ريكوير_فاليد_جمّع_اسم": "channels.layers.BaseChannelLayer.require_valid_group_name",
    "تشانلز_ليرس_أساس_تشانيل_لير_سيند": "channels.layers.BaseChannelLayer.send",
    "تشانلز_ليرس_أساس_تشانيل_لير_طابق_نوع_اند_طول": "channels.layers.BaseChannelLayer.match_type_and_length",
    "تشانلز_ليرس_أساس_تشانيل_لير_فاليد_تشانيل_اسم": "channels.layers.BaseChannelLayer.valid_channel_name",
    "تشانلز_ليرس_أساس_تشانيل_لير_فاليد_تشانيل_ناميس": "channels.layers.BaseChannelLayer.valid_channel_names",
    "تشانلز_ليرس_أساس_تشانيل_لير_فاليد_جمّع_اسم": "channels.layers.BaseChannelLayer.valid_group_name",
    "تشانلز_ليرس_أساس_تشانيل_لير_فلوش": "channels.layers.BaseChannelLayer.flush",
    "تشانلز_ليرس_أساس_تشانيل_لير_كومبيل_كاباسيتيس": "channels.layers.BaseChannelLayer.compile_capacities",
    "تشانلز_ليرس_أساس_تشانيل_لير_نون_لوكال_اسم": "channels.layers.BaseChannelLayer.non_local_name",
    "تشانلز_ليرس_تشانيل_لير_ماناجير": "channels.layers.ChannelLayerManager",
    "تشانلز_ليرس_تشانيل_لير_ماناجير_ضبط": "channels.layers.ChannelLayerManager.set",
    "تشانلز_ليرس_تشانيل_لير_ماناجير_ماك_باكيند": "channels.layers.ChannelLayerManager.make_backend",
    "تشانلز_ليرس_تشانيل_لير_ماناجير_ماك_تيست_باكيند": "channels.layers.ChannelLayerManager.make_test_backend",
    "تشانلز_ليرس_جلب_تشانيل_لير": "channels.layers.get_channel_layer",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير": "channels.layers.InMemoryChannelLayer",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_أغلق": "channels.layers.InMemoryChannelLayer.close",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_جديد_تشانيل": "channels.layers.InMemoryChannelLayer.new_channel",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_جمّع_أضف": "channels.layers.InMemoryChannelLayer.group_add",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_جمّع_تجاهل": "channels.layers.InMemoryChannelLayer.group_discard",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_جمّع_سيند": "channels.layers.InMemoryChannelLayer.group_send",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_ريسيف": "channels.layers.InMemoryChannelLayer.receive",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_سيند": "channels.layers.InMemoryChannelLayer.send",
    "تشانلز_ليرس_ين_ميموري_تشانيل_لير_فلوش": "channels.layers.InMemoryChannelLayer.flush",
    "تشانلز_ماناجيمينت_كوماندس_رونوركير_كوماند": "channels.management.commands.runworker.Command",
    "تشانلز_ماناجيمينت_كوماندس_رونوركير_كوماند_أضف_ارجومينتس": "channels.management.commands.runworker.Command.add_arguments",
    "تشانلز_ماناجيمينت_كوماندس_رونوركير_كوماند_هاندل": "channels.management.commands.runworker.Command.handle",
    "تشانلز_ميدليوار_أساس_ميدليوار": "channels.middleware.BaseMiddleware",
    "تشانلز_وتيلس_اسم_ثات_ثينج": "channels.utils.name_that_thing",
    "تشانلز_وتيلس_اويت_كثير_ديسباتش": "channels.utils.await_many_dispatch",
    "تشانلز_وركير_وركير": "channels.worker.Worker",
    "تشانلز_وركير_وركير_ليستينير": "channels.worker.Worker.listener",
    "تشانلز_وركير_وركير_هاندل": "channels.worker.Worker.handle",
    "تشانلز_يكسيبتيونس_إيقاف_كونسومير": "channels.exceptions.StopConsumer",
    "تشانلز_يكسيبتيونس_اكسيبت_كونيكتيون": "channels.exceptions.AcceptConnection",
    "تشانلز_يكسيبتيونس_تشانيل_فول": "channels.exceptions.ChannelFull",
    "تشانلز_يكسيبتيونس_ديني_كونيكتيون": "channels.exceptions.DenyConnection",
    "تشانلز_يكسيبتيونس_ريكويست_ابورتيد": "channels.exceptions.RequestAborted",
    "تشانلز_يكسيبتيونس_ريكويست_مهلة": "channels.exceptions.RequestTimeout",
    "تشانلز_يكسيبتيونس_ميساج_تو_لارج": "channels.exceptions.MessageTooLarge",
    "تشانلز_يكسيبتيونس_ينفاليد_تشانيل_لير_خطأ": "channels.exceptions.InvalidChannelLayerError",
}

CHANNELS_CONSTS = {
    "تشانلز_افتراضي_تشانيل_LAYER": "channels.DEFAULT_CHANNEL_LAYER",
    "تشانلز_اوث_HASH_سيسيون_KEY": "channels.auth.HASH_SESSION_KEY",
    "تشانلز_اوث_باكيند_سيسيون_KEY": "channels.auth.BACKEND_SESSION_KEY",
    "تشانلز_اوث_سيسيون_KEY": "channels.auth.SESSION_KEY",
    "تشانلز_كونسومير_افتراضي_تشانيل_LAYER": "channels.consumer.DEFAULT_CHANNEL_LAYER",
    "تشانلز_ليرس_أساس_تشانيل_لير_MAX_NAME_طول": "channels.layers.BaseChannelLayer.MAX_NAME_LENGTH",
    "تشانلز_ليرس_افتراضي_تشانيل_LAYER": "channels.layers.DEFAULT_CHANNEL_LAYER",
    "تشانلز_ماناجيمينت_كوماندس_رونوركير_افتراضي_تشانيل_LAYER": "channels.management.commands.runworker.DEFAULT_CHANNEL_LAYER",
}

IMPORT_MODULES = ['channels', 'channels.apps', 'channels.auth', 'channels.consumer', 'channels.db', 'channels.exceptions', 'channels.generic.http', 'channels.generic.websocket', 'channels.layers', 'channels.management.commands.runworker', 'channels.middleware', 'channels.routing', 'channels.security.websocket', 'channels.sessions', 'channels.utils', 'channels.worker']
IMPORT_CHECK = r"(?<![\w.])(?:channels)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHANNELS_HELP = [
    "# channels - ويب سوكت لجانغو",
]

_CHANNELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _channels_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHANNELS_CONSTS:
        return CHANNELS_CONSTS[word]
    if word in CHANNELS_FUNCS:
        return CHANNELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHANNELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHANNELS_TOKEN.sub(_channels_replace, text)
