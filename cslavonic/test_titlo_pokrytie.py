# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_without_pokrytie(self):
        self.assertEqual(expand_titlo('гдⷭь'), expand_titlo('гдⷭ҇ь'))
        self.assertEqual(expand_titlo('хрⷭто́ва'), expand_titlo('хрⷭ҇то́ва'))

if __name__ == '__main__':
    unittest.main()
