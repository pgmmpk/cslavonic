# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_first_rule_wins(self):
        self.assertEqual(expand_titlo('кр҃стъ'), 'кре́стъ')

if __name__ == '__main__':
    unittest.main()
