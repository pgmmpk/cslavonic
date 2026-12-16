# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_cyrillic_only(self):
        self.assertEqual(expand_titlo('Спⷭ҇лъ'), 'Спа́слъ')
        self.assertEqual(expand_titlo('сп҃се'), 'Спа́се')

if __name__ == '__main__':
    unittest.main()
