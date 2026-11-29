# Geometria łuków na spirali Sacksa

[English version](README.en.md)

*To zapis moich hobbystycznych eksperymentów — kod i opis wyników przygotowałem z pomocą AI, a notatka nie była recenzowana naukowo.*

Na wykresie liczb pierwszych zaznaczyłem odręcznie kilka gęstych, zakrzywionych pasm. Gdy pogrupowałem punkty według kierunków łuków, wszystkie **341 punktów** jednej grupy znalazło się między 120° a 240°. Sprawdziłem, skąd biorą się te granice i czy w takim obszarze łatwiej trafić na liczbę pierwszą.

[Porównanie złożeń na 4 i 6](#zlozenia-4-6) · [Obrót jednego zwoju](#obrot-zwoju) · [Certyfikaty bloków 7 i 21](#przesuniecia)

## Łuk wielomianu Eulera

Na spirali Sacksa liczba $n$ leży w odległości $\sqrt n$ od środka. Jej kąt to część ułamkowa $\sqrt n$ pomnożona przez 360°. Dlatego kwadraty leżą dokładnie na prawo od środka. Na rysunku linia łączy wartości $t^2+t+41$ dla kolejnych całkowitych $t$. Od $t=0$ do $t=39$ wszystkie są pierwsze. Dla $t=40$ otrzymujemy $41^2$. Robert Sacks opisał też rodziny łuków o innych kierunkach, w tym 60° i 300°. [Równania i rysunki Sacksa](https://www.numberspiral.com/p/quad.html)

![Spirala i powiększenie dwóch kolejnych punktów łuku. Liczba 1 601 jest pierwsza, a 1 681 to kwadrat liczby 41.](grafiki/spirala.png)

## Ten sam łuk po złożeniu koła

Dzielę koło na równe wycinki i nakładam je na pierwszy, odbijając lustrzanie co drugi. Odległość każdego punktu od środka pozostaje stała. Widać to na fragmencie łuku Eulera od $t=40$ do $t=255$. Po złożeniu łuk zmienia kierunek tam, gdzie wcześniej przecinał granicę wycinka. Romb oznacza tę samą liczbę we wszystkich czterech widokach.

![Łuk na pełnym kole, po złożeniu na dwa, cztery i sześć. Romb oznacza liczbę pierwszą 10 141. Puste kółka pochodzą z odręcznych szkiców.](grafiki/zlozenia.png)

Na dwóch prawych wykresach puste kółka pokazują, gdzie kliknąłem podczas rysowania. Wybrałem po jednym czerwonym śladzie pasującym do łuku Eulera. W pokazanym zakresie przypada na nie 6 kliknięć w ćwiartce i 9 w szóstej części koła. Gdy porównuję kliknięcie z krzywą na tym samym promieniu, w obu szkicach największy odstęp wzdłuż okręgu wynosi mniej niż 0,54 jednostki wykresu. Ten pomiar dotyczy tych dwóch wybranych śladów.

## Rozkład kątowy wybranych grup

Kierunek łuku oznaczam kątem, do którego zbliża się położenie jego punktów daleko od środka spirali. Łuk oznaczony 180° może więc mieć punkty także po prawej stronie wykresu. Dla każdej nieparzystej liczby pierwszej do miliona sprawdzałem 12 kierunków. O przypisaniu decydowały liczba innych pierwszych w pobliżu punktu na danym łuku i ich odsetek w porównaniu z dwoma sąsiednimi łukami. Nad każdym wykresem podaję dokładny zestaw przypisanych kierunków, a pod nim zakres zaznaczonego wycinka. Kąty mierzę od prawej półosi przeciwnie do ruchu wskazówek zegara.

W pierwszej grupie większość punktów leży w dolnej lewej ćwiartce. W trzeciej wszystkie 341 mieści się między 120° a 240° na co trzecim zwoju. Do wyprowadzenia tych granic wystarczają już trzy z pięciu przypisanych kierunków — 60°, 120° i 300°.

![Trzy filtry skupiają w zaznaczonych wycinkach odpowiednio 1362 z 2164, 236 z 677 oraz 341 z 341 punktów.](grafiki/wycinki.png)

<a id="zlozenia-4-6" name="zlozenia-4-6"></a>

### Dlaczego złożenia na 4 i na 6 dają lustrzane obrazy?

Wziąłem te same 341 liczb z trzeciego wykresu. Liczba **711 563** leży początkowo pod kątem 195,1°. Po złożeniu na cztery trafia na 15,1°, a po złożeniu na sześć na 44,9°. Oba położenia są jednakowo odległe od promienia 30°. Taką parę można wskazać dla każdego punktu na rysunku.

![Te same 341 liczb na pełnym kole i po dwóch złożeniach. Romb pokazuje, jak liczba 711 563 przechodzi na drugą stronę osi 30°.](grafiki/odbicie-4-6.png)

Można to policzyć bez rysowania. Dla dowolnego kąta θ od 120° do 240° niech $u$ oznacza jego odległość od 180°. Po złożeniu na pół kąt wynosi 180° − $u$, na cztery wynosi $u$, a na sześć 60° − $u$. **Dwa ostatnie kąty sumują się do 60°, a promień jest ten sam.** To daje dokładne odbicie całego zbioru względem prostej pod kątem 30°. Dowód obejmuje dowolne punkty wyjściowego wycinka, również liczby złożone.

**Czy w tych fragmentach zwojów częściej występują liczby pierwsze?** Policzyłem wszystkie liczby od 1 do miliona w wyznaczonych przedziałach i poza nimi. Każda komórka pokazuje, ile liczb pierwszych przypada na wszystkie liczby w danym zbiorze.

| Obszar | Przed sitem | Po sicie do 97 |
| --- | ---: | ---: |
| W wyznaczonych przedziałach | 8 636 / 111 222 (**7,76%**) | 8 636 / 13 367 (**64,61%**) |
| Poza nimi | 69 862 / 888 778 (**7,86%**) | 69 862 / 107 417 (**65,04%**) |

Do kolumny „po sicie” biorę liczby od 2 wzwyż i wykreślam te złożone, które mają dzielnik pierwszy do 97 włącznie. W obu porównaniach odsetek pierwszych w wyznaczonych przedziałach jest nieco niższy niż poza nimi. W **następnym milionie** kierunek różnicy się odwraca. Przed sitem w przedziałach wypada 7 873 / 111 090 (**7,09%**), a poza nimi 62 562 / 888 910 (**7,04%**). Złożenie przewiduje kąt punktu z tej grupy. W tych dwóch próbach samo położenie w wycinku nie dawało stałej przewagi przy wyborze liczb pierwszych.

<details>
<summary>Reguła przypisania i wyprowadzenie granic wycinka</summary>

Kierunek ma parametry $(m,b)$ i kąt graniczny $360^\circ s$, gdzie $s=b/(2m)$. Wybieram najmniejsze dodatnie całkowite $m$, dla którego $b=2ms$ jest całkowite. Łuki danego kierunku mają równania $n=(mk)^2+bk+c$, gdzie zmiana stałej $c$ wybiera inny łuk. Obliczam $j=\lfloor\sqrt n+1/2-s\rfloor$ (nawiasy oznaczają zaokrąglenie w dół). Rozpatruję dany kierunek dla $n$, gdy $j=mk$ dla całkowitego $k\ge 0$. Dla kierunków 60°, 120° i 300° wszystkie trzy indeksy muszą być wielokrotnościami 3. Różnią się najwyżej o jeden, więc wszystkie są równe temu samemu $3k$. Przecięcie trzech warunków daje

$$3k+\tfrac13\ \le\ \sqrt n\ <\ 3k+\tfrac23.$$

Po podniesieniu do kwadratu całkowite $n$ zajmują przedział od $9k^2+2k+1$ do $9k^2+4k$ włącznie. Do miliona przedziały te obejmują 111 222 liczby. Po uwzględnieniu gęstości i warunku dokładnego zestawu pięciu kierunków zostaje 341 liczb pierwszych zaznaczonych na rysunku.

Porównuję odsetki pierwszych wśród nieparzystych na łuku $c$ oraz na sąsiadach $c-d$ i $c+d$. Biorę $d=2$, gdy $m^2+b$ jest parzyste, a w pozostałych przypadkach $d=1$. Okno wokół $k$ ma promień $\lfloor 96/m\rfloor$. Pomijam badany punkt. Wymagam co najmniej 12 nieparzystych pozycji w każdej próbie, 6 innych pierwszych na ocenianym łuku i odsetka co najmniej tak dużego jak u słabszego sąsiada. Te umowne ustawienia służą do oglądania sąsiedztwa znanych pierwszych.

</details>

<details>
<summary>Na złożeniu na trzy dwa ślady mogą się pokrywać albo zachowywać odstęp π/18</summary>

Patrząc na zagęszczone pasma, chciałem odróżnić wspólny tor od dwóch bliskich krzywych. Dla $P(t)=9t^2+t+c$ obie strony tego samego wielomianu dają $P(t)$ i $P(-t-1)=9t^2+17t+c+8$. Po uzupełnieniu kwadratu obie mają tę samą stałą λ = $c-1/36$. Na tym samym promieniu $r$ ich kąty w obrotach mają postać $1/6+d$ i $5/6+d$ modulo 1, gdzie $d=r-√(r^2-λ)$. Biorę gałęzie, na których wyrażenie podnoszone do kwadratu przy tym przekształceniu jest dodatnie. Gdy część ułamkowa $1/6+d$ leży między 0 a ⅓, złożenie na trzy nakłada oba ślady dokładnie. Punkty o całkowitych parametrach mogą wypadać w różnych miejscach wspólnej krzywej.

Dla $c=41$, idąc od obwodu do środka, po pierwszym wspólnym odcinku pojawia się jeszcze **sześć**. Odpowiadają im przedziały wokół $d=1,2,3,4,5,6$, sięgające o ⅙ w każdą stronę. Pierwszy z tych powrotów oglądamy między promieniami 25 a około 18,14. Wynika to ze wzoru $r=(d+λ/d)/2$.

![Po lewej kąty dwóch krzywych pokrywają się na całych zaznaczonych przedziałach. Po prawej odstęp innej pary maleje do dodatniej wartości π/18.](grafiki/slady-na-trzy.png)

Druga para to $t^2+t+c$ oraz $9t^2+5t+1-c$. Na odległych zwojach kierunki 180° i 300° przechodzą po złożeniu w ten sam kierunek 60°. Mimo to **odstęp mierzony wzdłuż okręgu o promieniu $r$ dąży do π/18**, w jednostkach promienia wykresu. Aby to sprawdzić, podstawiam λ₁ = $c-1/4$, λ₂ = $1-c-25/36$ oraz dᵢ = λᵢ / ($r$ + √($r^2$ − λᵢ)). Po złożeniu różnica kątów w obrotach wynosi d₁ + d₂. Ponieważ $2r dᵢ=λᵢ+dᵢ^2$, długość między punktami na okręgu wynosi π(1/18 + d₁² + d₂²). Oba dᵢ dążą do zera. Są to własności ciągłych krzywych, na których zaznaczam liczby.

</details>

<details>
<summary>Czy z samej liczby można odczytać, na którym łuku leży?</summary>

Przykładem jest **644 047 = 802² + 802 + 41**. Po odjęciu kwadratu zostaje 843, czyli 802 + 41. W ten sposób rozpoznaję łuk Eulera. Poniższa reguła daje jego punktom jeden poziomy rząd o wysokości **40,75**. Od zwoju 739 działa dla każdego kolejnego punktu tego łuku. Na mniejszych zwojach potrafi pozostawić punkt bez przypisania.

Piszę $q=\lfloor\sqrt n\rfloor$, $v=n-q^2$ i biorę za $D$ część całkowitą pierwiastka sześciennego z $q$. Szukam ułamka nieskracalnego $b/m$ między 0 a 2 włącznie, o mianowniku $m$ ≤ $D$, dla którego **$2D|mv-bq|<q$**. Przyjmuję wtedy $H=mv-bq$ i rząd o wysokości Λ = $H/m-(b/(2m))^2$. Dwa różne ułamki o mianownikach $m$ i $m'$ dzieli co najmniej $1/(mm')$. Suma dopuszczalnych odchyleń od $v/q$ wynosi najwyżej tyle samo, a nierówność jest ostra. Wynik jest więc jednoznaczny. Dla każdej ustalonej rodziny o równaniu $mv=bq+H$ wystarczy poczekać, aż $D$ ≥ $m$ oraz $q>2D|H|$. Wtedy wszystkie jej dalsze punkty otrzymują tę samą wysokość.

Dla tej szerokości przedziałów odsetek **wszystkich liczb naturalnych** otrzymujących rząd dąży do **6/π² ≈ 60,79%**. W jednym zwoju udział długości przedziałów w odcinku od 0 do 2 to średnia z φ($m$)/$m$ dla $m=1,\ldots,D$, gdzie φ zlicza liczniki względnie pierwsze z mianownikiem. Przedziałów jest co najwyżej rzędu $D^2$. W każdym, po przeskalowaniu długości przez $q$, błąd zliczania punktów jest ograniczony stałą, więc błąd udziału jest rzędu $D^2/q$ i dąży do zera. Ze wzoru φ($m$)/$m$ = ∑ μ($d$)/$d$, gdzie suma biegnie po dzielnikach $m$, a μ jest funkcją Möbiusa, wynika, że średnia dąży do 1/ζ(2) = 6/π². Po zwężeniu przedziałów o połowę granica spada do 3/π². Mierzy to zasięg reguły rozpoznawania łuków. [Kod reguły](sprawdz.py) · [Szereg funkcji Möbiusa](https://dlmf.nist.gov/27.4.E5) · [Wartość ζ(2)](https://dlmf.nist.gov/25.6.E1)

</details>

<a id="obrot-zwoju" name="obrot-zwoju"></a>

## Czy po obrocie każda pozycja będzie zajęta?

Na jednym zwoju ponumerowałem wszystkie punkty między kolejnymi kwadratami. Obracam każdy o ten sam kąt. Z nowego kąta odczytuję pozycję na tym zwoju, zaokrąglam do najbliższej liczby całkowitej i zawijam wynik na początek, jeśli przekroczył koniec. Połówki zaokrąglam w górę. Tu liczą się wszystkie pozycje, również te zajmowane przez liczby złożone.

Obie możliwości widać na zwoju **od 16 do 24**. Przy obrocie o 90° każda z dziewięciu pozycji otrzymuje jeden punkt. Przy 60° liczby 16 i 24 trafiają obie na 17. Na pozycję 21 nie trafia nic. Dla **każdego** zwoju i dowolnego kąta każda pozycja zostaje zajęta dokładnie raz albo pojawia się **jedna pusta pozycja i jedna zajęta dwukrotnie**.

![Liczebność dziewięciu pozycji po obrocie o 90° i 60° oraz udział kątów z luką w kolejnych zwojach.](grafiki/obrot-jednego-zwoju.png)

Jak często zdarza się luka? Jeśli wybieram kąt równomiernie z całego obrotu, jej prawdopodobieństwo dla coraz większych zwojów dąży do **⅓**. Dla zwoju o $L$ pozycjach otrzymuję dokładniejsze przybliżenie **$1/3-1/(4L)$**. Przy $L=1897$ daje ono 33,32015%. Zsumowanie długości wszystkich przedziałów kątowych na tym zwoju daje 33,32016%. W ten sposób można oszacować utratę pozycji, zanim narysuje się choć jeden punkt. Pokrewnym zagadnieniem w geometrii cyfrowej zajmowali się Breuils, Cœurjolly i Lachaud, którzy porównują m.in. obroty zachowujące wszystkie piksele obrazu. [Artykuł autorów (2025)](https://jacquesolivierlachaud.github.io/publication/breuils-2025-jmiv/)

<details>
<summary>Skąd bierze się jedna luka, granica ⅓ i poprawka dla skończonego zwoju?</summary>

Na zwoju od $q^2$ do $(q+1)^2-1$ jest $L=2q+1$ pozycji, przy $q$ ≥ 1. Kąt $f$ mierzę w obrotach od początku zwoju. Jego pozycja przed zaokrągleniem to $g(f)=2qf+f^2$ dla 0 ≤ $f$ ≤ 1. Przedłużam tę funkcję przez $g(f+1)=g(f)+L$. Przy obrocie o β, gdzie 0 ≤ β ≤ 1, przesunięcie $g(f+β)-g(f)$ rośnie do punktu $f=1-β$, a potem maleje. Rozpiętość wynosi 2β(1−β) ≤ ½. Po zaokrągleniu wszystkie punkty przesuwają się więc o tę samą liczbę pozycji albo jeden spójny blok punktów przesuwa się o jedną pozycję dalej od reszty. Na początku tego bloku powstaje luka, a na końcu dwa punkty trafiają na tę samą pozycję.

Przy **czterech obrotach po 90°**, z zaokrągleniem po każdym kroku, każdy punkt kończy o jedną pozycję wcześniej dla parzystego $q$, a o jedną później dla nieparzystego $q$. Przy **sześciu obrotach po 60°** analogiczne przesunięcie wynosi −1 dla $L$ o reszcie 1 modulo 6 i +1 dla reszty 5. W tych przypadkach już pojedynczy krok przesuwa wszystkie punkty o zaokrąglone $L/4$ albo $L/6$. Przy reszcie 3 jedno wykonanie kroku 60° tworzy lukę i podwójne trafienie, jak na rysunku.

**Kolejność dwóch odbić też ma znaczenie.** Dla pozycji $d=n-q^2$ odbicie względem osi poziomej, z odczytem i zaokrągleniem indeksu, daje $-d$ modulo $L$. Dla osi pionowej daje $q-d$ modulo $L$. Otrzymuję to, podstawiając do $g$ odpowiednio fazy $-f$ i $1/2-f$ modulo 1. Obie kolejności odbić przesuwają więc o $-q$ lub $+q$ pozycji. Wyniki są cyklicznymi sąsiadami, bo $-2q$ daje resztę 1 modulo $L$. Na przykład dla 900 157 odbicie względem osi pionowej, a potem poziomej daje 899 209. Odwrotna kolejność daje 899 208.

By policzyć udział kątów z luką, oznaczam przez $F(x)$ = √($q^2+x$) − $q$ kąt pozycji $x$ i przedłużam go przez $F(x+L)=F(x)+1$. Dla każdego progu $h=s+1/2$, gdzie $s$ biegnie od 0 do $L-1$, punkt o indeksie $i$ przekracza próg przesunięcia przy obrocie $F(i+h)-F(i)$. Luka trwa od pierwszego do ostatniego takiego przekroczenia. Przedziały dla różnych progów są rozłączne poza ewentualnymi końcami, bo rozpiętość przesunięć nie przekracza ½. Ich długości sumują się do szukanego udziału $R(L)$.

Na przedziale od 0 do $L$ funkcja $F$ jest wklęsła. Wskutek tego ostatnie przekroczenie wypada przy $i=0$, pierwsze zaś przy jednym z dwóch całkowitych sąsiadów punktu $D=L-h$. Pozwala to policzyć wynik w jednym przejściu przez $L$ progów. [Kod obliczający długości przedziałów](obroty.py)

**Wyprowadzenie poprawki.** Gdyby dopuścić ciągłe indeksy, minimum wypadłoby dokładnie w $D$. Przedział dla progu $h$ miałby długość $F(h)+F(L-h)-1$. Suma po wszystkich progach to dwukrotność sumy wartości $F$ w środkach jednostkowych przedziałów, pomniejszona o $L$. Całka z $F$ od 0 do $L$ wynosi $L/2+1/6$ przez podstawienie $x=g(f)$. Druga pochodna $F$ jest jednostajnie rzędu $1/L³$, więc błąd sumy względem całki ma rząd $1/L^2$. Stąd udział dla ciągłych indeksów wynosi ⅓ z błędem rzędu $1/L^2$.

Rzeczywiste minimum bierzemy w $D-1/2$ albo w $D+1/2$. Pochodne w 0 i $L$ liczę od wnętrza zwoju. Do pierwszego rzędu skraca to przedział o połowę mniejszej z dwóch liczb $F'(D)-F'(L)$ oraz $F'(0)-F'(D)$. Błąd na próg ma rząd $1/L³$ z tego samego oszacowania drugiej pochodnej. Dla $z=D/L$ i 0 ≤ $z$ ≤ 1 mamy $F'(Lz)=1/L+(1-2z)/L^2+O(1/L³)$, jednostajnie względem $z$. Ubytek na próg wynosi więc min($z$, $1-z$)/$L^2$ z błędem rzędu $1/L³$. Średnia wartość min($z$, $1-z$) na odcinku od 0 do 1 wynosi ¼. Po zsumowaniu otrzymuję **$R(L)=1/3-1/(4L)+O(1/L^2)$** przy $L=2q+1$. Ostatni składnik oznacza, że dla dostatecznie dużych zwojów błąd przybliżenia jest ograniczony przez stałą razy $1/L^2$.

</details>

<details>
<summary>Kiedy ten sam zwój można porównać ze spiralą biegunową (n, n)?</summary>

Dzielę pełny obrót na $L=2q+1$ równych pól i przypisuję punkt do najbliższego środka pola. Na zwoju Sacksa numer pola wynosi dokładnie $d=n-q^2$, bo $Lf=d+f(1-f)$ różni się od $d$ co najwyżej o ¼ pola. Na wykresie biegunowym kąt liczby $n$ wynosi $n$ radianów. Nakładam $k$ wycinków przez **obrót**, po czym rozwijam jeden wycinek na pełne koło. Kąt ma teraz postać α$n$ modulo 1, gdzie α = $k$/(2π).

Na zwoju $q=177$, przy $k=2$, po jednym wspólnym obrocie **każda z 355 liczb** trafia w pole $113n$ modulo 355. Każde pole jest zajęte raz. Na zwoju z 709 pozycjami, przy $k=1$, wszystkie 709 pól również można obsadzić po jednym razie, ale żadna reguła postaci $an$ modulo 709 nie podaje numeru pola dla całego zwoju po wspólnym obrocie. To rozróżnienie przydaje się, gdy dwa wykresy wyglądają na jednakowo równomierne. Znane ramiona wykresu biegunowego i rolę przybliżeń π pokazuje Grant Sanderson. [Ilustracja autora](https://www.3blue1brown.com/lessons/prime-spirals/)

Kryterium jest krótkie. Niech $a$ będzie najbliższą liczbą całkowitą do $Lα$. Wzór $an$ modulo $L$ działa po dobraniu jednego obrotu dokładnie wtedy, gdy **|$Lα-a$| < $1/(L-1)$**. Istotnie, po ustawieniu środkowej liczby zwoju w środku jej przewidywanego pola błędy na obu końcach wynoszą ±$q(Lα-a)$ pól. Oba mieszczą się w połowie szerokości pola dokładnie pod podanym warunkiem. W drugą stronę, gdy dowolny wspólny obrót działa, błędy wszystkich kolejnych pozycji muszą mieścić się w przedziale szerokości 1. Ich kolejne różnice są przystające do $Lα-a$ modulo $L$. Dla $L$ ≥ 3 co najwyżej jeden taki przyrost może leżeć między −1 a 1, zatem jest stały. W $L-1$ krokach łączna zmiana musi być mniejsza od 1. Równość wyklucza niewymierność α dla całkowitego $k$ ≥ 1. Daje to również konieczność wyboru najbliższego $a$, z dokładnością do wielokrotności $L$.

</details>

## Podzielność a wybór kierunków

W drugim doświadczeniu biorę dowolną dodatnią liczbę całkowitą $n$ i wybieram liczbę pierwszą $p$ jako możliwy dzielnik. Każdy kierunek daje warunek konieczny, aby $p$ dzieliło $n$. Sprawdzam, dla których $p$ spełnienie wszystkich warunków jednocześnie wystarcza do stwierdzenia podzielności.

Przykład dla kierunku 0° można policzyć w pamięci. Weźmy $n=13$. Najbliższą liczbą całkowitą do $\sqrt n$ jest 4, więc różnica między jej kwadratem a 13 wynosi 3. Gdyby 5 dzieliło 13, ta różnica miałaby taką samą resztę z dzielenia przez 5 jak kwadrat liczby 4. Tymczasem kwadraty mogą dawać tylko reszty 0, 1 lub 4. To pozwala wykluczyć 5.

Do 12 kierunków użytych przy kolorowaniu dodałem 12 kolejnych. Sprawdziłem wszystkie 143 możliwe dzielniki pierwsze od 101 do 997. Dla **116** z nich test tych 24 kierunków zgadza się z dzieleniem z resztą dla każdego dodatniego $n$. Przy 24 kierunkach rozmieszczonych równomiernie co 15° takich dzielników jest **124**.

Dla 12 spośród tych 116 dzielników równy rozstaw co 15° dopuszcza fałszywe wskazanie podzielności. Przy jednym z nich, 919, taki przypadek występuje nawet dla 29 równomiernych kierunków. Dla 181 wystarczają 24 kierunki co 15°. Z kolei zestaw nierównomierny dopuszcza 181 jako dzielnik liczby pierwszej 368 103 311, choć reszta z tego dzielenia wynosi 172.

![Każda kolumna to jeden możliwy dzielnik pierwszy. W czterech zestawach test zgadza się z podzielnością dla każdego dodatniego n odpowiednio dla 0, 116, 124 i 143 spośród 143 badanych dzielników.](grafiki/podzielnosc.png)

Gdy znam $p$ i chcę sprawdzić podzielność jednej liczby, wystarczy jedno dzielenie z resztą.

<details>
<summary>Jak sprawdzić regułę dla dowolnie wielkiego n?</summary>

Pierwszy zestaw obejmuje kąty 0°, 45°, 60°, 90°, 120°, 135°, 180°, 225°, 240°, 270°, 300° i 315°. Do zestawu 24 dochodzą pary $(5,b)$ dla $b=1,2,3,4,6,7,8,9$ oraz $(7,b)$ dla $b=1,3,11,13$.

Dla kierunku $s=b/(2m)$ obliczam $j=\lfloor\sqrt n+1/2-s\rfloor$ dla każdego $n$, także wtedy, gdy $j$ nie jest wielokrotnością $m$. Poziom łuku to $H=m(n-j^2)-bj$. Z tożsamości

$$b^2-4mH=(2mj+b)^2-4m^2n$$

wynika, że jeśli $p$ dzieli $n$, to lewa strona jest kwadratem modulo $p$ (wliczam zero). „Kierunek dopuszcza $p$” oznacza spełnienie tego warunku. Ponieważ badane $p$ nie dzielą $2m$, równoważnie można sprawdzać, czy $(j+s)^2-n$ jest kwadratem modulo $p$. Ułamek odczytuje się wtedy za pomocą odwrotności mianownika modulo $p$.

Niech $q=\lfloor\sqrt n\rfloor$ i $\alpha=\sqrt n-q$. Indeks zależy od części ułamkowej przez $j-q=\lfloor\alpha+1/2-s\rfloor$. Wyrażenie pod znakiem zaokrąglenia może przekroczyć próg całkowity najwyżej raz w obrębie zwoju. Dla wybranych 24 kierunków otrzymuję 24 przedziały domknięte z lewej, w których wszystkie wartości $j-q$ są stałe. W każdym wystarczy podstawić wszystkie reszty $q$ i $n$ modulo $p$. To 1 801 608 par (przedział, reszta $q$) dla całej tabeli. Każdy badany stan da się osiągnąć. Dla przedziału $[u,v)$ wybieram coraz większe $q$ o ustalonej reszcie. Długość przedziału $[(q+u)^2,(q+v)^2)$ rośnie, więc w końcu mieści on każdą resztę $n$ modulo $p$.

Przy $K$ równomiernych kierunkach $s=i/K$, dla $i=0,\ldots,K-1$, liczby $x=K(j+s)$ to dokładnie $K$ kolejnych liczb całkowitych w przedziale $(K(\sqrt n-1/2),K(\sqrt n+1/2)]$. Test pyta, czy każde $x^2-a$ jest kwadratem modulo $p$, gdzie $a=K^2n\bmod p$. Gdy $p$ nie dzieli $K$, wszystkie początki serii i reszty $a$ są osiągalne tą samą metodą. Dla niezerowej reszty $a$ najdłuższa seria w badanym zakresie ma 29 wyrazów (przy $p=787$ i $p=919$). Wśród równomiernych zestawów zaczynających się od 0° najmniejsze $K$ dające zgodność ze zwykłą podzielnością dla wszystkich 143 badanych $p$ wynosi więc 30. [Pełna tabela dla 143 dzielników](wyniki.csv)

Pytanie o to, jak długo wartości wielomianu przy kolejnych argumentach mogą być kwadratami modulo $p$, jest w tym przypadku postacią problemu Büchiego w arytmetyce modularnej. [P. Sáez, X. Vidaux i M. Vsemirnov (2015)](https://doi.org/10.1016/j.jnt.2014.10.008) · [Dalsze wyniki tych autorów w otwartym dostępie (2019)](https://arxiv.org/abs/1905.01411)

</details>

<a id="przesuniecia" name="przesuniecia"></a>

## Jedno przesunięcie całego ciągu

Czy można przesunąć **cały ciąg** o jedną stałą $K$, żeby każdy przesunięty wyraz wypadał w środku bloku liczb złożonych? W tym osobnym eksperymencie znalazłem dwa przykłady. Dla każdego ciągu podaję jego własną wartość $K$, która działa przy **każdym indeksie od zera**.

| Ciąg | Gwarancja wokół każdego przesuniętego wyrazu | Cyfry w $K$ |
| --- | --- | ---: |
| 0, 1, 1, 2, 3, 5, … (Fibonacci) | 7 kolejnych złożonych, po 3 z każdej strony | 7 318 |
| 0, 1, 7, 43, 259, … (pomnóż przez 6 i dodaj 1) | 21 kolejnych złożonych, po 10 z każdej strony | 437 |

Ismailescu i współautorzy podali dla Fibonacciego przesunięcie dające blok trzech i zapytali o większe odległości od liczb pierwszych. Dołączone certyfikaty potwierdzają dwa konkretne przypadki ich hipotezy 1. W oznaczeniach autorów są to odpowiednio $(P,Q,d)=(1,-1,4)$ i $(7,6,11)$. Drugi ciąg spełnia również rekurencję $U_{n+2}=7U_{n+1}-6U_n$. [Artykuł, §5–6 i hipoteza 1](https://math.colgate.edu/~integers/z42/z42.pdf)

<details>
<summary>Jak można sprawdzić nieskończony ciąg na komputerze?</summary>

Zaczynam od 0 i 1, a każdy następny wyraz jest sumą poprzednich dwóch. Po wzięciu reszt z dzielenia przez ustalony moduł powrót pary (0, 1) powoduje powtórzenie całego przebiegu. W certyfikacie jest **337 dzielników**, a wszystkie zapisane okresy dzielą **453 600**. Program sprawdza powrót pary dla każdego dzielnika. Następnie dla każdego z 453 600 indeksów i każdego przesunięcia od −3 do 3 sprawdza, że co najmniej jeden z tych dzielników dzieli badaną liczbę. Każdy dzielnik jest większy od 1 i mniejszy od $K-3$. Sprawdzenie 3 175 200 par (indeks, przesunięcie) wystarcza więc dla wszystkich indeksów.

Na przykład $F_{10}=55$. Dla siedmiu kolejnych liczb od $K+52$ do $K+58$ można użyć odpowiednio dzielników **2, 19 441, 2, 7, 2, 3, 2**. W drugim ciągu program sprawdza wszystkich 21 przesunięć dla 5 040 indeksów okresu zaczynającego się od $n=1$, a osobno także dla $n=0$. Razem to 105 861 par. W katalogu projektu polecenie `python3 przesuniecia.py` sprawdza oba certyfikaty bez instalowania bibliotek. [Certyfikat bloku 7](fibonacci-7.json) · [Certyfikat bloku 21](ciag-21.json) · [Kod weryfikatora](przesuniecia.py)

Jeśli dopuścić np. **1% wyjątków w indeksach**, dla każdego z tych ciągów można uzyskać blok dowolnej ustalonej długości. Uzasadnienie korzysta z prostego uśrednienia. Dla długości $w$ wybieram skończony zbiór liczb pierwszych tak duży, aby iloczyn czynników $(1-1/p)$ był mniejszy od $0,01/w$. Jest to możliwe dzięki rozbieżności sumy odwrotności pierwszych. Losuję $K$ równomiernie modulo iloczyn wybranych pierwszych. Dla ustalonego indeksu i jednej pozycji w bloku szansa, że ominie ona wszystkie te dzielniki, wynosi właśnie ten iloczyn. Dla całego bloku szansa choć jednego takiego ominięcia jest mniejsza od 1%. Uśredniając po wspólnym okresie reszt ciągu, dostaję przynajmniej jedno $K$, dla którego co najmniej 99% indeksów ma pełny blok. Mogę zwiększyć $K$ o wielokrotność iloczynu modułów, aż wszystkie dzielniki będą właściwe. Dla każdego nowego rozmiaru bloku dobieram $K$ od nowa.

</details>

## Odtworzenie

Do sprawdzenia tabeli podzielności wystarczy Python 3.9 lub nowszy. W katalogu projektu uruchom `python3 sprawdz.py`. Polecenie `python3 obroty.py` odtwarza przykłady obrotów i porównanie z wykresem biegunowym. Skrypt do rysowania korzysta dodatkowo z NumPy i Matplotlib. Jeśli masz te biblioteki, wystarczy `python3 rysunki.py`. Na macOS i Linuksie możesz też zainstalować je w osobnym środowisku. [Kod podzielności](sprawdz.py) · [Kod obrotów](obroty.py) · [Kod rysunków](rysunki.py)

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib
.venv/bin/python rysunki.py
```

Tabelę dla wszystkich 143 dzielników odtwarza polecenie `python3 sprawdz.py --csv > wyniki.csv`. Pierwsza kolumna to badana liczba pierwsza $p$. Dwie środkowe liczą pary (przedział, reszta $q$), w których test 12 lub 24 wybranych kierunków dopuszcza choć jedną niezerową resztę liczby $n$. Zero oznacza zgodność ze zwykłą podzielnością we wszystkich przypadkach dla tego $p$. Ostatnia kolumna podaje długość najdłuższej serii dla równomiernego rozstawu.
