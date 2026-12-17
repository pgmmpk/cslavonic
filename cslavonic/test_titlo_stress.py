# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_one_stress(self):
        self.assertEqual(expand_titlo('крⷭ҇ти́телѧ'), 'крести́телѧ')
        self.assertEqual(expand_titlo('чⷭ҇тны́ѧ'), 'честны́ѧ')
        self.assertEqual(expand_titlo('крⷭ҇тъ'), 'кре́стъ')
        self.assertEqual(expand_titlo('прпⷣбномч҃никъ'), 'преподобному́ченикъ')

if __name__ == '__main__':
    unittest.main()
