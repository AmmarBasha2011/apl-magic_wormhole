"""مولّد تلقائياً — مكتبة magic_wormhole لـ APL.

مكتبة wormhole للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wormhole، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAGIC_WORMHOLE_FUNCS = {
    "ورمهول_ترانسيت_الوكات_تكب_بورت": "wormhole.transit.allocate_tcp_port",
    "ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري": "wormhole.transit.OutboundConnectionFactory",
    "ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري_بويلد_بروتوكول": "wormhole.transit.OutboundConnectionFactory.buildProtocol",
    "ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري_كونيكتيون_واس_ماد": "wormhole.transit.OutboundConnectionFactory.connectionWasMade",
    "ورمهول_ترانسيت_باد_نونك": "wormhole.transit.BadNonce",
    "ورمهول_ترانسيت_باد_هاندشاك": "wormhole.transit.BadHandshake",
    "ورمهول_ترانسيت_بويلد_ريسيفير_هاندشاك": "wormhole.transit.build_receiver_handshake",
    "ورمهول_ترانسيت_بويلد_سيديد_ريلي_هاندشاك": "wormhole.transit.build_sided_relay_handshake",
    "ورمهول_ترانسيت_بويلد_سيندير_هاندشاك": "wormhole.transit.build_sender_handshake",
    "ورمهول_ترانسيت_ترانسيت_خطأ": "wormhole.transit.TransitError",
    "ورمهول_ترانسيت_ترانسيت_ريسيفير": "wormhole.transit.TransitReceiver",
    "ورمهول_ترانسيت_ترانسيت_سيندير": "wormhole.transit.TransitSender",
    "ورمهول_ترانسيت_ترانسيت_كلوسيد": "wormhole.transit.TransitClosed",
    "ورمهول_ترانسيت_ثير_كان_بي_فقط_واحد": "wormhole.transit.there_can_be_only_one",
    "ورمهول_ترانسيت_كومون": "wormhole.transit.Common",
    "ورمهول_ترانسيت_كومون_أضف_كونيكتيون_هينتس": "wormhole.transit.Common.add_connection_hints",
    "ورمهول_ترانسيت_كومون_جلب_كونيكتيون_ابيليتيس": "wormhole.transit.Common.get_connection_abilities",
    "ورمهول_ترانسيت_كومون_جلب_كونيكتيون_هينتس": "wormhole.transit.Common.get_connection_hints",
    "ورمهول_ترانسيت_كومون_ضبط_ترانسيت_مفتاح": "wormhole.transit.Common.set_transit_key",
    "ورمهول_ترانسيت_كومون_كونيكت": "wormhole.transit.Common.connect",
    "ورمهول_ترانسيت_كومون_كونيكتيون_ريدي": "wormhole.transit.Common.connection_ready",
    "ورمهول_ترانسيت_كونيكتيون": "wormhole.transit.Connection",
    "ورمهول_ترانسيت_كونيكتيون_أغلق": "wormhole.transit.Connection.close",
    "ورمهول_ترانسيت_كونيكتيون_إيقاف_برودوسينج": "wormhole.transit.Connection.stopProducing",
    "ورمهول_ترانسيت_كونيكتيون_اكتب": "wormhole.transit.Connection.write",
    "ورمهول_ترانسيت_كونيكتيون_اكتب_إلى_ملف": "wormhole.transit.Connection.writeToFile",
    "ورمهول_ترانسيت_كونيكتيون_باوس_برودوسينج": "wormhole.transit.Connection.pauseProducing",
    "ورمهول_ترانسيت_كونيكتيون_بدء_نيجوتياتيون": "wormhole.transit.Connection.startNegotiation",
    "ورمهول_ترانسيت_كونيكتيون_بيانات_ريسيفيد": "wormhole.transit.Connection.dataReceived",
    "ورمهول_ترانسيت_كونيكتيون_بيانات_ريسيفيد_ريكوردس": "wormhole.transit.Connection.dataReceivedRECORDS",
    "ورمهول_ترانسيت_كونيكتيون_ديسكريب": "wormhole.transit.Connection.describe",
    "ورمهول_ترانسيت_كونيكتيون_ديسكونيكت_كونسومير": "wormhole.transit.Connection.disconnectConsumer",
    "ورمهول_ترانسيت_كونيكتيون_ريجيستير_برودوسير": "wormhole.transit.Connection.registerProducer",
    "ورمهول_ترانسيت_كونيكتيون_ريسوم_برودوسينج": "wormhole.transit.Connection.resumeProducing",
    "ورمهول_ترانسيت_كونيكتيون_ريسيف_ريكورد": "wormhole.transit.Connection.receive_record",
    "ورمهول_ترانسيت_كونيكتيون_ريكورد_ريسيفيد": "wormhole.transit.Connection.recordReceived",
    "ورمهول_ترانسيت_كونيكتيون_سيند_ريكورد": "wormhole.transit.Connection.send_record",
    "ورمهول_ترانسيت_كونيكتيون_كونيكت_كونسومير": "wormhole.transit.Connection.connectConsumer",
    "ورمهول_ترانسيت_كونيكتيون_كونيكتيون_لوست": "wormhole.transit.Connection.connectionLost",
    "ورمهول_ترانسيت_كونيكتيون_كونيكتيون_ماد": "wormhole.transit.Connection.connectionMade",
    "ورمهول_ترانسيت_كونيكتيون_مهلة_كونيكتيون": "wormhole.transit.Connection.timeoutConnection",
    "ورمهول_ترانسيت_كونيكتيون_ونريجيستير_برودوسير": "wormhole.transit.Connection.unregisterProducer",
    "ورمهول_ترانسيت_ملف_كونسومير": "wormhole.transit.FileConsumer",
    "ورمهول_ترانسيت_ملف_كونسومير_اكتب": "wormhole.transit.FileConsumer.write",
    "ورمهول_ترانسيت_ملف_كونسومير_ريجيستير_برودوسير": "wormhole.transit.FileConsumer.registerProducer",
    "ورمهول_ترانسيت_ملف_كونسومير_ونريجيستير_برودوسير": "wormhole.transit.FileConsumer.unregisterProducer",
    "ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري": "wormhole.transit.InboundConnectionFactory",
    "ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_بويلد_بروتوكول": "wormhole.transit.InboundConnectionFactory.buildProtocol",
    "ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_كونيكتيون_واس_ماد": "wormhole.transit.InboundConnectionFactory.connectionWasMade",
    "ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_وهين_دون": "wormhole.transit.InboundConnectionFactory.whenDone",
    "ورمهول_تور_ماناجير_جلب_تور": "wormhole.tor_manager.get_tor",
    "ورمهول_تور_ماناجير_سوكس_فقط_تور": "wormhole.tor_manager.SocksOnlyTor",
    "ورمهول_تور_ماناجير_سوكس_فقط_تور_تدفق_فيا": "wormhole.tor_manager.SocksOnlyTor.stream_via",
    "ورمهول_تيمينج_ديبوج_تيمينج": "wormhole.timing.DebugTiming",
    "ورمهول_تيمينج_ديبوج_تيمينج_أضف": "wormhole.timing.DebugTiming.add",
    "ورمهول_تيمينج_ديبوج_تيمينج_اكتب": "wormhole.timing.DebugTiming.write",
    "ورمهول_تيمينج_يفينت": "wormhole.timing.Event",
    "ورمهول_تيمينج_يفينت_ديتيل": "wormhole.timing.Event.detail",
    "ورمهول_تيمينج_يفينت_فينيش": "wormhole.timing.Event.finish",
    "ورمهول_جاورنال_جاورنال": "wormhole.journal.Journal",
    "ورمهول_جاورنال_جاورنال_بروسيس": "wormhole.journal.Journal.process",
    "ورمهول_جاورنال_جاورنال_كويوي_اوتباوند": "wormhole.journal.Journal.queue_outbound",
    "ورمهول_جاورنال_يميديات_جاورنال": "wormhole.journal.ImmediateJournal",
    "ورمهول_جاورنال_يميديات_جاورنال_بروسيس": "wormhole.journal.ImmediateJournal.process",
    "ورمهول_جاورنال_يميديات_جاورنال_كويوي_اوتباوند": "wormhole.journal.ImmediateJournal.queue_outbound",
    "ورمهول_كسفير_وتيل_ريسيف": "wormhole.xfer_util.receive",
    "ورمهول_كسفير_وتيل_سيند": "wormhole.xfer_util.send",
    "ورمهول_كلي_كلي_إعداد": "wormhole.cli.cli.Config",
    "ورمهول_كلي_كلي_الياسيد_جمّع": "wormhole.cli.cli.AliasedGroup",
    "ورمهول_كلي_كلي_الياسيد_جمّع_جلب_كوماند": "wormhole.cli.cli.AliasedGroup.get_command",
    "ورمهول_كلي_كلي_جو": "wormhole.cli.cli.go",
    "ورمهول_كلي_كمد_ريسيف_ترانسفير_ريجيكتيد_خطأ": "wormhole.cli.cmd_receive.TransferRejectedError",
    "ورمهول_كلي_كمد_ريسيف_ريسبوند_خطأ": "wormhole.cli.cmd_receive.RespondError",
    "ورمهول_كلي_كمد_ريسيف_ريسيف": "wormhole.cli.cmd_receive.receive",
    "ورمهول_كلي_كمد_ريسيف_ريسيفير": "wormhole.cli.cmd_receive.Receiver",
    "ورمهول_كلي_كمد_ريسيف_ريسيفير_جو": "wormhole.cli.cmd_receive.Receiver.go",
    "ورمهول_كلي_كمد_سش_اكسيبت": "wormhole.cli.cmd_ssh.accept",
    "ورمهول_كلي_كمد_سش_بوبكي_خطأ": "wormhole.cli.cmd_ssh.PubkeyError",
    "ورمهول_كلي_كمد_سش_جد_بوبليك_مفتاح": "wormhole.cli.cmd_ssh.find_public_key",
    "ورمهول_كلي_كمد_سش_ينفيت": "wormhole.cli.cmd_ssh.invite",
    "ورمهول_كلي_كمد_سيند_سيند": "wormhole.cli.cmd_send.send",
    "ورمهول_كلي_كمد_سيند_سيندير": "wormhole.cli.cmd_send.Sender",
    "ورمهول_كلي_كمد_سيند_سيندير_جو": "wormhole.cli.cmd_send.Sender.go",
    "ورمهول_كلي_ويلكوم_هاندل_ويلكوم": "wormhole.cli.welcome.handle_welcome",
    "ورمهول_وبسيرفير_تسلسل_وبسيرفير": "wormhole.observer.SequenceObserver",
    "ورمهول_وبسيرفير_تسلسل_وبسيرفير_فير": "wormhole.observer.SequenceObserver.fire",
    "ورمهول_وبسيرفير_تسلسل_وبسيرفير_وهين_التالي_يفينت": "wormhole.observer.SequenceObserver.when_next_event",
    "ورمهول_وبسيرفير_واحد_شوت_وبسيرفير": "wormhole.observer.OneShotObserver",
    "ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_خطأ": "wormhole.observer.OneShotObserver.error",
    "ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_فير": "wormhole.observer.OneShotObserver.fire",
    "ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_فير_يف_نوت_فيريد": "wormhole.observer.OneShotObserver.fire_if_not_fired",
    "ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_وهين_فيريد": "wormhole.observer.OneShotObserver.when_fired",
    "ورمهول_وبسيرفير_يمبتيابل_ضبط": "wormhole.observer.EmptyableSet",
    "ورمهول_وبسيرفير_يمبتيابل_ضبط_تجاهل": "wormhole.observer.EmptyableSet.discard",
    "ورمهول_وبسيرفير_يمبتيابل_ضبط_وهين_التالي_يمبتي": "wormhole.observer.EmptyableSet.when_next_empty",
    "ورمهول_وتيل_HKDF": "wormhole.util.HKDF",
    "ورمهول_وتيل_إلى_بايتات": "wormhole.util.to_bytes",
    "ورمهول_وتيل_إلى_ونيكود": "wormhole.util.to_unicode",
    "ورمهول_وتيل_بايتات_إلى_قاموس": "wormhole.util.bytes_to_dict",
    "ورمهول_وتيل_بايتات_إلى_هيكستر": "wormhole.util.bytes_to_hexstr",
    "ورمهول_وتيل_بروفيديس": "wormhole.util.provides",
    "ورمهول_وتيل_قاموس_إلى_بايتات": "wormhole.util.dict_to_bytes",
    "ورمهول_وتيل_هيكستر_إلى_بايتات": "wormhole.util.hexstr_to_bytes",
    "ورمهول_وتيل_يستيمات_فري_سباك": "wormhole.util.estimate_free_space",
    "ورمهول_ورمهول_إنشاء": "wormhole.wormhole.create",
    "ورمهول_يبادرس_جد_ادريسيس": "wormhole.ipaddrs.find_addresses",
    "ورمهول_يرورس_الريدي_تشوس_كلمات_خطأ": "wormhole.errors.AlreadyChoseWordsError",
    "ورمهول_يرورس_الريدي_تشوس_ناميبلات_خطأ": "wormhole.errors.AlreadyChoseNameplateError",
    "ورمهول_يرورس_الريدي_ينبوت_ناميبلات_خطأ": "wormhole.errors.AlreadyInputNameplateError",
    "ورمهول_يرورس_ترانسفير_خطأ": "wormhole.errors.TransferError",
    "ورمهول_يرورس_ريفليكتيون_اتاك": "wormhole.errors.ReflectionAttack",
    "ورمهول_يرورس_سيرفير_خطأ": "wormhole.errors.ServerError",
    "ورمهول_يرورس_سيرفير_كونيكتيون_خطأ": "wormhole.errors.ServerConnectionError",
    "ورمهول_يرورس_فقط_واحد_كود_خطأ": "wormhole.errors.OnlyOneCodeError",
    "ورمهول_يرورس_كروديد_خطأ": "wormhole.errors.CrowdedError",
    "ورمهول_يرورس_لونيلي_خطأ": "wormhole.errors.LonelyError",
    "ورمهول_يرورس_مفتاح_فورمات_خطأ": "wormhole.errors.KeyFormatError",
    "ورمهول_يرورس_مهلة": "wormhole.errors.Timeout",
    "ورمهول_يرورس_موست_تشوس_ناميبلات_أول_خطأ": "wormhole.errors.MustChooseNameplateFirstError",
    "ورمهول_يرورس_نو_تور_خطأ": "wormhole.errors.NoTorError",
    "ورمهول_يرورس_نو_مفتاح_خطأ": "wormhole.errors.NoKeyError",
    "ورمهول_يرورس_ورمهول_خطأ": "wormhole.errors.WormholeError",
    "ورمهول_يرورس_ورمهول_كلوسيد": "wormhole.errors.WormholeClosed",
    "ورمهول_يرورس_ورونج_باسورد_خطأ": "wormhole.errors.WrongPasswordError",
    "ورمهول_يرورس_ونسيندابل_ملف_خطأ": "wormhole.errors.UnsendableFileError",
    "ورمهول_يرورس_ويلكوم_خطأ": "wormhole.errors.WelcomeError",
    "ورمهول_يرورس_ينتيرنال_خطأ": "wormhole.errors.InternalError",
    "ورمهول_يفينتوال_يفينتوال_كويوي": "wormhole.eventual.EventualQueue",
    "ورمهول_يفينتوال_يفينتوال_كويوي_فلوش": "wormhole.eventual.EventualQueue.flush",
    "ورمهول_يفينتوال_يفينتوال_كويوي_فلوش_تزامن": "wormhole.eventual.EventualQueue.flush_sync",
    "ورمهول_يفينتوال_يفينتوال_كويوي_فير_يفينتوالي": "wormhole.eventual.EventualQueue.fire_eventually",
    "ورمهول_يفينتوال_يفينتوال_كويوي_يفينتوالي": "wormhole.eventual.EventualQueue.eventually",
}

MAGIC_WORMHOLE_CONSTS = {
    "ورمهول_ترانسيت_كومون_RELAY_DELAY": "wormhole.transit.Common.RELAY_DELAY",
    "ورمهول_ترانسيت_كومون_ترانسيت_KEY_طول": "wormhole.transit.Common.TRANSIT_KEY_LENGTH",
    "ورمهول_ترانسيت_مهلة": "wormhole.transit.TIMEOUT",
    "ورمهول_كلي_بوبليك_ريلي_ترانسيت_RELAY": "wormhole.cli.public_relay.TRANSIT_RELAY",
    "ورمهول_كلي_بوبليك_ريلي_رينديزفاوس_RELAY": "wormhole.cli.public_relay.RENDEZVOUS_RELAY",
    "ورمهول_كلي_بوبليك_ريلي_ميلبوكس_RELAY": "wormhole.cli.public_relay.MAILBOX_RELAY",
    "ورمهول_كلي_كمد_ريسيف_APPID": "wormhole.cli.cmd_receive.APPID",
    "ورمهول_كلي_كمد_ريسيف_KEY_TIMER": "wormhole.cli.cmd_receive.KEY_TIMER",
    "ورمهول_كلي_كمد_ريسيف_فيريفي_TIMER": "wormhole.cli.cmd_receive.VERIFY_TIMER",
    "ورمهول_كلي_كمد_سيند_APPID": "wormhole.cli.cmd_send.APPID",
    "ورمهول_كلي_كمد_سيند_فيريفي_TIMER": "wormhole.cli.cmd_send.VERIFY_TIMER",
}

IMPORT_MODULES = ['wormhole', 'wormhole.cli.cli', 'wormhole.cli.cmd_receive', 'wormhole.cli.cmd_send', 'wormhole.cli.cmd_ssh', 'wormhole.cli.public_relay', 'wormhole.cli.welcome', 'wormhole.errors', 'wormhole.eventual', 'wormhole.ipaddrs', 'wormhole.journal', 'wormhole.observer', 'wormhole.timing', 'wormhole.tor_manager', 'wormhole.transit', 'wormhole.util', 'wormhole.wormhole', 'wormhole.xfer_util']
IMPORT_CHECK = r"(?<![\w.])(?:wormhole)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAGIC_WORMHOLE_HELP = [
    "# magic_wormhole - مكتبة wormhole للغة APL",
]

_MAGIC_WORMHOLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _magic_wormhole_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAGIC_WORMHOLE_CONSTS:
        return MAGIC_WORMHOLE_CONSTS[word]
    if word in MAGIC_WORMHOLE_FUNCS:
        return MAGIC_WORMHOLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAGIC_WORMHOLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAGIC_WORMHOLE_TOKEN.sub(_magic_wormhole_replace, text)
