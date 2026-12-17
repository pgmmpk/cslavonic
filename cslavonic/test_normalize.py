from cslavonic.normalize import explode_nfd


def test():
    nset = set(explode_nfd('ᲂу҆спе́нїю'))

    assert nset == {'ѹ҆спе́нїю', 'ѹ҆спе́нїю', '\u1c82у҆спе́нїю', '\u1c82у҆спе́нїю'}
