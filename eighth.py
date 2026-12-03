def bin_to_dec(binarni_cislo):
    binarni_cislo = int(binarni_cislo)
    vysledek = 0
    i=0
    while binarni_cislo > 0:
        binr = binarni_cislo
        binarni_cislo = binarni_cislo//10
        binr %= 10
        vysledek += binr*pow(2,i)
        i += 1
    return vysledek


def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128
