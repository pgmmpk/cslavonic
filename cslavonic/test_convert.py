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

    def test_one_stress(self):
        self.assertEqual(expand_titlo('крⷭ҇ти́телѧ'), 'крести́телѧ')
        self.assertEqual(expand_titlo('чⷭ҇тны́ѧ'), 'честны́ѧ')
        self.assertEqual(expand_titlo('крⷭ҇тъ'), 'кре́стъ')
        self.assertEqual(expand_titlo('прпⷣбномч҃никъ'), 'преподобному́ченикъ')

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
