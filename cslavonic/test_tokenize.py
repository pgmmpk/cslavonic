from cslavonic.tokenize import tokenize


def test_smoke():
    out = list(tokenize('Чи́нъ ѡ҆свѧще́нїѧ колесни́цы.'))

    assert out == ['Чи́нъ', ' ', 'ѡ҆свѧще́нїѧ', ' ', 'колесни́цы', '.']


def test_spaces():
    out = list(tokenize('Чи́нъ  ѡ҆свѧще́нїѧ \t\tколесни́цы.\n'))

    assert out == ['Чи́нъ', '  ', 'ѡ҆свѧще́нїѧ', ' \t\t', 'колесни́цы', '.', '\n']


def test_numerals():
    out = list(tokenize('blah 10 10.23 11,234 2,234,567.99 blah'))

    assert out == ['blah', ' ', '10', ' ', '10.23', ' ', '11,234', ' ', '2,234,567.99', ' ', 'blah']


def test_cu_numerals():
    out = list(tokenize('blah ҂асл҃д'))

    assert out == ['blah', ' ', '҂асл҃д']


def test_titlo():
    out = list(tokenize('ꙗ҆́кѡ да бл҃гоꙋгоди́тъ бг҃ꙋ,'))
    assert out == ['ꙗ҆́кѡ', ' ', 'да', ' ', 'бл҃гоꙋгоди́тъ', ' ', 'бг҃ꙋ', ',']


def test_unnormalized():
    out = list(tokenize('по́мощи, нижѐ  тѧжча́йшагѡ'))
    assert out == ['по́мощи', ',', ' ', 'нижѐ', '  ', 'тѧжча́йшагѡ']


def test_small_letters():
    out = list(tokenize('ꙗ҆́кѡ новосажᲁе́нїѧ ма̑сличнаѧ'))
    assert out == ['ꙗ҆́кѡ', ' ', 'новосажᲁе́нїѧ', ' ', 'ма̑сличнаѧ']


def test_greek_polytonic():
    out = list(tokenize('γλωσσαλγία'))
    assert out == ['γλωσσαλγία']
