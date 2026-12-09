# -*- coding: utf-8 -*-
"""Sprawdzian kalendarza handlowego (poland_holidays.py — ten sam, ktory jedzie na sklepy).
Uruchom: python test_handel.py   (nie wymaga Windows ani pycaw)"""

import datetime

from poland_holidays import get_trade_sundays, is_trade_day


def d(rok, miesiac, dzien):
    return datetime.date(rok, miesiac, dzien)


def demo():
    # --- Niedziele handlowe 2026 (gov.pl) ---
    n2026 = get_trade_sundays(2026)
    assert d(2026, 1, 25) in n2026, "ostatnia niedziela stycznia"
    assert d(2026, 3, 29) in n2026, "niedziela palmowa (Wielkanoc 5.04.2026)"
    assert d(2026, 4, 26) in n2026
    assert d(2026, 6, 28) in n2026
    assert d(2026, 8, 30) in n2026
    # od 2025 trzy niedziele przed Wigilia (6.12.2026 grala cisza w Sulkowicach)
    assert d(2026, 12, 6) in n2026 and d(2026, 12, 13) in n2026 and d(2026, 12, 20) in n2026
    assert len(n2026) == 8

    # 2025: Boze Narodzenie w czwartek - inny uklad, ta sama pulapka
    n2025 = get_trade_sundays(2025)
    assert {d(2025, 12, 7), d(2025, 12, 14), d(2025, 12, 21)} <= set(n2025)

    # 2027: 25.12 wypada w sobote
    n2027 = get_trade_sundays(2027)
    assert {d(2027, 12, 5), d(2027, 12, 12), d(2027, 12, 19)} <= set(n2027)

    # 2028: 24.12 w niedziele - Wigilia wolna, handlowe 3, 10, 17
    n2028 = get_trade_sundays(2028)
    assert d(2028, 12, 24) not in n2028
    assert {d(2028, 12, 3), d(2028, 12, 10), d(2028, 12, 17)} <= set(n2028)

    # Pelne listy wg ustawy, 2027-2030 zgodne z kalendarzswiat.pl (sprawdzone 9.12.2026)
    oficjalne = {
        2025: "26.01 13.04 27.04 29.06 31.08 07.12 14.12 21.12",
        2026: "25.01 29.03 26.04 28.06 30.08 06.12 13.12 20.12",
        2027: "31.01 21.03 25.04 27.06 29.08 05.12 12.12 19.12",
        2028: "30.01 09.04 30.04 25.06 27.08 03.12 10.12 17.12",
        2029: "28.01 25.03 29.04 24.06 26.08 09.12 16.12 23.12",
        2030: "27.01 14.04 28.04 30.06 25.08 08.12 15.12 22.12",
    }
    for rok, lista in oficjalne.items():
        wyliczone = " ".join(x.strftime("%d.%m") for x in get_trade_sundays(rok))
        assert wyliczone == lista, (rok, wyliczone)

    # --- Czy wolno grac ---
    assert not is_trade_day(d(2026, 7, 26)), "zwykla niedziela = cisza (zgloszenie z Bielskiej)"
    assert is_trade_day(d(2026, 7, 26), sunday_inverted=True), "Krotka 2a handluje w niehandlowe"
    assert is_trade_day(d(2026, 7, 25)), "sobota"
    assert is_trade_day(d(2026, 12, 20)), "niedziela handlowa - ma grac"
    assert is_trade_day(d(2026, 12, 6)), "pierwsza z trzech grudniowych - ma grac"
    assert not is_trade_day(d(2026, 12, 24)), "Wigilia wolna od handlu"
    assert not is_trade_day(d(2026, 12, 24), sunday_inverted=True)
    assert not is_trade_day(d(2026, 8, 15)), "swieto ma zamykac takze sklepy z odwroconymi..."
    assert not is_trade_day(d(2026, 8, 15), sunday_inverted=True), "...niedzielami"

    print("OK - kalendarz handlowy: niedziele handlowe 2025-2030 i swieta licza sie poprawnie")


if __name__ == "__main__":
    demo()
