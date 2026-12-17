from cslavonic.convert import expand_titlo


def test_expand_titlo():
    result = expand_titlo('ꙗ҆́кѡ да бл҃гоꙋгоди́тъ бг҃ꙋ')

    assert result == 'ꙗ҆́кѡ да благоꙋгоди́тъ бо́гу'


def test_any_normalization():
    for word in ('бж҃їѧ', 'бж҃і\u0308ѧ'):
        assert expand_titlo(word) == 'бо́жїѧ'
    assert expand_titlo('сп҃с\u0438\u0300') == 'спасѝ'


def test_hidden_vowels():
    for word, full in [('мч҃нкъ', 'му́ченикъ'), ('мч҃нцы', 'му́ченицы'), ('мч҃нче', 'му́чениче'),
                       ('сщ҃енномч҃нка', 'свѧщенному́ченика'), ('ᲂу҆ч҃нкѝ', 'ᲂу҆ченикѝ'), ('ᲂу҆ч҃нїе', 'ᲂу҆че́нїе'),
                       ('воскрⷭ҇нїе', 'воскресе́нїе'), ('воскрⷭ҇нъ', 'воскре́сенъ'), ('воскрⷭ҇ною', 'воскре́сною'),
                       ('влⷣчцы', 'влады́чицы'), ('првⷣнъ', 'пра́веденъ'), ('првⷣна', 'пра́ведна'), ('млⷣнцъ', 'младе́нецъ')]:
        assert expand_titlo(word) == full


def test_digit():
    result = expand_titlo('а҃\u0456 рк҃г')

    assert result == '11 123'


def test_more_digits():
    result = expand_titlo('\u043f\u0483')
    assert result == '80'

    result = expand_titlo(':\u043f\u0483.')
    assert result == ':80.'

    result = expand_titlo(' \u043f\u0483 ')
    assert result == ' 80 '

    result = expand_titlo('҂ацп҃а')
    assert result == '1981'


def test_first_rule_wins():
    assert expand_titlo('кр҃стъ') == 'кре́стъ'


def test_cyrillic_only():
    assert expand_titlo('Спⷭ҇лъ') == 'Спа́слъ'
    assert expand_titlo('Сп҃се') == 'Спа́се'


def test_missing_rules():
    for word, full in [('бж҃є́ственна', 'божє́ственна'), ('а҆́г҃глъ', 'а҆́нгелъ'), ('равноа́гг҃еленъ', 'равноа́нгеленъ'),
                       ('нбⷭ҇ѣ', 'небе́сѣ'), ('нбⷭ҇ный', 'небе́сный'), ('блж҃еннагѡ', 'блаженнагѡ'), ('ндⷧ҇ѧ', 'недѣ́лѧ'),
                       ('пнⷣльникъ', 'понедѣ́льникъ'), ('ст҃телє', 'свѧти́телє'), ('бл҃гочⷭ҇тивъ', 'благоче́стивъ'),
                       ('ѡ҆чⷭ҇ти', 'ѡ҆чи́сти')]:
        assert expand_titlo(word) == full


def test_without_pokrytie():
    assert expand_titlo('гдⷭь') == expand_titlo('гдⷭ҇ь')
    assert expand_titlo('хрⷭто́ва') == expand_titlo('хрⷭ҇то́ва')


def test_one_stress():
    assert expand_titlo('крⷭ҇ти́телѧ') == 'крести́телѧ'
    assert expand_titlo('чⷭ҇тны́ѧ') == 'честны́ѧ'
    assert expand_titlo('крⷭ҇тъ') == 'кре́стъ'
    assert expand_titlo('прпⷣбномч҃никъ') == 'преподобному́ченикъ'


def test_source_case():
    for word, full in [('бг҃а', 'бо́га'), ('Бг҃а', 'Бо́га'), ('гдⷭ҇ь', 'госпо́дь'), ('Гдⷭ҇ь', 'Госпо́дь'),
                       ('сп҃се́нїе', 'спасе́нїе'), ('приснодв҃ы', 'приснодѣ́вы'), ('Мч҃нкъ', 'Му́ченикъ'), ('Оу҆ч҃нкъ', 'Оу҆чени́къ'),
                       ('БГ҃А', 'БО́ГА'), ('ГДⷭ҇Ь', 'ГОСПО́ДЬ'), ('І҆И҃СЪ', 'І҆ИСꙊ́СЪ'), ('ХРⷭ҇ТО́СЪ', 'ХРИСТО́СЪ')]:
        assert expand_titlo(word) == full


def test_word_rule_over_general():
    for word, full in [('бж҃е', 'бо́же'), ('сп҃са', 'спа́са'), ('дш҃е', 'ду́ше'), ('ст҃а', 'свѧ́та'),
                       ('цр҃кве', 'це́ркве'), ('цр҃квей', 'це́рквей'), ('цр҃кве́й', 'церкве́й')]:
        assert expand_titlo(word) == full


def test_stress():
    for word, full in [('дх҃омъ', 'ду́хомъ'), ('сн҃омъ', 'сы́номъ'), ('сн҃ове', 'сы́нове'), ('сн҃ови', 'сы́нови')]:
        assert expand_titlo(word) == full


def test_stress_where_the_word_has_one():
    for word, full in [('ᲂу҆ч҃нкъ', 'ᲂу҆чени́къ'), ('ᲂу҆чн҃цы', 'ᲂу҆чени́цы'), ('бл҃гость', 'бла́гость'), ('бл҃же', 'бла́же'),
                       ('пребл҃гъ', 'пребла́гъ'), ('сп҃сꙋ', 'спа́сꙋ'), ('сп҃совъ', 'спа́совъ'), ('прⷭ҇нѡ', 'при́снѡ'),
                       ('бз҃ѣ', 'бо́зѣ'), ('ст҃ѣ', 'свѧ́тѣ'), ('дх҃ови', 'ду́хови'), ('прⷣтча', 'предте́ча')]:
        assert expand_titlo(word) == full


def test_israel_with_z():
    assert expand_titlo('і҆и҃ль') == 'і҆зра́иль'
    assert expand_titlo('І҆и҃лєвъ') == 'І҆зра́илєвъ'


def test_litany_and_praise_words():
    for word, full in [('гдⷭ҇ень', 'госпо́день'), ('гдⷭ҇рѣ', 'госуда́рѣ'), ('гдⷭ҇рнѣ', 'госуда́рынѣ'), ('пречⷭ҇тно́е', 'пречестно́е'),
                       ('прчⷭ҇таѧ', 'пречи́стаѧ'), ('прчⷭ҇тнꙋ́ю', 'пречестнꙋ́ю'), ('бл҃гочⷭ҇тїе', 'благоче́стїе'),
                       ('сп҃сомъ', 'спа́сомъ'), ('бг҃оѻц҃ъ', 'богоѻте́цъ'), ('пра̑ѻц҃ъ', 'пра̑ѻтецъ'), ('ѻ҆́ч҃ескихъ', 'ѻ҆те́ческихъ')]:
        assert expand_titlo(word) == full
