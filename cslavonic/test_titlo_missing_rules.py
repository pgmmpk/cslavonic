# coding: utf-8
from __future__ import print_function, unicode_literals

import unittest
from cslavonic.convert import expand_titlo

class Test(unittest.TestCase):

    def test_missing_rules(self):
        for word, full in [('бж҃є́ственна', 'божє́ственна'), ('а҆́г҃глъ', 'а҆́нгелъ'), ('равноа́гг҃еленъ', 'равноа́нгеленъ'),
                           ('нбⷭ҇ѣ', 'небе́сѣ'), ('нбⷭ҇ный', 'небе́сный'), ('блж҃еннагѡ', 'блаженнагѡ'), ('ндⷧ҇ѧ', 'недѣ́лѧ'),
                           ('пнⷣльникъ', 'понедѣ́льникъ'), ('ст҃телє', 'свѧти́телє'), ('бл҃гочⷭ҇тивъ', 'благоче́стивъ'),
                           ('ѡ҆чⷭ҇ти', 'ѡ҆чи́сти')]:
            self.assertEqual(expand_titlo(word), full)

if __name__ == '__main__':
    unittest.main()
