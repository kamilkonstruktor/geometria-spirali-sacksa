"""Weryfikuje dwa certyfikaty bloków liczb złożonych. Python 3.9+, bez zależności."""

import json
from decimal import Decimal
from pathlib import Path


def sprawdz(dane, P, Q, poczatkowy_indeks, promien):
    """U₀=0, U₁=1, Uₙ₊₂=P·Uₙ₊₁−Q·Uₙ. Sprawdzamy blok od −promien do +promien."""
    okres = dane["period"]
    szerokosc = dane["width"]
    poczatek = dane["shift_start"]
    if (okres <= 0 or (poczatek, szerokosc) != (-promien, 2*promien+1)
            or dane.get("start_index", 0) != poczatkowy_indeks
            or (dane.get("P", 1), dane.get("Q", -1)) != (P, Q)):
        raise ValueError("Parametry certyfikatu różnią się od parametrów przykładu.")
    # Decimal czyta pełny zapis K również w Pythonie z limitem cyfr dla int(str).
    K = int(Decimal(dane["K"]))
    pokrycie = [bytearray(okres) for _ in range(szerokosc)]
    # W drugim ciągu okres zaczyna się od n=1. Indeks zero badamy osobno.
    brak_dla_zera = set(range(poczatek, poczatek+szerokosc)) if poczatkowy_indeks else set()
    iloczyn = 1
    def dzielnik(wiersz):
        m = int(wiersz["divisor"])
        if not 1 < m < K+poczatek:
            raise ValueError(f"Dzielnik {m} nie jest właściwy.")
        reszta = K % m
        if reszta != int(wiersz["K_mod_divisor"]):
            raise ValueError(f"Błędna reszta K dla m = {m}.")
        brak_dla_zera.difference_update(j for j in range(poczatek, poczatek+szerokosc)
                                       if (reszta+j) % m == 0)
        return m, reszta

    for wiersz in dane["rows"]:
        m, reszta = dzielnik(wiersz)
        iloczyn *= m
        t = wiersz["period"]
        if t <= 0 or okres % t != 0:
            raise ValueError(f"Błędny okres dla m = {m}.")
        powtorzenia = bytes([1]) * (okres // t)
        para = (1, P % m) if poczatkowy_indeks else (0, 1)
        a, b = para
        for n in range(t):
            pierwsza_kolumna = -(a + reszta + poczatek) % m
            for i in range(pierwsza_kolumna, szerokosc, m):
                pokrycie[i][n::t] = powtorzenia
            a, b = b, (P*b-Q*a) % m
        if (a, b) != para:
            raise ValueError(f"Po {t} krokach nie wróciła para {para} modulo {m}.")
    for wiersz in dane.get("initial_rows", []):
        m, _ = dzielnik(wiersz)
        iloczyn *= m
    if brak_dla_zera:
        raise ValueError(f"Brak dzielnika dla indeksu 0 i przesunięć {sorted(brak_dla_zera)}.")
    if iloczyn != int(Decimal(dane["modulus"])):
        raise ValueError("Iloczyn dzielników różni się od modułu zapisanego w certyfikacie.")
    for i, kolumna in enumerate(pokrycie):
        if 0 in kolumna:
            raise ValueError(f"Brak dzielnika dla n = {poczatkowy_indeks+kolumna.index(0)}, j = {poczatek+i}.")
    return (okres + poczatkowy_indeks) * szerokosc


if __name__ == "__main__":
    for plik, P, Q, start, promien in (("fibonacci-7.json", 1, -1, 0, 3),
                                       ("ciag-21.json", 7, 6, 1, 10)):
        dane = json.loads(Path(__file__).with_name(plik).read_text(encoding="utf-8"))
        ile = sprawdz(dane, P, Q, start, promien)
        liczba_par = f"{ile:,}".replace(",", " ")
        print(f"{plik}: każda z {liczba_par} par (indeks, przesunięcie) ma właściwy dzielnik.")
