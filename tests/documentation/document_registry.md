# Реестр документов

## Назначение

Реестр содержит уникальные идентификаторы документов,
используемые для связи документов с тестовыми вопросами,
результатами поиска и ответами системы.

## Правила идентификации

- Каждый документ получает уникальный идентификатор.
- Формат идентификатора: DOC001, DOC002 и далее.
- Документы группируются по подразделениям.
- После присвоения ID не изменяется.
- При добавлении документа используется следующий свободный ID.
- ID удалённых документов повторно не используются.

## Структура реестра

| ID | Имя файла | Название документа | Подразделение | Уровень доступа | author_id |
|---|---|---|---|---|---|
| DOC001 | grafik_obucheniya_personala.docx | График обучения персонала | HR | department | USR002 |
| DOC002 | instrukciya_po_obnovleniyu_personalnyh_dannyh.docx | Инструкция по обновлению персональных данных | HR | all | USR003 |
| DOC003 | instrukciya_po_podgotovke_spravok_sotrudnikam.docx | Инструкция по подготовке справок сотрудникам | HR | all | USR004 |
| DOC004 | instrukciya_po_uchetu_rabochego_vremeni.docx | Инструкция по учёту рабочего времени | HR | all | USR002 |
| DOC005 | instrukciya_po_vedeniyu_lichnyh_del.docx | Инструкция по ведению личных дел | HR | department | USR003 |
| DOC006 | poryadok_adaptacii_novyh_sotrudnikov.docx | Порядок адаптации новых сотрудников | HR | department | USR004 |
| DOC007 | poryadok_naznacheniya_nastavnika.docx | Порядок назначения наставника | HR | department | USR002 |
| DOC008 | poryadok_oformleniya_trudovogo_dogovora.docx | Порядок оформления трудового договора | HR | department | USR003 |
| DOC009 | poryadok_perevoda_mezhdu_podrazdeleniyami.docx | Порядок перевода между подразделениями | HR | all | USR004 |
| DOC010 | poryadok_raboty_s_obrashcheniyami_personala.docx | Порядок работы с обращениями персонала | HR | department | USR002 |
| DOC011 | poryadok_soglasovaniya_grafikov_otpuskov.docx | Порядок согласования графиков отпусков | HR | department | USR003 |
| DOC012 | poryadok_uvolneniya_po_iniciative_sotrudnika.docx | Порядок увольнения по инициативе сотрудника | HR | department | USR004 |
| DOC013 | pravila_hraneniya_kadrovykh_dokumentov.pdf | Правила хранения кадровых документов | HR | department | USR002 |
| DOC014 | pravila_ispolzovaniya_korporativnoy_formy.pdf | Правила использования корпоративной формы | HR | all | USR003 |
| DOC015 | pravila_oformleniya_komandirovki_sotrudnika.pdf | Правила оформления командировки сотрудника | HR | all | USR004 |
| DOC016 | pravila_predostavleniya_uchebnogo_otpuska.pdf | Правила предоставления учебного отпуска | HR | all | USR002 |
| DOC017 | pravila_udalyonnoy_raboty.pdf | Правила удалённой работы | HR | all | USR003 |
| DOC018 | reglament_hraneniya_trudovyh_dogovorov.pdf | Регламент хранения трудовых договоров | HR | department | USR004 |
| DOC019 | reglament_ocenki_ispytatelnogo_sroka.pdf | Регламент оценки испытательного срока | HR | department | USR002 |
| DOC020 | reglament_otpuskov.pdf | Порядок оформления ежегодного отпуска | HR | all | USR003 |
| DOC021 | reglament_priema_na_rabotu.pdf | Регламент приёма на работу | HR | department | USR004 |
| DOC022 | reglament_provedeniya_sobesedovaniy.pdf | Регламент проведения собеседований | HR | department | USR002 |
| DOC023 | reglament_vnutrennego_obucheniya.pdf | Регламент внутреннего обучения | HR | department | USR003 |
| DOC024 | standart_provedeniya_vyhodnogo_intervyu.pdf | Стандарт проведения выходного интервью | HR | department | USR004 |
| DOC025 | standart_vvedeniya_novogo_rabotnika_v_dolzhnost.pdf | Стандарт введения нового работника в должность | HR | department | USR002 |
| DOC026 | byudzhetirovanie_podrazdeleniy.docx | Бюджетирование подразделений | Finance | department | USR005 |
| DOC027 | instrukciya_po_kontrolyu_budzetnyh_ostatkov.docx | Инструкция по контролю бюджетных остатков | Finance | department | USR006 |
| DOC028 | instrukciya_po_oformleniyu_avansovogo_otcheta.docx | Инструкция по оформлению авансового отчёта | Finance | all | USR007 |
| DOC029 | instrukciya_po_oformleniyu_schetov_faktur.docx | Инструкция по оформлению счетов-фактур | Finance | department | USR005 |
| DOC030 | instrukciya_po_rabote_s_aktami.docx | Инструкция по работе с актами | Finance | department | USR006 |
| DOC031 | instrukciya_po_uchetu_osnovnyh_sredstv.docx | Инструкция по учёту основных средств | Finance | department | USR007 |
| DOC032 | poryadok_oformleniya_pervichnyh_dokumentov.docx | Порядок оформления первичных документов | Finance | department | USR005 |
| DOC033 | poryadok_oplaty_postavshchikam.docx | Порядок оплаты поставщикам | Finance | department | USR006 |
| DOC034 | poryadok_podgotovki_finansovoy_otchetnosti.docx | Порядок подготовки финансовой отчётности | Finance | department | USR007 |
| DOC035 | poryadok_sverki_vzaimoraschetov.docx | Порядок сверки взаиморасчётов | Finance | department | USR005 |
| DOC036 | poryadok_vozmeshcheniya_komandirovochnyh_rashodov.docx | Порядок возмещения командировочных расходов | Finance | all | USR006 |
| DOC037 | poryadok_vozvrata_denezhnyh_sredstv.docx | Порядок возврата денежных средств | Finance | department | USR007 |
| DOC038 | poryadok_zakrytiya_otchetnogo_perioda.docx | Порядок закрытия отчётного периода | Finance | department | USR005 |
| DOC039 | pravila_arhivacii_finansovyh_dokumentov.docx | Правила архивации финансовых документов | Finance | department | USR006 |
| DOC040 | pravila_formirovaniya_platezhnogo_kalendarya.docx | Правила формирования платёжного календаря | Finance | department | USR007 |
| DOC041 | pravila_proverki_kontragentov_dlya_oplaty.pdf | Правила проверки контрагентов для оплаты | Finance | department | USR005 |
| DOC042 | pravila_raboty_s_podotchetnymi_summami.pdf | Правила работы с подотчётными суммами | Finance | department | USR006 |
| DOC043 | pravila_ucheta_predstavitelskih_rashodov.pdf | Правила учёта представительских расходов | Finance | all | USR007 |
| DOC044 | reglament_finansovogo_planirovaniya.pdf | Регламент финансового планирования | Finance | department | USR005 |
| DOC045 | reglament_priema_i_proverki_schetov.pdf | Регламент приёма и проверки счетов | Finance | department | USR006 |
| DOC046 | reglament_raboty_s_kassovymi_dokumentami.pdf | Регламент работы с кассовыми документами | Finance | department | USR007 |
| DOC047 | reglament_soglasovaniya_biudzheta_proekta.pdf | Регламент согласования бюджета проекта | Finance | department | USR005 |
| DOC048 | reglament_soglasovaniya_schetov.pdf | Регламент согласования счетов | Finance | department | USR006 |
| DOC049 | reglament_ucheta_rashodov_na_svyaz.pdf | Регламент учёта расходов на связь | Finance | department | USR007 |
| DOC050 | instrukciya_po_bezopasnomu_udalennomu_dostupu.docx | Инструкция по безопасному удалённому доступу | IT | all | USR008 |
| DOC051 | instrukciya_po_informacionnoy_bezopasnosti.docx | Инструкция по информационной безопасности | IT | all | USR009 |
| DOC052 | instrukciya_po_sbросу_parolya.docx | Инструкция по сбросу пароля | IT | all | USR010 |
| DOC053 | instrukciya_po_soobshcheniyu_o_fishinge.docx | Инструкция по сообщению о фишинге | IT | all | USR008 |
| DOC054 | instrukciya_po_zashchite_rabochego_mesta.docx | Инструкция по защите рабочего места | IT | all | USR009 |
| DOC055 | instrukciya_po_zayavkam_v_it.docx | Инструкция по оформлению заявок в IT | IT | department | USR010 |
| DOC056 | poryadok_deystviy_pri_sboye_sistemy.docx | Порядок действий при сбое системы | IT | all | USR008 |
| DOC057 | poryadok_podklyucheniya_k_vpn.docx | Порядок подключения к VPN | IT | department | USR009 |
| DOC058 | poryadok_sozdaniya_rezervnyh_kopiy.docx | Порядок создания резервных копий | IT | department | USR010 |
| DOC059 | poryadok_uvedomleniya_o_tehnicheskih_rabotah.docx | Порядок уведомления о технических работах | IT | all | USR008 |
| DOC060 | poryadok_vosstanovleniya_dannyh.docx | Порядок восстановления данных | IT | all | USR009 |
| DOC061 | poryadok_zakrytiya_dostupa_uvolennogo.docx | Порядок закрытия доступа уволенного сотрудника | IT | department | USR010 |
| DOC062 | pravila_hraneniya_rezervnyh_kopiy.pdf | Правила хранения резервных копий | IT | department | USR008 |
| DOC063 | pravila_ispolzovaniya_korporativnoy_pochty.pdf | Правила использования корпоративной почты | IT | all | USR009 |
| DOC064 | pravila_ispolzovaniya_oblachnyh_servisov.pdf | Правила использования облачных сервисов | IT | all | USR010 |
| DOC065 | pravila_ispolzovaniya_vneshnih_nositeley.pdf | Правила использования внешних носителей | IT | all | USR008 |
| DOC066 | pravila_naznacheniya_prav_dostupa.pdf | Правила назначения прав доступа | IT | department | USR009 |
| DOC067 | reglament_obnovleniya_programmnogo_obespecheniya.pdf | Регламент обновления программного обеспечения | IT | department | USR010 |
| DOC068 | reglament_reakcii_na_informacionnyy_incident.pdf | Регламент реакции на информационный инцидент | IT | department | USR008 |
| DOC069 | reglament_sozdaniya_uchetnyh_zapisey.pdf | Регламент создания учётных записей | IT | department | USR009 |
| DOC070 | reglament_testirovaniya_rezervnogo_vosstanovleniya.pdf | Регламент тестирования резервного восстановления | IT | department | USR010 |
| DOC071 | reglament_upravleniya_kompyuternym_oborudovaniem.pdf | Регламент управления компьютерным оборудованием | IT | department | USR008 |
| DOC072 | reglament_zakupki_oborudovaniya.pdf | Регламент закупки оборудования | IT | department | USR009 |
| DOC073 | standart_inventarizacii_it_aktivov.pdf | Стандарт инвентаризации IT-активов | IT | department | USR010 |
| DOC074 | standart_priema_it_obrashcheniy.pdf | Стандарт приёма IT-обращений | IT | department | USR008 |
| DOC075 | instrukciya_po_formirovaniyu_voronki_prodazh.docx | Инструкция по формированию воронки продаж | Sales | department | USR011 |
| DOC076 | instrukciya_po_podgotovke_otcheta_o_prodazhah.docx | Инструкция по подготовке отчёта о продажах | Sales | department | USR012 |
| DOC077 | instrukciya_po_rabote_s_poteryannymi_sdelkami.docx | Инструкция по работе с потерянными сделками | Sales | department | USR013 |
| DOC078 | instrukciya_po_vedeniyu_klientskoy_bazy.docx | Инструкция по ведению клиентской базы | Sales | department | USR011 |
| DOC079 | poryadok_podgotovki_dogovornogo_predlozheniya.docx | Порядок подготовки договорного предложения | Sales | department | USR012 |
| DOC080 | poryadok_provedeniya_analiza_potrebnostey.docx | Порядок проведения анализа потребностей | Sales | department | USR013 |
| DOC081 | poryadok_raboty_s_obrashcheniyami_klientov.docx | Порядок работы с обращениями клиентов | Sales | department | USR011 |
| DOC082 | poryadok_raboty_s_reklamaciyami_klientov.docx | Порядок работы с рекламациями клиентов | Sales | department | USR012 |
| DOC083 | poryadok_uchyota_vstrech_s_klientami.docx | Порядок учёта встреч с клиентами | Sales | department | USR013 |
| DOC084 | pravila_hraneniya_perepiski_s_klientami.pdf | Правила хранения переписки с клиентами | Sales | department | USR011 |
| DOC085 | pravila_podgotovki_kommercheskogo_raschyota.pdf | Правила подготовки коммерческого расчёта | Sales | department | USR012 |
| DOC086 | pravila_podgotovki_kommercheskih_prezentaciy.pdf | Правила подготовки коммерческих презентаций | Sales | department | USR013 |
| DOC087 | pravila_soglasovaniya_skidok.pdf | Правила согласования скидок | Sales | department | USR011 |
| DOC088 | reglament_kvalifikacii_potencialnogo_klienta.pdf | Регламент квалификации потенциального клиента | Sales | department | USR012 |
| DOC089 | reglament_peredachi_klienta_mezhdu_menedzherami.pdf | Регламент передачи клиента между менеджерами | Sales | department | USR013 |
| DOC090 | reglament_provedeniya_demonstracii_produkta.pdf | Регламент проведения демонстрации продукта | Sales | department | USR011 |
| DOC091 | reglament_soglasovaniya_usloviy_postavki.pdf | Регламент согласования условий поставки | Sales | department | USR012 |
| DOC092 | standart_obsluzhivaniya_klientov.pdf | Стандарт обслуживания клиентов | Sales | department | USR013 |
| DOC093 | standart_otveta_na_vhodyashchiy_zapros.pdf | Стандарт ответа на входящий запрос | Sales | department | USR011 |
| DOC094 | standart_podgotovki_kommercheskogo_predlozheniya.pdf | Стандарт подготовки коммерческого предложения | Sales | department | USR012 |
| DOC095 | standart_soprovozhdeniya_klienta_posle_prodazhi.pdf | Стандарт сопровождения клиента после продажи | Sales | department | USR013 |
| DOC096 | standart_telefonnyh_peregovorov.pdf | Стандарт телефонных переговоров | Sales | department | USR011 |
| DOC097 | standart_vzaimodeystviya_s_novym_klientom.pdf | Стандарт взаимодействия с новым клиентом | Sales | department | USR012 |
| DOC098 | poryadok_rassmotreniya_sluzhebnyh_zaprosov.docx | Порядок рассмотрения служебных запросов | Administrative | all | USR014 |
| DOC099 | pravila_bronirovaniya_peregovornyh.docx | Правила бронирования переговорных | Administrative | all | USR015 |
| DOC100 | pravila_organizacii_korporativnyh_meropriyatiy.pdf | Правила организации корпоративных мероприятий | HR | all | USR004 |
| DOC101 | poryadok_predostavleniya_administrativnogo_dostupa.docx | Порядок предоставления административного доступа | IT | admin | USR001 |