"""Obroty jednego zwoju Sacksa i porównanie z wykresem biegunowym. Python 3.9+."""

from math import floor, fsum, sqrt, tau


def faza(q, indeks):
    """Część obrotu odpowiadająca pozycji między kwadratami q² i (q+1)²."""
    return indeks / (sqrt(q*q + indeks) + q)


def po_obrocie(q, indeks, obrot):
    """Obraca punkt, po czym zaokrągla indeks. Połówki zaokrąglamy w górę."""
    f = (faza(q, indeks) + obrot) % 1
    return floor(f * (2*q + f) + 0.5) % (2*q + 1)


def przedzialy_luk(q):
    """Przedziały kątów od pierwszego do ostatniego przekroczenia danego progu."""
    L = 2*q + 1
    przed_szew = faza(q, L - 0.5)
    za_szwem = 1 + faza(q, 0.5)
    for s in range(L):
        # Najwcześniej próg przechodzi jeden z sąsiadów miejsca zawinięcia.
        z_lewej = przed_szew - faza(q, L - s - 1)
        z_prawej = za_szwem - faza(q, L - s)
        yield min(z_lewej, z_prawej), faza(q, s + 0.5)


def udzial_luk(q):
    return fsum(koniec - poczatek for poczatek, koniec in przedzialy_luk(q))


def kontrola_malego_zwoju(q):
    """Niezależnie mierzy udział, obracając wszystkie punkty między każdą parą zmian."""
    L = 2*q + 1
    zmiany = {0., 1.}
    for d in range(L):
        for i in range(L):
            zmiany.add((faza(q, i+0.5) - faza(q, d)) % 1)
    zmiany = sorted(zmiany)
    dlugosci = []
    for a, b in zip(zmiany, zmiany[1:]):
        if b-a < 1e-14:  # Ten sam próg przy arytmetyce zmiennoprzecinkowej.
            continue
        obraz = {po_obrocie(q, d, (a+b)/2) for d in range(L)}
        assert L - len(obraz) in (0, 1)
        if len(obraz) < L:
            dlugosci.append(b-a)
    return fsum(dlugosci)


def pola_biegunowe(q, k):
    """Numery pól po złożeniu przez obrót i wspólnej korekcie fazy."""
    L = 2*q + 1
    srodek = q*q + q
    krok = L * k / tau
    a = floor(krok + 0.5)
    pola = [(a*srodek + floor(krok*(d-q) + 0.5)) % L for d in range(L)]
    wzor = [(a*(q*q+d)) % L for d in range(L)]
    return a, pola, wzor


if __name__ == "__main__":
    for q in range(1, 11):
        assert abs(kontrola_malego_zwoju(q) - udzial_luk(q)) < 1e-12
    for k in (4, 6):
        q = 4
        print(f"{360//k}° na zwoju 16–24:",
              [q*q + po_obrocie(q, d, 1/k) for d in range(2*q+1)])
    for q in (4, 16, 64, 256, 948):
        L = 2*q + 1
        udzial = udzial_luk(q)
        print(f"L = {L:4d}   udział kątów z luką {udzial:.6%}   "
              f"L · (1/3 − udział) = {L*(1/3-udzial):.6f}")
    for q, k in [(177, 2), (178, 2), (354, 1)]:
        a, pola, wzor = pola_biegunowe(q, k)
        trafienia = sum(x == y for x, y in zip(pola, wzor))
        print(f"L = {2*q+1}, k = {k}, a = {a}: {len(set(pola))} zajętych pól, "
              f"{trafienia} pozycji zgodnych ze wzorem.")
