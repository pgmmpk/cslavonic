# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_any_normalization(self):
        for word in ('бж҃їѧ', 'бж҃і\u0308ѧ'):
            self.assertEqual(expand_titlo(word), 'бо́жїѧ')
        self.assertEqual(expand_titlo('сп҃с\u0438\u0300'), 'спасѝ')

if __name__ == '__main__':
    unittest.main()
