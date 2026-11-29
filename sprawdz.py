"""Kontrola podzielności opisana w README. Python 3.9+, bez zależności."""

import argparse
import csv
import sys
from fractions import Fraction
from math import floor, gcd, isqrt


# Kolejność pierwszych 12 kierunków jest także kolejnością etykiet na rysunku.
BAZA = [(1, 1), (1, 0), (2, 1), (2, 3), (3, 1), (3, 2), (3, 4), (3, 5),
        (4, 1), (4, 3), (4, 5), (4, 7)]
DODATKOWE = [(5, b) for b in (1, 2, 3, 4, 6, 7, 8, 9)] + [(7, b) for b in (1, 3, 11, 13)]
KATY = [Fraction(b, 2 * m) for m, b in BAZA + DODATKOWE]
POL = Fraction(1, 2)
KOLUMNY = ("p", "bledne_stany_12", "bledne_stany_24", "najdluzsza_seria_regularna")


def pierwsza(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def rozpoznaj_rzad(n):
    """Zwraca nachylenie b/m i wysokość Λ, gdy reguła jednoznacznie rozpoznaje łuk."""
    q = isqrt(n)
    if q == 0:
        return None
    v = n - q*q
    D = 1
    while (D+1)**3 <= q:
        D += 1
    for m in range(1, D+1):
        b = (2*m*v + q) // (2*q)  # Jedynym kandydatem jest najbliższy licznik.
        H = m*v - b*q
        if gcd(m, b) == 1 and 2*D*abs(H) < q:
            return Fraction(b, m), Fraction(4*m*H-b*b, 4*m*m)
    return None


def stany_zwoju():
    """Zwraca j_s - q w każdym przedziale części ułamkowej pierwiastka."""
    granice = sorted({(s + POL) % 1 for s in KATY} | {Fraction(0), Fraction(1)})
    return [[floor((lo + hi) / 2 + POL - s) for s in KATY]
            for lo, hi in zip(granice, granice[1:])]


def maski_reszt(p):
    """Bit r w tabeli dla x oznacza, że x² - r jest kwadratem modulo p."""
    minus_kwadraty = sum(1 << i for i in {(-y * y) % p for y in range(p)})
    pelna = (1 << p) - 1
    maski = []
    for x in range(p):
        przesun = x * x % p
        obrot = (minus_kwadraty << przesun) | (minus_kwadraty >> (p - przesun))
        maski.append(obrot & pelna)
    return maski


def atlas(p, maski, stany):
    """Liczby par (przedział, q modulo p) przepuszczających niezerową resztę."""
    fazy = [s.numerator * pow(s.denominator, -1, p) % p for s in KATY]
    niezerowe = (1 << p) - 2
    bledne12 = bledne24 = 0
    podwojone = maski + maski  # Umożliwia przejście przez zero modulo p.
    for stan in stany:
        indeksy = [(a + e) % p for a, e in zip(fazy, stan)]
        for q in range(p):
            mozliwe = niezerowe
            for liczba, i in enumerate(indeksy, start=1):
                mozliwe &= podwojone[q + i]
                if not mozliwe:
                    break
                if liczba == 12:
                    bledne12 += 1
            if mozliwe:
                bledne24 += 1
    return bledne12, bledne24


def najdluzsza_seria(p, maski):
    """Największe L, dla którego x² - a jest kwadratem przez L kolejnych x, a ≠ 0."""
    najdluzsza = 0
    cykl = maski + maski
    for start in range(p):
        mozliwe = (1 << p) - 2
        for x in range(start, start + p):
            mozliwe &= cykl[x]
            if not mozliwe:
                break
            najdluzsza = max(najdluzsza, x - start + 1)
    return najdluzsza


def przepuszcza(n, p, m, b):
    # j = floor(sqrt(n) + 1/2 - b/(2m)), z dokładną granicą całkowitą.
    j = (isqrt(4 * m * m * n) + m - b) // (2 * m)
    H = m * (n - j * j) - b * j
    delta = (b * b - 4 * m * H) % p
    return delta == 0 or pow(delta, (p - 1) // 2, p) == 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="wypisz pełną tabelę zamiast podsumowania")
    args = parser.parse_args()
    stany = stany_zwoju()
    wyniki = []
    for p in range(101, 998):
        if pierwsza(p):
            maski = maski_reszt(p)
            wyniki.append((p, *atlas(p, maski, stany), najdluzsza_seria(p, maski)))
    if args.csv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(KOLUMNY)
        writer.writerows(wyniki)
        return
    print(f"Dzielniki pierwsze: {len(wyniki)}. Przedziały kąta: {len(stany)}.")
    for i, nazwa in [(1, "12 wybranych kątów"), (2, "24 wybrane kąty")]:
        print(f"{nazwa}: {sum(w[i] == 0 for w in wyniki)} / {len(wyniki)}")
    for k in (12, 24, 30):
        print(f"Równomierne {k}: {sum(w[3] < k for w in wyniki)} / {len(wyniki)}")
    n, p = 368103311, 181
    assert pierwsza(n) and n % p and all(przepuszcza(n, p, *d) for d in BAZA + DODATKOWE)
    print(f"Kontrprzykład: {n} jest liczbą pierwszą i daje resztę {n % p} przy dzieleniu przez {p}, "
          f"choć żaden z 24 wybranych kierunków nie wyklucza {p}.")
    luk_eulera = (Fraction(1), Fraction(163, 4))
    assert rozpoznaj_rzad(644047) == luk_eulera
    assert all(rozpoznaj_rzad(q*q+q+41) == luk_eulera for q in range(739, 1000))
    print("Wartości q²+q+41 na zwojach 739–999: każdy z 261 punktów ma rząd Λ = 163/4.")


if __name__ == "__main__":
    main()
