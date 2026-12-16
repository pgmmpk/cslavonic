# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class TestConvert(unittest.TestCase):

    def test_expand_titlo(self):

        result = expand_titlo('ꙗ҆́кѡ да бл҃гоꙋгоди́тъ бг҃ꙋ')

        self.assertEqual(result, 'ꙗ҆́кѡ да благоꙋгоди́тъ Бо́гу')

    def test_any_normalization(self):
        for word in ('бж҃їѧ', 'бж҃і\u0308ѧ'):
            self.assertEqual(expand_titlo(word), 'бо́жїѧ')
        self.assertEqual(expand_titlo('сп҃с\u0438\u0300'), 'спасѝ')

    def test_hidden_vowels(self):
        for word, full in [('мч҃нкъ', 'му́ченикъ'), ('мч҃нцы', 'му́ченицы'), ('мч҃нче', 'му́чениче'),
                           ('сщ҃енномч҃нка', 'свѧщенному́ченика'), ('ᲂу҆ч҃нкѝ', 'ᲂу҆ченикѝ'), ('ᲂу҆ч҃нїе', 'ᲂу҆че́нїе'),
                           ('воскрⷭ҇нїе', 'воскресе́нїе'), ('воскрⷭ҇нъ', 'воскре́сенъ'), ('воскрⷭ҇ною', 'воскре́сною'),
                           ('влⷣчцы', 'влады́чицы'), ('првⷣнъ', 'пра́веденъ'), ('првⷣна', 'пра́ведна'), ('млⷣнцъ', 'младе́нецъ')]:
            self.assertEqual(expand_titlo(word), full)

    def test_digit(self):

        result = expand_titlo('а҃\u0456 рк҃г')

        self.assertEqual(result, '11 123')

    def test_more_digits(self):

        result = expand_titlo('\u043f\u0483')
        self.assertEqual(result, '80')

        result = expand_titlo(':\u043f\u0483.')
        self.assertEqual(result, ':80.')

        result = expand_titlo(' \u043f\u0483 ')
        self.assertEqual(result, ' 80 ')

        result = expand_titlo('҂ацп҃а')
        self.assertEqual(result, '1981')

if __name__ == '__main__':
    unittest.main()
