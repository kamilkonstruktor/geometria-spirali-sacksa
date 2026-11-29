"""Odtwarza ryciny w katalogu grafiki. Wymaga NumPy i Matplotlib."""

import argparse
import csv
from math import isqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Patch, Rectangle, Wedge
import numpy as np

from sprawdz import BAZA
from obroty import po_obrocie, udzial_luk


ROOT = Path(__file__).resolve().parent
JEZYK = "pl"
PAPIER, ATRAMENT, ZIELEN, RDZA = "#fbfaf5", "#193e38", "#267767", "#bc482e"
JASNY, LINIA = "#e0ebe5", "#c4d5ca"
TAU = 2 * np.pi
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "text.color": ATRAMENT, "axes.labelcolor": ATRAMENT,
                     "axes.facecolor": PAPIER, "figure.facecolor": PAPIER})


def tekst(pl, en):
    return en if JEZYK == "en" else pl


def liczba(wartosc, miejsca=0):
    zapis = f"{wartosc:,.{miejsca}f}"
    return tekst(zapis.replace(",", " ").replace(".", ","), zapis)


def podpis_zlozenia(k):
    if k == 1:
        return tekst("Pełne koło", "Full disk")
    return tekst(f"Złożenie na {k}", f"{k} sectors")


def sito(limit, najwiekszy_dzielnik=None):
    p = np.ones(limit + 1, dtype=bool)
    p[:2] = False
    granica = isqrt(limit) if najwiekszy_dzielnik is None else min(isqrt(limit), najwiekszy_dzielnik)
    for d in range(2, granica + 1):
        if p[d]:
            p[d*d::d] = False
    return p


def grupy_kierunkow(sito_p):
    """Dokładne zestawy etykiet według lokalnego kontrastu z atlasu."""
    limit = len(sito_p) - 1
    liczby = np.flatnonzero(sito_p)[1:]  # 2 nie uczestniczy w porównaniu nieparzystych.
    q = np.sqrt(liczby).astype(int)
    grupy = np.zeros(liczby.size, dtype=np.uint16)
    offset = isqrt(limit) + 4
    stale = np.arange(-offset, offset + 1)[:, None]
    for bit, (m, b) in enumerate(BAZA):
        k_os = np.arange(isqrt(limit) // m + 2)
        wartosci = (m*k_os)**2 + b*k_os + stale
        dol = np.maximum(0, 2*m*m*k_os + b - m)
        gora = 2*m*m*k_os + b + m
        skalowane = 4*m*m*wartosci
        dostepne = ((dol**2 <= skalowane) & (skalowane < gora**2) &
                    (wartosci <= limit) & (wartosci % 2 == 1))
        trafienia = dostepne & sito_p[np.clip(wartosci, 0, limit)]
        def sumy(mask):
            return np.pad(np.cumsum(mask, axis=1, dtype=np.int32), ((0, 0), (1, 0)))
        wszystkie, pierwsze = sumy(dostepne), sumy(trafienia)

        dol = 2*m*q + b - m
        skalowane = 4*m*m*liczby
        j = q - ((dol > 0) & (skalowane < dol**2)) + (skalowane >= (dol + 2*m)**2)
        pasuje = (j >= 0) & (j % m == 0)
        k = j[pasuje] // m
        c = liczby[pasuje] - (m*k)**2 - b*k
        od = np.maximum(0, k - 96//m)
        do = np.minimum(k_os[-1], k + 96//m) + 1
        krok = 2 if (m*m + b) % 2 == 0 else 1
        def proba(stala):
            r = stala + offset
            return (pierwsze[r, do] - pierwsze[r, od], wszystkie[r, do] - wszystkie[r, od])
        hit, ile = proba(c)
        hit, ile = hit - 1, ile - 1
        hit_minus, ile_minus = proba(c - krok)
        hit_plus, ile_plus = proba(c + krok)
        gestszy = (hit * ile_minus >= hit_minus * ile) | (hit * ile_plus >= hit_plus * ile)
        wyroznij = (hit >= 6) & (ile >= 12) & (ile_minus >= 12) & (ile_plus >= 12) & gestszy
        grupy[pasuje] |= wyroznij.astype(np.uint16) << bit
    return liczby, grupy


def xy(r, kat):
    return r * np.cos(kat), r * np.sin(kat)


def luk(t):
    r = np.sqrt(t*t + t + 41)
    return r, TAU * (r - t)  # Odejmowanie t wybiera gładką gałąź między całkowitymi próbkami.


def zloz(kat, k):
    kat = kat % TAU  # Punkty oddalone o pełen obrót mają to samo położenie.
    if k == 1:
        return kat
    w = TAU / k
    return w - np.abs(kat % (2*w) - w)


def plansza(tytul, opis, w, h):
    fig = plt.figure(figsize=(w, h))
    fig.text(.045, .94, tytul, fontsize=23, fontfamily="DejaVu Serif", weight="bold", va="top")
    fig.text(.046, .94 - .49/h, opis, fontsize=11, va="top")
    return fig


def zapisz(fig, nazwa):
    folder = ROOT / tekst("grafiki", "grafiki/en")
    folder.mkdir(parents=True, exist_ok=True)
    fig.savefig(folder / nazwa, dpi=155)
    plt.close(fig)


def kadr(ax, lim):
    ax.set(xlim=lim[:2], ylim=lim[2:], aspect="equal")
    ax.axis("off")


def spirala(sito_p):
    maksimum = 65536
    ns = np.flatnonzero(sito_p[:maksimum+1])
    r = np.sqrt(ns)
    x, y = xy(r, TAU*r)
    ts = np.arange(256)
    na_luku = sito_p[ts*ts + ts + 41]
    px, py = xy(*luk(ts))
    cx, cy = xy(*luk(np.linspace(0, 255, 5101)))
    fig = plansza(tekst("Łuk wielomianu Eulera na spirali Sacksa", "Euler’s polynomial on the Sacks spiral"),
                  tekst("Zielone punkty oznaczają liczby pierwsze. Wyróżniona krzywa przechodzi przez wartości t² + t + 41.",
                        "Green points are primes. The highlighted curve passes through the values of t² + t + 41."), 10, 5.15)
    pola = fig.subplots(1, 2, gridspec_kw={"wspace": .15})
    fig.subplots_adjust(left=.035, right=.965, bottom=.09, top=.77)
    for ax in pola:
        ax.scatter(x, y, s=1.5, c=ZIELEN, alpha=.59, linewidths=0)
        ax.plot(cx, cy, color=RDZA, lw=1.25)
    caly, detal = pola
    kadr(caly, (-268, 268, -268, 268))
    caly.add_patch(Circle((0, 0), 256, fill=False, edgecolor=LINIA, lw=.7))
    caly.plot([25, 54, 54, 25, 25], [-16, -16, 15, 15, -16], lw=1.2, color=ATRAMENT)
    caly.set_title(tekst("Liczby do 65 536", "Integers up to 65,536"), color=ATRAMENT)
    kadr(detal, (25, 54, -16, 15))
    detal.scatter(px[na_luku], py[na_luku], c=RDZA, s=20, linewidths=0)
    detal.scatter(px[~na_luku], py[~na_luku], marker="s", facecolor=PAPIER, edgecolor=RDZA, s=29)
    detal.set_title(tekst("Powiększenie ramki", "Detail of the boxed area"), color=ATRAMENT)
    for t, label, pozycja in [(39, tekst("1 601 · pierwsza", "1,601 · prime"), (27, 10.5)),
                              (40, f"{liczba(1681)} = 41²", (43, 6))]:
        detal.annotate(label, (px[t], py[t]), pozycja, fontsize=9, weight="bold",
                       bbox=dict(facecolor=PAPIER, edgecolor="none", pad=2),
                       arrowprops=dict(arrowstyle="-", color=ATRAMENT, lw=.8))
    fig.text(.5, .042, tekst("Na łuku   ●  pierwsza      □  złożona", "On the arc   ●  prime      □  composite"),
             ha="center", color=RDZA)
    zapisz(fig, "spirala.png")


def zlozenia(sito_p):
    p = np.flatnonzero(sito_p[:65537])
    r = np.sqrt(p)
    rr, tt = luk(np.linspace(40, 255, 2000))
    r0, t0 = luk(100)
    # Kliknięcia z dwóch czerwonych szkiców w pokazanym zakresie promieni, do 0,01 jednostki.
    szkice = {
        4: [(167.87, 120.44), (96.56, 112.79), (51.66, 103.14), (30.15, 96.13),
            (6.98, 85.57), (1.92, 82.68)],
        6: [(31.89, 53.09), (45.88, 50.48), (58.61, 46.60), (69.49, 41.12),
            (85.34, 32.22), (92.89, 26.41), (98.92, 21.76), (110.01, 12.07), (121.12, 1.44)],
    }
    fig = plansza(tekst("Złożenia jednego łuku", "Folding a single arc"),
                  tekst("Ten sam fragment krzywej i te same liczby pierwsze po nałożeniu wycinków koła.",
                        "The same curve segment and the same primes after the sectors are folded together."), 11, 4.65)
    osie = fig.subplots(1, 4, gridspec_kw={"wspace": .14})
    fig.subplots_adjust(left=.035, right=.97, top=.72, bottom=.21)
    for ax, k in zip(osie, (1, 2, 4, 6)):
        w = 360 / k
        # Wspólna skala promienia i położenie początku w obrębie właściwego wycinka.
        wykres = (-265, 265, -265, 265) if k == 1 else {
            2: (-265, 265, -133, 397), 4: (-137, 393, -137, 393),
            6: (-137, 393, -155, 375)}[k]
        kadr(ax, wykres)
        ax.add_patch(Wedge((0, 0), 256, 0, w, facecolor=JASNY, edgecolor=LINIA, lw=.8))
        ax.scatter(*xy(r, zloz(TAU*r, k)), s=.45, c=ZIELEN, alpha=.48, linewidths=0)
        ax.plot(*xy(rr, zloz(tt, k)), color=RDZA, lw=1.6)
        if k in szkice:
            x, y = np.array(szkice[k]).T
            ax.scatter(x, y, s=22, facecolors="none", edgecolors=ATRAMENT, linewidths=.9, zorder=4)
            promienie = np.hypot(x, y)
            delta = 40.75 / (promienie + np.sqrt(promienie**2-40.75))
            odstep = promienie * np.abs(np.arctan2(y, x) - zloz(TAU*(.5+delta), k))
            print(tekst(f"Szkic na {k}: {len(x)} kliknięć, największy odstęp na okręgu {max(odstep):.3f}.",
                        f"Fold into {k} sectors: {len(x)} clicks, maximum distance along the circle {max(odstep):.3f}."))
        ax.plot(*xy(r0, zloz(t0, k)), marker="D", color=RDZA, mec=PAPIER, ms=5.5, mew=.8)
        ax.set_title(podpis_zlozenia(k), fontsize=12, weight="bold", color=ATRAMENT)
        stopnie = liczba(np.rad2deg(zloz(t0, k)), 1)
        ax.text(.5, -.10, tekst(f"Kąt punktu {stopnie}°", f"Point at {stopnie}°"), transform=ax.transAxes, ha="center")
    fig.text(.5, .067, tekst("◆   10 141 = 100² + 100 + 41. Po każdym złożeniu promień pozostaje ten sam.",
                             "◆   10,141 = 100² + 100 + 41. Each fold preserves the radius."), ha="center", color=RDZA)
    fig.text(.5, .023, tekst("○   Punkty kliknięte na dwóch odręcznych szkicach.", "○   Clicks from two hand-drawn traces."),
             ha="center", color=ATRAMENT)
    zapisz(fig, "zlozenia.png")


def wycinki(p, grupy):
    przypadki = [(1, "180°", 180, 270), (17, tekst("60° i 180°", "60° and 180°"), 240, 270),
                 (179, tekst("0°, 60°, 120°, 180° i 300°", "0°, 60°, 120°, 180°, and 300°"), 120, 240)]
    fig = plansza(tekst("Koncentracja punktów w wycinkach koła", "Where the points cluster"),
                  tekst("Nad kołami podano kierunki łuków, a pod kołami kąty położenia punktów w zaznaczonym wycinku. Liczby do miliona.",
                        "Arc directions are shown above each disk. Below are the shaded sector and its share of the points. Integers up to one million."), 11.3, 5.15)
    osie = fig.subplots(1, 3)
    fig.subplots_adjust(left=.035, right=.965, wspace=.10, top=.74, bottom=.20)
    for ax, (maska, tytul, lo, hi) in zip(osie, przypadki):
        grupa = p[grupy == maska]
        r = np.sqrt(grupa)
        kat = (r % 1) * 360
        wewnatrz = (lo <= kat) & (kat < hi)
        kadr(ax, (-1060, 1060, -1060, 1060))
        ax.add_patch(Circle((0, 0), 1000, facecolor="#f0f3ed", edgecolor=LINIA, lw=1))
        ax.add_patch(Wedge((0, 0), 1000, lo, hi, facecolor="#f3d9c6", edgecolor=RDZA, lw=.8))
        for wybrane, kolor in [(~wewnatrz, ZIELEN), (wewnatrz, RDZA)]:
            ax.scatter(*xy(r[wybrane], np.deg2rad(kat[wybrane])), s=2.0, c=kolor, linewidths=0, alpha=.86)
        ax.plot(0, 0, "+", color=ATRAMENT, ms=5, mew=.7)
        ax.set_title(tytul, fontsize=10.3, weight="bold", color=ATRAMENT)
        licznik = int(wewnatrz.sum())
        udzial = liczba(100*licznik/len(grupa), 1)
        opis = f"{lo}–{hi}°     {liczba(licznik)} {tekst('z', 'of')} {liczba(len(grupa))}    ({udzial}%)"
        ax.text(.5, -.078, opis, transform=ax.transAxes, ha="center", fontsize=10)
        print(tekst(f"{tytul}: {licznik} / {len(grupa)} w wycinku {lo}–{hi}°.",
                    f"{tytul}: {licznik} / {len(grupa)} in the {lo}–{hi}° sector."))
    fig.text(.5, .06, tekst("Pierwsze dwa wycinki wybrano wzrokowo. Granice trzeciego wynikają z reguły przypisania.",
                            "I chose the first two sectors by eye. The direction assignment rule fixes the boundaries of the third."),
             ha="center", fontsize=9)
    zapisz(fig, "wycinki.png")


def kontrola_wycinka(sito_p, grupa):
    limit = len(sito_p) - 1
    okno = np.zeros(2*limit + 1, dtype=bool)
    for k in range(isqrt(2*limit)//3 + 1):
        okno[9*k*k + 2*k + 1 : 9*k*k + 4*k + 1] = True
    assert okno[grupa].all()
    pierwsze_okna = okno[:limit+1]
    pozostale = ~pierwsze_okna
    pozostale[0] = False  # Porównujemy dodatnie liczby.
    po_sicie = sito(limit, 97)
    nazwy = tekst(("W oknach", "Poza oknami"), ("Inside the intervals", "Outside the intervals"))
    for nazwa, zbior in zip(nazwy, (pierwsze_okna, pozostale)):
        pierwsze, razem, pozostaje = sito_p[zbior].sum(), zbior.sum(), po_sicie[zbior].sum()
        print(tekst(f"{nazwa}: {pierwsze} pierwszych / {razem} liczb. Po sicie do 97 pozostaje {pozostaje} kandydatów.",
                    f"{nazwa}: {pierwsze} primes / {razem} integers. Sieving through 97 leaves {pozostaje} candidates."))
    dalsze = sito(2*limit)[limit+1:]
    drugie_okna = okno[limit+1:]
    for nazwa, zbior in zip(nazwy, (drugie_okna, ~drugie_okna)):
        pierwsze, razem = dalsze[zbior].sum(), zbior.sum()
        print(tekst(f"{nazwa} w następnym milionie: {pierwsze} pierwszych / {razem} liczb.",
                    f"{nazwa} in the next million: {pierwsze} primes / {razem} integers."))


def odbicie_wycinka(grupa):
    r = np.sqrt(grupa)
    kat = TAU * (r % 1)
    wybrany, = np.flatnonzero(grupa == 711563)
    assert len(grupa) == 341 and np.all((kat > TAU/3) & (kat < 2*TAU/3))
    assert np.allclose(zloz(kat, 4) + zloz(kat, 6), TAU/6, atol=2e-14, rtol=0)
    fig = plansza(tekst("Dlaczego ćwiartka i szósta część dają odbicie?", "Why do the two folds give mirror images?"),
                  tekst("Na pełnym kole zielone punkty mają kąty od 120° do 180°, a rdzawe od 180° do 240°. Po złożeniu zachowują kolor.",
                        "On the full disk, green points lie from 120° to 180° and rust-coloured points from 180° to 240°. Colours follow the points."), 11.3, 5.25)
    osie = fig.subplots(1, 3, gridspec_kw={"wspace": .25})
    fig.subplots_adjust(left=.04, right=.96, top=.73, bottom=.22)
    for ax, k in zip(osie, (1, 4, 6)):
        lim = (-1050, 1050, -1050, 1050) if k == 1 else (-45, 1075, -45, 1075)
        kadr(ax, lim)
        ax.add_patch(Wedge((0, 0), 1000, 0, 360/k, facecolor="#f3f3ec", edgecolor=LINIA))
        lo, hi = (120, 240) if k == 1 else (0, 60)
        ax.add_patch(Wedge((0, 0), 1000, lo, hi, facecolor=JASNY, edgecolor=LINIA))
        axe = np.pi if k == 1 else np.pi/6
        x, y = xy(1000, axe)
        ax.plot([0, x], [0, y], color=ATRAMENT, lw=.9, ls=(0, (4, 3)))
        zobacz = zloz(kat, k)
        for wez, kolor in ((kat < np.pi, ZIELEN), (kat >= np.pi, RDZA)):
            ax.scatter(*xy(r[wez], zobacz[wez]), s=4.8, color=kolor, alpha=.82, linewidths=0)
        ax.plot(*xy(r[wybrany], zobacz[wybrany]), "D", ms=7.8, mfc=ATRAMENT, mec="white", mew=1)
        ax.set_title(podpis_zlozenia(k), weight="bold", fontsize=12, color=ATRAMENT)
        stopnie = liczba(np.rad2deg(zobacz[wybrany]), 1)
        ax.text(.5, -.085, tekst(f"◆  711 563 pod kątem {stopnie}°", f"◆  711,563 at {stopnie}°"),
                transform=ax.transAxes, ha="center")
    fig.text(.5, .065, tekst("W dwóch prawych kadrach linia przerywana ma kąt 30°. Każda para obrazów leży symetrycznie względem niej.",
                             "The dashed line in the two right-hand panels lies at 30°. Each pair of images is symmetric across it."),
             ha="center", fontsize=10)
    zapisz(fig, "odbicie-4-6.png")


def luki_po_obrocie():
    fig = plansza(tekst("Co dzieje się z pozycjami po obrocie?", "Which positions does a rotation fill?"),
                  tekst("Po obrocie punktu odczytuję jego nową pozycję na tym samym zwoju i zaokrąglam ją do liczby całkowitej.",
                        "After rotating a point, I read its new position on the same turn and round to the nearest integer."), 11, 4.9)
    lewa = fig.add_axes([.075, .24, .415, .42])
    prawa = fig.add_axes([.595, .235, .345, .435])
    lewa.set(xlim=(-.65, 8.55), ylim=(-.6, 1.55), yticks=[], xticks=range(9),
             xticklabels=range(16, 25), xlabel=tekst("Pozycja docelowa", "Destination position"))
    lewa.set_title(tekst("Zwój od 16 do 24", "The turn from 16 to 24"), loc="left", weight="bold", fontsize=12, color=ATRAMENT, pad=14)
    lewa.set_aspect("equal")
    for y, k in [(1, 4), (0, 6)]:
        trafienia = [po_obrocie(4, d, 1/k) for d in range(9)]
        lewa.text(-.62, y, f"{360//k}°", ha="right", va="center", fontsize=9.5)
        for i in range(9):
            ile = trafienia.count(i)
            lewa.add_patch(Rectangle((i-.43, y-.39), .86, .78,
                                     facecolor=(PAPIER, JASNY, RDZA)[ile],
                                     edgecolor=RDZA if ile == 0 else LINIA, ls="--" if ile == 0 else "-"))
            lewa.text(i, y, str(ile), ha="center", va="center", fontsize=11,
                      weight="bold" if ile != 1 else "normal", color="white" if ile == 2 else ATRAMENT)
    lewa.tick_params(axis="x", length=0, colors=ATRAMENT)
    for spine in lewa.spines.values():
        spine.set_visible(False)
    dlugosci = np.array([3, 5, 9, 17, 33, 65, 129, 257, 513, 1025, 1897])
    udzialy = [100*udzial_luk(int(L)//2) for L in dlugosci]
    prawa.plot(dlugosci, udzialy, "o-", lw=1.7, ms=4, color=ZIELEN)
    prawa.axhline(100/3, color=RDZA, ls="--", lw=1)
    prawa.text(3.2, 33.57, tekst("⅓ pełnego zakresu kątów", "⅓ of all rotation angles"), color=RDZA, fontsize=9)
    prawa.set(xscale="log", xlim=(2.8, 2450), ylim=(26.4, 34.4), yticks=(27, 30, 33),
              xlabel=tekst("Liczba pozycji w zwoju", "Positions on the turn"))
    prawa.set_xticks([3, 33, 129, 513, 1897], ["3", "33", "129", "513", liczba(1897)])
    prawa.set_yticks([27, 30, 33], ["27%", "30%", "33%"])
    prawa.set_title(tekst("Udział kątów z jedną luką", "Fraction of angles leaving one gap"),
                    loc="left", weight="bold", fontsize=12, color=ATRAMENT, pad=14)
    prawa.spines[["top", "right"]].set_visible(False)
    prawa.spines[["bottom", "left"]].set_color(LINIA)
    prawa.tick_params(colors=ATRAMENT, which="both", length=3)
    fig.text(.5, .065, tekst("Każda kratka liczy punkty po jednym obrocie. Przy 60° liczby 16 i 24 trafiają na 17, a pozycja 21 jest pusta.",
                             "Each cell counts points after one rotation. At 60°, both 16 and 24 land on 17, leaving position 21 empty."),
             ha="center", fontsize=10)
    zapisz(fig, "obrot-jednego-zwoju.png")


def slady_na_trzy():
    fig = plansza(tekst("Czy dwie krzywe biegną tym samym śladem?", "Do the two curves follow the same path?"),
                  tekst("Złożenie na trzy przy c = 41. Po lewej zielona linia pochodzi z kierunku 60°, a przerywana z 300°.",
                        "Three-sector fold with c = 41. In the left panel, the green curve comes from 60° and the dashed curve from 300°."), 11, 4.95)
    lewa, prawa = fig.subplots(1, 2)
    fig.subplots_adjust(left=.09, right=.955, bottom=.23, top=.67, wspace=.36)
    d = np.linspace(0, 2.20, 2201)
    for srodek in (0, 1, 2):
        lewa.axvspan(max(0, srodek-1/6), srodek+1/6, color=JASNY, linewidth=0)
    for faza, kolor, styl in [(1/6, ZIELEN, "-"), (5/6, RDZA, "--")]:
        kat = np.rad2deg(zloz(TAU*(d+faza), 3))
        # Przy trzech częściach oba brzegi szwu koła trafiają na różne półproste.
        kat[np.r_[False, np.abs(np.diff(kat)) > 100]] = np.nan
        lewa.plot(d, kat, color=kolor, ls=styl, lw=1.7)
    lewa.set(xlim=(0, 2.20), ylim=(-3, 123), yticks=(0, 60, 120),
             xlabel=tekst("Parametr d rosnący w stronę środka", "Parameter d (increases toward the centre)"),
             ylabel=tekst("Kąt po złożeniu (°)", "Angle after folding (°)"))
    lewa.set_title(tekst("Odcinki dokładnego pokrycia", "Intervals of exact overlap"),
                   loc="left", weight="bold", fontsize=12, color=ATRAMENT, pad=12)
    lewa.set_xticks([0, .5, 1, 1.5, 2], ["0", liczba(.5, 1), "1", liczba(1.5, 1), "2"])
    r = np.geomspace(150, 10000, 200)
    lam1, lam2 = 41-1/4, 1-41-25/36
    d1 = lam1 / (r + np.sqrt(r*r-lam1))
    d2 = lam2 / (r + np.sqrt(r*r-lam2))
    kat1 = zloz(TAU*(1/2+d1), 3)
    kat2 = zloz(TAU*(5/6+d2), 3)
    odstep = r * np.abs(kat1-kat2)
    assert np.allclose(odstep, np.pi*(1/18+d1*d1+d2*d2), atol=1e-10, rtol=0)
    prawa.plot(r, odstep, color=ZIELEN, lw=2)
    prawa.axhline(np.pi/18, color=RDZA, lw=1.1, ls="--")
    prawa.text(160, .163, f"π/18 ≈ {liczba(np.pi/18, 4)}", fontsize=9, color=RDZA)
    prawa.set(xscale="log", xlim=(145, 10500), ylim=(.154,.302),
              xlabel=tekst("Promień r", "Radius r"), ylabel=tekst("Odstęp wzdłuż okręgu", "Distance along the circle"))
    prawa.set_xticks([150, 500, 2000, 10000], ["150", "500", liczba(2000), liczba(10000)])
    odleglosci = [.17, .20, .24, .28]
    prawa.set_yticks(odleglosci, [liczba(v, 2) for v in odleglosci])
    prawa.set_title(tekst("Odstęp w drugiej parze łuków", "Separation of the second pair"),
                    loc="left", weight="bold", fontsize=12, color=ATRAMENT, pad=12)
    for ax in (lewa, prawa):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color(LINIA)
        ax.tick_params(colors=ATRAMENT, which="both", length=3)
    fig.text(.5, .057, tekst("Po lewej zacienione przedziały obejmują wspólny przebieg obu krzywych. Po prawej porównuję punkty na tym samym promieniu.",
                             "Shading marks where both curves coincide. The right panel compares points at the same radius."),
             ha="center", fontsize=9.5)
    zapisz(fig, "slady-na-trzy.png")


def podzielnosc():
    with (ROOT / "wyniki.csv").open() as f:
        p, atlas12, atlas24, seria = np.array(list(csv.reader(f))[1:], dtype=int).T
    fig = plansza(tekst("Podzielność w czterech zestawach kierunków", "Divisibility with four sets of directions"),
                  tekst("Każda kolumna to jeden możliwy dzielnik pierwszy p, od 101 do 997. Po prawej podano liczbę zielonych kolumn.",
                        "Each column is a candidate prime divisor p from 101 to 997. The totals at right count the green columns."), 11, 4.3)
    ax = fig.add_axes([.24, .24, .66, .47])
    wyniki = [atlas12 == 0, atlas24 == 0, seria < 24, seria < 30]
    nazwy = tekst(("12 wybranych kątów", "24 wybrane kąty", "24 co 15°", "30 co 12°"),
                  ("12 selected angles", "24 selected angles", "24 spaced by 15°", "30 spaced by 12°"))
    for i, (dobre, nazwa) in enumerate(zip(wyniki, nazwy)):
        ax.bar(np.arange(len(p)), .64, width=.88, bottom=i-.32, color=np.where(dobre, ZIELEN, "#e9baa4"), linewidth=0)
        ax.text(-3, i, nazwa, ha="right", va="center", fontsize=12)
        ax.text(len(p)+1, i, f"{dobre.sum()} / {len(p)}", va="center", weight="bold", fontsize=11)
    ax.set(xlim=(-.6,len(p)-.4), ylim=(3.52, -.52))
    ax.axis("off")
    for i in [0, 30, 65, 105, len(p)-1]:
        ax.text(i, 3.74, str(p[i]), ha="center", fontsize=9)
    fig.legend(handles=[Patch(facecolor=ZIELEN, label=tekst("Zgodność z podzielnością dla każdego n ≥ 1", "Agrees with divisibility for every n ≥ 1")),
                        Patch(facecolor="#e9baa4", label=tekst("Istnieje błędne wskazanie podzielności", "Can give a false positive"))],
               frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(.53,.035))
    zapisz(fig, "podzielnosc.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the Sacks spiral figures.")
    parser.add_argument("--lang", choices=("pl", "en"), default="pl", help="figure language (default: pl)")
    JEZYK = parser.parse_args().lang
    sito_p = sito(1_000_000)
    spirala(sito_p)
    zlozenia(sito_p)
    p, grupy = grupy_kierunkow(sito_p)
    wycinki(p, grupy)
    kontrola_wycinka(sito_p, p[grupy == 179])
    odbicie_wycinka(p[grupy == 179])
    luki_po_obrocie()
    slady_na_trzy()
    podzielnosc()
