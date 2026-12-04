# مكتبة magic_wormhole للغة APL

مكتبة wormhole للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wormhole`.

## التثبيت

```
عمار مكتبة تحميل magic_wormhole
```

أو من داخل مشروعك:

```apl
استورد wormhole
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wormhole`، فلازم تكون متسطبة:

```
pip install magic-wormhole
```

## الكلمات اللي بتضيفها

**143 عنصراً عربياً** (الدوال: 132، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورمهول_ترانسيت_الوكات_تكب_بورت` | `wormhole.transit.allocate_tcp_port` | دالة |
| `ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري` | `wormhole.transit.OutboundConnectionFactory` | دالة |
| `ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري_بويلد_بروتوكول` | `wormhole.transit.OutboundConnectionFactory.buildProtocol` | دالة |
| `ورمهول_ترانسيت_اوتباوند_كونيكتيون_فاكتوري_كونيكتيون_واس_ماد` | `wormhole.transit.OutboundConnectionFactory.connectionWasMade` | دالة |
| `ورمهول_ترانسيت_باد_نونك` | `wormhole.transit.BadNonce` | دالة |
| `ورمهول_ترانسيت_باد_هاندشاك` | `wormhole.transit.BadHandshake` | دالة |
| `ورمهول_ترانسيت_بويلد_ريسيفير_هاندشاك` | `wormhole.transit.build_receiver_handshake` | دالة |
| `ورمهول_ترانسيت_بويلد_سيديد_ريلي_هاندشاك` | `wormhole.transit.build_sided_relay_handshake` | دالة |
| `ورمهول_ترانسيت_بويلد_سيندير_هاندشاك` | `wormhole.transit.build_sender_handshake` | دالة |
| `ورمهول_ترانسيت_ترانسيت_خطأ` | `wormhole.transit.TransitError` | دالة |
| `ورمهول_ترانسيت_ترانسيت_ريسيفير` | `wormhole.transit.TransitReceiver` | دالة |
| `ورمهول_ترانسيت_ترانسيت_سيندير` | `wormhole.transit.TransitSender` | دالة |
| `ورمهول_ترانسيت_ترانسيت_كلوسيد` | `wormhole.transit.TransitClosed` | دالة |
| `ورمهول_ترانسيت_ثير_كان_بي_فقط_واحد` | `wormhole.transit.there_can_be_only_one` | دالة |
| `ورمهول_ترانسيت_كومون` | `wormhole.transit.Common` | دالة |
| `ورمهول_ترانسيت_كومون_أضف_كونيكتيون_هينتس` | `wormhole.transit.Common.add_connection_hints` | دالة |
| `ورمهول_ترانسيت_كومون_جلب_كونيكتيون_ابيليتيس` | `wormhole.transit.Common.get_connection_abilities` | دالة |
| `ورمهول_ترانسيت_كومون_جلب_كونيكتيون_هينتس` | `wormhole.transit.Common.get_connection_hints` | دالة |
| `ورمهول_ترانسيت_كومون_ضبط_ترانسيت_مفتاح` | `wormhole.transit.Common.set_transit_key` | دالة |
| `ورمهول_ترانسيت_كومون_كونيكت` | `wormhole.transit.Common.connect` | دالة |
| `ورمهول_ترانسيت_كومون_كونيكتيون_ريدي` | `wormhole.transit.Common.connection_ready` | دالة |
| `ورمهول_ترانسيت_كونيكتيون` | `wormhole.transit.Connection` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_أغلق` | `wormhole.transit.Connection.close` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_إيقاف_برودوسينج` | `wormhole.transit.Connection.stopProducing` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_اكتب` | `wormhole.transit.Connection.write` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_اكتب_إلى_ملف` | `wormhole.transit.Connection.writeToFile` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_باوس_برودوسينج` | `wormhole.transit.Connection.pauseProducing` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_بدء_نيجوتياتيون` | `wormhole.transit.Connection.startNegotiation` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_بيانات_ريسيفيد` | `wormhole.transit.Connection.dataReceived` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_بيانات_ريسيفيد_ريكوردس` | `wormhole.transit.Connection.dataReceivedRECORDS` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ديسكريب` | `wormhole.transit.Connection.describe` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ديسكونيكت_كونسومير` | `wormhole.transit.Connection.disconnectConsumer` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ريجيستير_برودوسير` | `wormhole.transit.Connection.registerProducer` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ريسوم_برودوسينج` | `wormhole.transit.Connection.resumeProducing` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ريسيف_ريكورد` | `wormhole.transit.Connection.receive_record` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ريكورد_ريسيفيد` | `wormhole.transit.Connection.recordReceived` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_سيند_ريكورد` | `wormhole.transit.Connection.send_record` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_كونيكت_كونسومير` | `wormhole.transit.Connection.connectConsumer` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_كونيكتيون_لوست` | `wormhole.transit.Connection.connectionLost` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_كونيكتيون_ماد` | `wormhole.transit.Connection.connectionMade` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_مهلة_كونيكتيون` | `wormhole.transit.Connection.timeoutConnection` | دالة |
| `ورمهول_ترانسيت_كونيكتيون_ونريجيستير_برودوسير` | `wormhole.transit.Connection.unregisterProducer` | دالة |
| `ورمهول_ترانسيت_ملف_كونسومير` | `wormhole.transit.FileConsumer` | دالة |
| `ورمهول_ترانسيت_ملف_كونسومير_اكتب` | `wormhole.transit.FileConsumer.write` | دالة |
| `ورمهول_ترانسيت_ملف_كونسومير_ريجيستير_برودوسير` | `wormhole.transit.FileConsumer.registerProducer` | دالة |
| `ورمهول_ترانسيت_ملف_كونسومير_ونريجيستير_برودوسير` | `wormhole.transit.FileConsumer.unregisterProducer` | دالة |
| `ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري` | `wormhole.transit.InboundConnectionFactory` | دالة |
| `ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_بويلد_بروتوكول` | `wormhole.transit.InboundConnectionFactory.buildProtocol` | دالة |
| `ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_كونيكتيون_واس_ماد` | `wormhole.transit.InboundConnectionFactory.connectionWasMade` | دالة |
| `ورمهول_ترانسيت_ينباوند_كونيكتيون_فاكتوري_وهين_دون` | `wormhole.transit.InboundConnectionFactory.whenDone` | دالة |
| `ورمهول_تور_ماناجير_جلب_تور` | `wormhole.tor_manager.get_tor` | دالة |
| `ورمهول_تور_ماناجير_سوكس_فقط_تور` | `wormhole.tor_manager.SocksOnlyTor` | دالة |
| `ورمهول_تور_ماناجير_سوكس_فقط_تور_تدفق_فيا` | `wormhole.tor_manager.SocksOnlyTor.stream_via` | دالة |
| `ورمهول_تيمينج_ديبوج_تيمينج` | `wormhole.timing.DebugTiming` | دالة |
| `ورمهول_تيمينج_ديبوج_تيمينج_أضف` | `wormhole.timing.DebugTiming.add` | دالة |
| `ورمهول_تيمينج_ديبوج_تيمينج_اكتب` | `wormhole.timing.DebugTiming.write` | دالة |
| `ورمهول_تيمينج_يفينت` | `wormhole.timing.Event` | دالة |
| `ورمهول_تيمينج_يفينت_ديتيل` | `wormhole.timing.Event.detail` | دالة |
| `ورمهول_تيمينج_يفينت_فينيش` | `wormhole.timing.Event.finish` | دالة |
| `ورمهول_جاورنال_جاورنال` | `wormhole.journal.Journal` | دالة |
| `ورمهول_جاورنال_جاورنال_بروسيس` | `wormhole.journal.Journal.process` | دالة |
| `ورمهول_جاورنال_جاورنال_كويوي_اوتباوند` | `wormhole.journal.Journal.queue_outbound` | دالة |
| `ورمهول_جاورنال_يميديات_جاورنال` | `wormhole.journal.ImmediateJournal` | دالة |
| `ورمهول_جاورنال_يميديات_جاورنال_بروسيس` | `wormhole.journal.ImmediateJournal.process` | دالة |
| `ورمهول_جاورنال_يميديات_جاورنال_كويوي_اوتباوند` | `wormhole.journal.ImmediateJournal.queue_outbound` | دالة |
| `ورمهول_كسفير_وتيل_ريسيف` | `wormhole.xfer_util.receive` | دالة |
| `ورمهول_كسفير_وتيل_سيند` | `wormhole.xfer_util.send` | دالة |
| `ورمهول_كلي_كلي_إعداد` | `wormhole.cli.cli.Config` | دالة |
| `ورمهول_كلي_كلي_الياسيد_جمّع` | `wormhole.cli.cli.AliasedGroup` | دالة |
| `ورمهول_كلي_كلي_الياسيد_جمّع_جلب_كوماند` | `wormhole.cli.cli.AliasedGroup.get_command` | دالة |
| `ورمهول_كلي_كلي_جو` | `wormhole.cli.cli.go` | دالة |
| `ورمهول_كلي_كمد_ريسيف_ترانسفير_ريجيكتيد_خطأ` | `wormhole.cli.cmd_receive.TransferRejectedError` | دالة |
| `ورمهول_كلي_كمد_ريسيف_ريسبوند_خطأ` | `wormhole.cli.cmd_receive.RespondError` | دالة |
| `ورمهول_كلي_كمد_ريسيف_ريسيف` | `wormhole.cli.cmd_receive.receive` | دالة |
| `ورمهول_كلي_كمد_ريسيف_ريسيفير` | `wormhole.cli.cmd_receive.Receiver` | دالة |
| `ورمهول_كلي_كمد_ريسيف_ريسيفير_جو` | `wormhole.cli.cmd_receive.Receiver.go` | دالة |
| `ورمهول_كلي_كمد_سش_اكسيبت` | `wormhole.cli.cmd_ssh.accept` | دالة |
| `ورمهول_كلي_كمد_سش_بوبكي_خطأ` | `wormhole.cli.cmd_ssh.PubkeyError` | دالة |
| `ورمهول_كلي_كمد_سش_جد_بوبليك_مفتاح` | `wormhole.cli.cmd_ssh.find_public_key` | دالة |
| `ورمهول_كلي_كمد_سش_ينفيت` | `wormhole.cli.cmd_ssh.invite` | دالة |
| `ورمهول_كلي_كمد_سيند_سيند` | `wormhole.cli.cmd_send.send` | دالة |
| `ورمهول_كلي_كمد_سيند_سيندير` | `wormhole.cli.cmd_send.Sender` | دالة |
| `ورمهول_كلي_كمد_سيند_سيندير_جو` | `wormhole.cli.cmd_send.Sender.go` | دالة |
| `ورمهول_كلي_ويلكوم_هاندل_ويلكوم` | `wormhole.cli.welcome.handle_welcome` | دالة |
| `ورمهول_وبسيرفير_تسلسل_وبسيرفير` | `wormhole.observer.SequenceObserver` | دالة |
| `ورمهول_وبسيرفير_تسلسل_وبسيرفير_فير` | `wormhole.observer.SequenceObserver.fire` | دالة |
| `ورمهول_وبسيرفير_تسلسل_وبسيرفير_وهين_التالي_يفينت` | `wormhole.observer.SequenceObserver.when_next_event` | دالة |
| `ورمهول_وبسيرفير_واحد_شوت_وبسيرفير` | `wormhole.observer.OneShotObserver` | دالة |
| `ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_خطأ` | `wormhole.observer.OneShotObserver.error` | دالة |
| `ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_فير` | `wormhole.observer.OneShotObserver.fire` | دالة |
| `ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_فير_يف_نوت_فيريد` | `wormhole.observer.OneShotObserver.fire_if_not_fired` | دالة |
| `ورمهول_وبسيرفير_واحد_شوت_وبسيرفير_وهين_فيريد` | `wormhole.observer.OneShotObserver.when_fired` | دالة |
| `ورمهول_وبسيرفير_يمبتيابل_ضبط` | `wormhole.observer.EmptyableSet` | دالة |
| `ورمهول_وبسيرفير_يمبتيابل_ضبط_تجاهل` | `wormhole.observer.EmptyableSet.discard` | دالة |
| `ورمهول_وبسيرفير_يمبتيابل_ضبط_وهين_التالي_يمبتي` | `wormhole.observer.EmptyableSet.when_next_empty` | دالة |
| `ورمهول_وتيل_HKDF` | `wormhole.util.HKDF` | دالة |
| `ورمهول_وتيل_إلى_بايتات` | `wormhole.util.to_bytes` | دالة |
| `ورمهول_وتيل_إلى_ونيكود` | `wormhole.util.to_unicode` | دالة |
| `ورمهول_وتيل_بايتات_إلى_قاموس` | `wormhole.util.bytes_to_dict` | دالة |
| `ورمهول_وتيل_بايتات_إلى_هيكستر` | `wormhole.util.bytes_to_hexstr` | دالة |
| `ورمهول_وتيل_بروفيديس` | `wormhole.util.provides` | دالة |
| `ورمهول_وتيل_قاموس_إلى_بايتات` | `wormhole.util.dict_to_bytes` | دالة |
| `ورمهول_وتيل_هيكستر_إلى_بايتات` | `wormhole.util.hexstr_to_bytes` | دالة |
| `ورمهول_وتيل_يستيمات_فري_سباك` | `wormhole.util.estimate_free_space` | دالة |
| `ورمهول_ورمهول_إنشاء` | `wormhole.wormhole.create` | دالة |
| `ورمهول_يبادرس_جد_ادريسيس` | `wormhole.ipaddrs.find_addresses` | دالة |
| `ورمهول_يرورس_الريدي_تشوس_كلمات_خطأ` | `wormhole.errors.AlreadyChoseWordsError` | دالة |
| `ورمهول_يرورس_الريدي_تشوس_ناميبلات_خطأ` | `wormhole.errors.AlreadyChoseNameplateError` | دالة |
| `ورمهول_يرورس_الريدي_ينبوت_ناميبلات_خطأ` | `wormhole.errors.AlreadyInputNameplateError` | دالة |
| `ورمهول_يرورس_ترانسفير_خطأ` | `wormhole.errors.TransferError` | دالة |
| `ورمهول_يرورس_ريفليكتيون_اتاك` | `wormhole.errors.ReflectionAttack` | دالة |
| `ورمهول_يرورس_سيرفير_خطأ` | `wormhole.errors.ServerError` | دالة |
| `ورمهول_يرورس_سيرفير_كونيكتيون_خطأ` | `wormhole.errors.ServerConnectionError` | دالة |
| `ورمهول_يرورس_فقط_واحد_كود_خطأ` | `wormhole.errors.OnlyOneCodeError` | دالة |
| `ورمهول_يرورس_كروديد_خطأ` | `wormhole.errors.CrowdedError` | دالة |
| `ورمهول_يرورس_لونيلي_خطأ` | `wormhole.errors.LonelyError` | دالة |
| `ورمهول_يرورس_مفتاح_فورمات_خطأ` | `wormhole.errors.KeyFormatError` | دالة |
| `ورمهول_يرورس_مهلة` | `wormhole.errors.Timeout` | دالة |
| `ورمهول_يرورس_موست_تشوس_ناميبلات_أول_خطأ` | `wormhole.errors.MustChooseNameplateFirstError` | دالة |
| `ورمهول_يرورس_نو_تور_خطأ` | `wormhole.errors.NoTorError` | دالة |
| `ورمهول_يرورس_نو_مفتاح_خطأ` | `wormhole.errors.NoKeyError` | دالة |
| `ورمهول_يرورس_ورمهول_خطأ` | `wormhole.errors.WormholeError` | دالة |
| `ورمهول_يرورس_ورمهول_كلوسيد` | `wormhole.errors.WormholeClosed` | دالة |
| `ورمهول_يرورس_ورونج_باسورد_خطأ` | `wormhole.errors.WrongPasswordError` | دالة |
| `ورمهول_يرورس_ونسيندابل_ملف_خطأ` | `wormhole.errors.UnsendableFileError` | دالة |
| `ورمهول_يرورس_ويلكوم_خطأ` | `wormhole.errors.WelcomeError` | دالة |
| `ورمهول_يرورس_ينتيرنال_خطأ` | `wormhole.errors.InternalError` | دالة |
| `ورمهول_يفينتوال_يفينتوال_كويوي` | `wormhole.eventual.EventualQueue` | دالة |
| `ورمهول_يفينتوال_يفينتوال_كويوي_فلوش` | `wormhole.eventual.EventualQueue.flush` | دالة |
| `ورمهول_يفينتوال_يفينتوال_كويوي_فلوش_تزامن` | `wormhole.eventual.EventualQueue.flush_sync` | دالة |
| `ورمهول_يفينتوال_يفينتوال_كويوي_فير_يفينتوالي` | `wormhole.eventual.EventualQueue.fire_eventually` | دالة |
| `ورمهول_يفينتوال_يفينتوال_كويوي_يفينتوالي` | `wormhole.eventual.EventualQueue.eventually` | دالة |
| `ورمهول_ترانسيت_كومون_RELAY_DELAY` | `wormhole.transit.Common.RELAY_DELAY` | ثابت |
| `ورمهول_ترانسيت_كومون_ترانسيت_KEY_طول` | `wormhole.transit.Common.TRANSIT_KEY_LENGTH` | ثابت |
| `ورمهول_ترانسيت_مهلة` | `wormhole.transit.TIMEOUT` | ثابت |
| `ورمهول_كلي_بوبليك_ريلي_ترانسيت_RELAY` | `wormhole.cli.public_relay.TRANSIT_RELAY` | ثابت |
| `ورمهول_كلي_بوبليك_ريلي_رينديزفاوس_RELAY` | `wormhole.cli.public_relay.RENDEZVOUS_RELAY` | ثابت |
| `ورمهول_كلي_بوبليك_ريلي_ميلبوكس_RELAY` | `wormhole.cli.public_relay.MAILBOX_RELAY` | ثابت |
| `ورمهول_كلي_كمد_ريسيف_APPID` | `wormhole.cli.cmd_receive.APPID` | ثابت |
| `ورمهول_كلي_كمد_ريسيف_KEY_TIMER` | `wormhole.cli.cmd_receive.KEY_TIMER` | ثابت |
| `ورمهول_كلي_كمد_ريسيف_فيريفي_TIMER` | `wormhole.cli.cmd_receive.VERIFY_TIMER` | ثابت |
| `ورمهول_كلي_كمد_سيند_APPID` | `wormhole.cli.cmd_send.APPID` | ثابت |
| `ورمهول_كلي_كمد_سيند_فيريفي_TIMER` | `wormhole.cli.cmd_send.VERIFY_TIMER` | ثابت |
