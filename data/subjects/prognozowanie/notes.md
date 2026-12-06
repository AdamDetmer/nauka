# Notatki z wykładów

> Ostatnia aktualizacja: 2026-12-05

## Spis treści

- [Wprowadzenie – podstawy statystyczne, ekonometryczne i ekonomiczne](#wstep)
  - [Notacja](#wstep-notacja)
  - [Statystyka opisowa](#wstep-opisowa)
  - [Kowariancja i korelacja](#wstep-zaleznosc)
  - [Zmienna losowa i wartość oczekiwana](#wstep-losowe)
  - [Rozkłady i kwantyle](#wstep-rozklady)
  - [Estymacja i błąd standardowy](#wstep-estymacja)
  - [Testowanie hipotez](#wstep-testy)
  - [Przedziały ufności i predykcji](#wstep-przedzialy)
  - [Szeregi czasowe](#wstep-szeregi)
  - [Regresja i MNK – intuicja](#wstep-regresja)
  - [Matematyka pomocnicza](#wstep-matematyka)
  - [Podstawy ekonomiczne](#wstep-ekonomia)
- [Wykład 1 – Pojęcie prognozy. Błąd prognozy ex post](#wyklad-01)
  - [Kluczowe pojęcia](#wyklad-01-pojecia)
  - [Wzory](#wyklad-01-wzory)
- [Wykład 2 – Procedury proste: metody naiwne i średnie](#wyklad-02)
  - [Kluczowe pojęcia](#wyklad-02-pojecia)
  - [Wzory](#wyklad-02-wzory)
- [Wykład 3 – Metody adaptacyjne: wygładzanie wykładnicze](#wyklad-03)
  - [Kluczowe pojęcia](#wyklad-03-pojecia)
  - [Wzory](#wyklad-03-wzory)
- [Wykład 4 – Modele regresji i ocena prognoz: błąd ex ante, modele nieliniowe, test Clarka–Westa](#wyklad-04)
  - [Kluczowe pojęcia](#wyklad-04-pojecia)
  - [Wzory](#wyklad-04-wzory)
  - [Przykłady praktyczne](#wyklad-04-przyklady)
- [Wykład 5 – Szacowanie zjawisk sezonowych: wskaźniki, zmienne zero-jedynkowe, harmoniki](#wyklad-05)
  - [Kluczowe pojęcia](#wyklad-05-pojecia)
  - [Wzory](#wyklad-05-wzory)
  - [Przykłady praktyczne](#wyklad-05-przyklady)
- [Wykład 6 – Modele wyboru dyskretnego: liniowy model prawdopodobieństwa, probit i logit](#wyklad-06)
  - [Kluczowe pojęcia](#wyklad-06-pojecia)
  - [Wzory](#wyklad-06-wzory)
  - [Przykłady praktyczne](#wyklad-06-przyklady)
- [Wykład 6b – Model tobitowy: zmienne ocenzurowane](#wyklad-06b)
  - [Kluczowe pojęcia](#wyklad-06b-pojecia)
  - [Wzory](#wyklad-06b-wzory)
- [Słowniczek pojęć](#slowniczek)
- [Zbiór wszystkich wzorów](#wzory-zbiorczo)

---

## Wprowadzenie – podstawy statystyczne, ekonometryczne i ekonomiczne <a id="wstep"></a>

> *(Cały ten rozdział to uzupełnienie spoza wykładów.)* Zebrałem tu minimum statystyki, ekonometrii i matematyki, które wykładowca zakłada jako znane. Bez tego wzory z W1–W4 wyglądają jak magia. Każde pojęcie ma odnośnik do wykładu, w którym jest używane. Jeśli coś w dalszych rozdziałach jest niejasne, wróć tutaj.

### W skrócie

Prognozowanie ekonometryczne łączy trzy rzeczy: **statystykę** (jak opisać dane i niepewność), **ekonometrię** (jak oszacować zależność między zmiennymi z danych) i **ekonomię** (jak sensownie zinterpretować wynik i podjąć decyzję). Rozdział idzie od najprostszych rzeczy (średnia, wariancja) przez zmienne losowe i rozkłady, testowanie hipotez i przedziały, aż do regresji, logarytmów i elastyczności. Na końcu jest tabela „co jest potrzebne do którego wykładu”.

### Notacja, której używamy w notatkach <a id="wstep-notacja"></a>

| Zapis | Czytamy | Znaczenie |
|---|---|---|
| $y_t$, $Y_t$ | „igrek t” | wartość rzeczywista (zaobserwowana) w okresie $t$ |
| $y_t^*$, $\hat y_t$ | „igrek z gwiazdką”, „igrek z daszkiem” | prognoza / wartość dopasowana przez model; **daszek** zwykle oznacza „oszacowane z danych” |
| $q_t = y_t - y_t^*$, $e_t$ | „błąd” | błąd prognozy: **rzeczywistość minus prognoza** (konwencja prowadzącego) |
| $\bar y$ | „igrek z kreską” | średnia arytmetyczna |
| $\sum_{i=1}^{n} y_i$ | „suma od i równa się 1 do n” | $y_1 + y_2 + \dots + y_n$ |
| $\beta$, $\alpha$, $\gamma$ (greckie) | | **prawdziwe, nieznane** parametry modelu |
| $b$, $\hat\beta$ (łacińskie lub z daszkiem) | | **oszacowania** parametrów obliczone z danych |
| $\varepsilon$, $u$ | „epsilon” | składnik losowy (to, czego model nie wyjaśnia) |
| $E(\cdot)$ | „wartość oczekiwana” | średnia „w długim okresie” zmiennej losowej |
| $E(Y \mid X = x)$ | „wartość oczekiwana Y pod warunkiem X równe x” | średnia $Y$ wśród obserwacji, dla których $X = x$ |
| $t+h \mid t$ | „na moment t+h, na podstawie wiedzy z t” | prognoza na $h$ okresów naprzód, zrobiona w chwili $t$ |
| $\mathbf{X}'$ | „X transponowane” | macierz „obrócona” (wiersze ↔ kolumny) |

**Przykład z sumą:** dla $y = (2, 5, 3)$: $\sum_{i=1}^{3} y_i = 10$, $\sum_{i=1}^{3} y_i^2 = 4 + 25 + 9 = 38$, a $\left(\sum y_i\right)^2 = 100$. Uwaga – suma kwadratów to **nie** kwadrat sumy.

### Statystyka opisowa – jak opisać zbiór liczb <a id="wstep-opisowa"></a>

#### Średnia, mediana, wariancja i odchylenie standardowe

$$
\bar y = \frac{1}{n}\sum_{i=1}^{n} y_i, \qquad
s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (y_i - \bar y)^2, \qquad
s = \sqrt{s^2}, \qquad
V = \frac{s}{\bar y}\cdot 100\%
$$

- **Oznaczenia:** $\bar y$ – średnia (jednostka jak $y$); $s^2$ – wariancja (jednostka²); $s$ – odchylenie standardowe (jednostka jak $y$); $V$ – współczynnik zmienności [%]; $n$ – liczba obserwacji.
- **Mediana** – wartość środkowa po uporządkowaniu danych (połowa obserwacji jest mniejsza, połowa większa).
- **Co mówią te wzory:** średnia mówi, „gdzie” są dane, odchylenie standardowe – jak bardzo są rozrzucone wokół średniej. Wariancja to średni **kwadrat** odchylenia; pierwiastek przywraca jednostki. $V$ pozwala porównać rozrzut zmiennych o różnej skali.
- **Przykład liczbowy:** dzienna sprzedaż w sztukach: 4, 6, 5, 7, 8.
  1. $\bar y = 30/5 = 6$.
  2. Odchylenia od średniej: $-2;\ 0;\ -1;\ 1;\ 2$ (zawsze sumują się do 0).
  3. Kwadraty: $4;\ 0;\ 1;\ 1;\ 4$, suma $= 10$.
  4. $s^2 = 10/(5-1) = 2{,}5$, $s = \sqrt{2{,}5} \approx 1{,}58$ szt.; $V = 1{,}58/6 \approx 26\%$.
  5. Mediana: po uporządkowaniu 4, 5, **6**, 7, 8 → 6.
  
  Interpretacja: typowy dzień to ok. 6 sztuk, a zwykłe odchylenie od tej wartości to ok. 1,6 sztuki.
- **Kiedy stosować / pułapki:**
  - Dzielnik $n-1$ (wariancja „z próby”) daje **nieobciążone** oszacowanie wariancji populacji; dzielnik $n$ – wariancję „opisową”. W dekompozycji Theila ([W1](#wyklad-01-wzory)) używa się $n$ (u nas $T-n$), w teście DM ([W1](#wyklad-01-wzory)) – $n-1$. Przy dużych próbach różnica jest pomijalna.
  - Średnia jest wrażliwa na wartości odstające (jedna sprzedaż 100 szt. mocno ją podniesie), mediana – nie.

**Średnia, mediana a funkcja straty** – to ważne w [W4](#wyklad-04-pojecia): średnia to liczba, która minimalizuje **sumę kwadratów** odchyleń, a mediana – **sumę wartości bezwzględnych** odchyleń. Dlatego przy stracie kwadratowej (MSE) najlepszą prognozą jest średnia, a przy stracie bezwzględnej (MAE) – mediana.

### Zależność dwóch zmiennych – kowariancja i korelacja <a id="wstep-zaleznosc"></a>

$$
\text{cov}(x, y) = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar x)(y_i - \bar y), \qquad
r = \frac{\text{cov}(x, y)}{s_x\, s_y}, \qquad r \in [-1;\ 1]
$$

- **Oznaczenia:** $\text{cov}$ – kowariancja (jednostka $x$ × jednostka $y$); $r$ – współczynnik korelacji liniowej Pearsona (bez jednostek); $s_x$, $s_y$ – odchylenia standardowe liczone z tym samym dzielnikiem co kowariancja.
- **Co mówią te wzory:** kowariancja jest dodatnia, gdy $x$ i $y$ zwykle są jednocześnie powyżej (lub jednocześnie poniżej) swoich średnich. Korelacja to kowariancja „wystandaryzowana”: $r = 1$ – idealna zależność liniowa rosnąca, $r = -1$ – malejąca, $r \approx 0$ – brak zależności **liniowej**.
- **Przykład liczbowy:** wydatki na reklamę $x$ = 1, 2, 3 (tys. zł) i sprzedaż $y$ = 10, 14, 15 (tys. szt.).
  1. $\bar x = 2$, $\bar y = 13$.
  2. Iloczyny odchyleń: $(-1)(-3) + 0 \cdot 1 + 1 \cdot 2 = 5$ → $\text{cov} = 5/3 \approx 1{,}667$.
  3. $s_x = \sqrt{2/3} \approx 0{,}816$, $s_y = \sqrt{(9+1+4)/3} = \sqrt{4{,}667} \approx 2{,}160$.
  4. $r = 1{,}667 / (0{,}816 \cdot 2{,}160) \approx 0{,}945$ – silna dodatnia zależność.
- **Pułapki:** korelacja ≠ przyczynowość (sprzedaż lodów i liczba utonięć są skorelowane, bo obie zależą od temperatury). $r \approx 0$ nie wyklucza zależności nieliniowej (np. paraboli).

### Zmienna losowa i wartość oczekiwana <a id="wstep-losowe"></a>

#### Zmienna losowa (random variable)
- **Definicja:** wielkość, której wartość zależy od przypadku; przed obserwacją znamy tylko zbiór możliwych wartości i ich prawdopodobieństwa (rozkład).
- **Po ludzku:** jutrzejsza sprzedaż, przyszły kurs EUR, przyszła inflacja – to zmienne losowe. Dzisiejsza, już zaobserwowana sprzedaż – to konkretna liczba (realizacja zmiennej losowej).
- **Dlaczego to ważne w prognozowaniu:** prognoza dotyczy przyszłej wartości, która jest zmienną losową – dlatego każda prognoza ma błąd, a jego wielkość opisujemy rozkładem ([W1](#wyklad-01-pojecia), [W4](#wyklad-04-pojecia)).

#### Wartość oczekiwana i wariancja zmiennej losowej

$$
E(Y) = \sum_k y_k \cdot P(Y = y_k), \qquad
\text{Var}(Y) = E\big[(Y - E(Y))^2\big]
$$

- **Oznaczenia:** $y_k$ – możliwe wartości; $P(Y = y_k)$ – ich prawdopodobieństwa.
- **Co mówią te wzory:** $E(Y)$ to średnia „teoretyczna” – co wyszłoby jako średnia, gdyby zjawisko powtarzać nieskończenie wiele razy. Wariancja – jak bardzo realizacje rozrzucają się wokół tej średniej.
- **Przykład liczbowy:** popyt na torty w cukierni: 10 szt. z p. 0,2; 20 szt. z p. 0,5; 30 szt. z p. 0,3.
  1. $E(Y) = 10 \cdot 0{,}2 + 20 \cdot 0{,}5 + 30 \cdot 0{,}3 = 2 + 10 + 9 = 21$.
  2. $\text{Var}(Y) = (10-21)^2 \cdot 0{,}2 + (20-21)^2 \cdot 0{,}5 + (30-21)^2 \cdot 0{,}3 = 24{,}2 + 0{,}5 + 24{,}3 = 49$, odchylenie standardowe $= 7$.
- **Przydatne własności** (używane w W1 i W4): $E(a + bY) = a + b\,E(Y)$; $\text{Var}(a + bY) = b^2\,\text{Var}(Y)$; dla niezależnych $X, Y$: $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$; ogólnie $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y) - 2\,\text{cov}(X, Y)$. Właśnie z tej ostatniej własności bierze się dekompozycja Theila ([W1](#wyklad-01-wzory)), a z drugiej – składnik $\beta_1^2\,\text{Var}(X - X^*)$ dla nieznanych przyszłych $X$ ([W4](#wyklad-04-wzory)).

#### Wartość oczekiwana warunkowa $E(Y \mid X)$
- **Definicja:** średnia wartość $Y$ obliczona tylko dla tych sytuacji, w których zmienna $X$ przyjmuje określoną wartość.
- **Po ludzku:** „ile średnio sprzedajemy lodów, **gdy** jest 30°C?” – to inna liczba niż średnia sprzedaż w ciągu całego roku.
- **Dlaczego to ważne:** **funkcja regresji to właśnie $E(Y \mid X = x)$** – model ekonometryczny próbuje opisać, jak średnia $Y$ zmienia się wraz z $X$ ([W4](#wyklad-04-pojecia)).

### Rozkłady: normalny i t-Studenta, kwantyle <a id="wstep-rozklady"></a>

#### Rozkład normalny $N(\mu, \sigma^2)$
- **Definicja:** symetryczny rozkład w kształcie dzwonu, opisany średnią $\mu$ i wariancją $\sigma^2$. Rozkład **standardowy normalny** to $N(0, 1)$.
- **Reguła 68–95–99,7:** ok. 68% wartości leży w odległości $\pm 1\sigma$ od średniej, ok. 95% w $\pm 1{,}96\sigma$ (w przybliżeniu $\pm 2\sigma$), ok. 99,7% w $\pm 3\sigma$.
- **Standaryzacja:** $z = \dfrac{y - \mu}{\sigma}$ zamienia dowolny rozkład normalny na $N(0,1)$ – „ile odchyleń standardowych od średniej”.
- **Przykład:** błędy prognozy sprzedaży mają rozkład $N(0;\ 4^2)$ (tys. szt.). Z prawdopodobieństwem ok. 95% błąd mieści się w $\pm 1{,}96 \cdot 4 = \pm 7{,}84$ tys. szt.
- **Dystrybuanta $\Phi(z)$** – prawdopodobieństwo, że zmienna $N(0,1)$ jest mniejsza niż $z$. Np. $\Phi(1{,}645) = 0{,}95$, $\Phi(1{,}96) = 0{,}975$. Używana do p-value w testach DM i CW ([W4](#wyklad-04-wzory)).
  - **Uwaga – typowa pomyłka:** $\Phi(z)$ to prawdopodobieństwo „**poniżej** $z$” (od $-\infty$), a reguła 68–95–99,7 dotyczy prawdopodobieństwa „**w przedziale** $\pm z$”. Związek: $P(-z < Z < z) = 2\Phi(z) - 1$.

| $z$ | $\Phi(z)$ – „poniżej $z$” | $2\Phi(z) - 1$ – „w przedziale $\pm z$” |
|---|---|---|
| 1 | 0,8413 | 0,68 |
| 1,645 | 0,95 | 0,90 |
| 1,96 | 0,975 | 0,95 |

  Dlatego $\Phi(1{,}96) = 0{,}975$: w przedziale $\pm 1{,}96$ jest 95%, a pozostałe 5% dzieli się na dwa ogony po 2,5% – na lewo od $+1{,}96$ leży $95\% + 2{,}5\% = 97{,}5\%$. W teście **dwustronnym** (DM) na każdy ogon przypada $\alpha/2$ → próg 1,96; w **jednostronnym** (CW) całe $\alpha$ jest w jednym ogonie → próg 1,645.

#### Kwantyl
- **Definicja:** kwantyl rzędu $p$ to taka liczba, że z prawdopodobieństwem $p$ zmienna jest od niej mniejsza.
- **Najczęściej używane kwantyle $N(0,1)$:**

| Rząd $p$ | 0,90 | 0,95 | 0,975 | 0,995 |
|---|---|---|---|---|
| kwantyl $z_p$ | 1,282 | 1,645 | 1,960 | 2,576 |

- **Po ludzku:** 1,645 – próg dla testu **jednostronnego** na poziomie 5% (CW w [W4](#wyklad-04-wzory)); 1,96 – dla testu **dwustronnego** na 5% lub przedziału 95% (DM w [W1](#wyklad-01-wzory)).

#### Rozkład t-Studenta
- **Definicja:** rozkład podobny do normalnego, ale z „grubszymi ogonami”; ma parametr – liczbę **stopni swobody** (df). Gdy df → ∞, staje się rozkładem $N(0,1)$.
- **Po co:** gdy wariancję błędu **szacujemy** z małej próby (a nie znamy jej dokładnie), niepewność jest większa – kwantyle t są większe niż 1,96.
- **Kwantyle $t_{0{,}975;\,df}$ (dla 95% dwustronnie):**

| df | 3 | 4 | 5 | 9 | 10 | 20 | 30 | ∞ |
|---|---|---|---|---|---|---|---|---|
| $t_{0{,}975}$ | 3,182 | 2,776 | 2,571 | 2,262 | 2,228 | 2,086 | 2,042 | 1,960 |

- **Przykład:** w [W4](#wyklad-04-wzory) model trendu z $n = 11$ obserwacji i $p = 2$ parametrów ma $11 - 2 = 9$ stopni swobody, stąd kwantyl 2,2622 zamiast 1,96.

### Estymacja – parametr, estymator, błąd standardowy <a id="wstep-estymacja"></a>

#### Parametr a estymator (oszacowanie)
- **Definicja:** **parametr** to nieznana, stała cecha populacji lub mechanizmu (np. prawdziwy wpływ reklamy na sprzedaż $\beta$). **Estymator** to reguła obliczania przybliżenia parametru z danych, a **oszacowanie (ocena)** – konkretny wynik tej reguły ($b = 0{,}8$).
- **Po ludzku:** prawdziwego $\beta$ nigdy nie poznamy; z innej próby dostalibyśmy trochę inne $b$. Oszacowanie samo jest więc zmienną losową.
- **Estymator nieobciążony:** średnio (przy wielokrotnym powtarzaniu) trafia w prawdziwą wartość: $E(b) = \beta$.

#### Błąd standardowy (standard error, SE)
- **Definicja:** odchylenie standardowe estymatora – miara tego, jak bardzo oszacowanie „skakałoby” między próbami.
- **Najważniejszy wzór – błąd standardowy średniej:**

$$
SE(\bar y) = \frac{s}{\sqrt{n}}
$$

- **Co mówi ten wzór:** średnia z wielu obserwacji jest dokładniejsza niż pojedyncza obserwacja; dokładność rośnie jak $\sqrt{n}$ (żeby zmniejszyć SE o połowę, trzeba **cztery razy** więcej danych).
- **Przykład liczbowy:** $s = 1{,}58$, $n = 5$ → $SE = 1{,}58/\sqrt5 \approx 0{,}71$. Przy $n = 20$: $SE \approx 0{,}35$.
- **Gdzie występuje:** w teście DM ($s_d/\sqrt T$, [W1](#wyklad-01-wzory)) i CW ($s_d/\sqrt P$, [W4](#wyklad-04-wzory)). Uwaga: wzór zakłada **niezależne** obserwacje; przy autokorelacji trzeba użyć HAC (patrz niżej).

#### Stopnie swobody (degrees of freedom)
- **Definicja:** liczba obserwacji pomniejszona o liczbę oszacowanych parametrów: $df = n - p$.
- **Po ludzku:** każdy szacowany parametr „zużywa” jedną obserwację. Z 2 punktów zawsze idealnie poprowadzisz prostą (2 parametry) – reszty będą zerowe, ale to nie znaczy, że model jest dobry; nie zostaje żadna informacja o rozrzucie.
- **Przykład:** średnia zużywa 1 stopień swobody, dlatego w wariancji dzielimy przez $n - 1$; regresja z wyrazem wolnym i jedną zmienną – przez $n - 2$.

### Testowanie hipotez statystycznych <a id="wstep-testy"></a>

Test statystyczny odpowiada na pytanie: **czy to, co widać w próbie, może być dziełem przypadku?**

#### Schemat testu (krok po kroku)
1. **Hipoteza zerowa $H_0$** – „nic ciekawego się nie dzieje” (np. obie metody prognozowania są równie dokładne; dodatkowa zmienna nic nie wnosi; średni błąd = 0).
2. **Hipoteza alternatywna $H_1$** – to, co chcemy wykazać (metody się różnią; zmienna pomaga).
3. **Statystyka testowa** – liczba obliczona z danych; zwykle w postaci $\dfrac{\text{oszacowanie} - \text{wartość z } H_0}{SE}$, czyli „o ile błędów standardowych wynik odbiega od $H_0$”.
4. **Poziom istotności $\alpha$** – akceptowane ryzyko odrzucenia prawdziwej $H_0$; najczęściej 5%.
5. **Decyzja** – porównujemy statystykę z **wartością krytyczną** (kwantylem) albo p-value z $\alpha$.

#### Test dwustronny a jednostronny
- **Dwustronny** ($H_1: \mu \ne 0$) – interesuje nas różnica w **dowolną** stronę. Na 5%: odrzucamy $H_0$, gdy $|stat| > 1{,}96$. Przykład: test DM ([W1](#wyklad-01-wzory)) – „która metoda lepsza?”.
- **Jednostronny** ($H_1: \mu > 0$) – interesuje nas tylko jedna strona. Na 5%: odrzucamy, gdy $stat > 1{,}645$. Przykład: test CW ([W4](#wyklad-04-wzory)) – „czy większy model jest **lepszy**?”.

#### p-value (wartość p)
- **Definicja:** prawdopodobieństwo uzyskania statystyki co najmniej tak „skrajnej” jak zaobserwowana, **gdyby $H_0$ była prawdziwa**.
- **Reguła:** p-value $< \alpha$ → odrzucamy $H_0$.
- **Po ludzku:** p = 0,01 znaczy: „gdyby naprawdę nie było różnicy, taki wynik zdarzałby się tylko w 1 na 100 prób – trudno uwierzyć w przypadek”.
- **Typowy błąd:** p-value **nie** jest prawdopodobieństwem, że $H_0$ jest prawdziwa. „Nie odrzucamy $H_0$” ≠ „udowodniliśmy $H_0$” – może po prostu mamy za mało danych.

#### Błędy I i II rodzaju
| | $H_0$ prawdziwa | $H_0$ fałszywa |
|---|---|---|
| odrzucamy $H_0$ | **błąd I rodzaju** (prawdopodobieństwo $\alpha$) | decyzja trafna (**moc testu**) |
| nie odrzucamy $H_0$ | decyzja trafna | **błąd II rodzaju** |

- **Przykład z prognozowania:** błąd I rodzaju – uznajemy nową, droższą metodę za lepszą, choć nie jest; błąd II rodzaju – odrzucamy lepszą metodę, bo test nie wykrył różnicy (np. przy krótkiej próbie). Korekta Clarka–Westa ([W4](#wyklad-04-pojecia)) służy właśnie **zwiększeniu mocy** testu dla modeli zagnieżdżonych.

#### Przykład liczbowy – czy prognozy są obciążone?
Błędy 5 prognoz ($q = y - y^*$): 1,2; −0,4; 2,0; 0,8; 1,4. Czy średni błąd jest istotnie różny od zera (prognozy systematycznie za niskie)?
1. $\bar q = 5{,}0/5 = 1{,}0$.
2. Odchylenia: $0{,}2;\ -1{,}4;\ 1{,}0;\ -0{,}2;\ 0{,}4$; suma kwadratów $= 0{,}04 + 1{,}96 + 1 + 0{,}04 + 0{,}16 = 3{,}2$.
3. $s = \sqrt{3{,}2/4} = \sqrt{0{,}8} \approx 0{,}894$; $SE = 0{,}894/\sqrt5 = 0{,}4$.
4. Statystyka $t = 1{,}0 / 0{,}4 = 2{,}5$; df = 4.
5. Dwustronnie: $2{,}5 < t_{0{,}975;4} = 2{,}776$ → nie odrzucamy $H_0$ (p ≈ 0,067). Jednostronnie ($H_1$: prognozy za niskie): $2{,}5 > t_{0{,}95;4} = 2{,}132$ → odrzucamy $H_0$.

Wniosek: wybór $H_1$ (jedno- czy dwustronnej) trzeba ustalić **przed** spojrzeniem na dane – może zmienić decyzję.

### Przedziały: ufności a predykcji <a id="wstep-przedzialy"></a>

- **Przedział ufności (confidence interval)** – dotyczy **parametru** lub **średniej** (np. średniej sprzedaży przy danej cenie). Zwęża się do zera, gdy próba rośnie.
- **Przedział predykcji (prediction interval)** – dotyczy **pojedynczej przyszłej obserwacji**. Zawsze jest szerszy, bo do niepewności co do średniej dochodzi losowość samej obserwacji (nowy składnik losowy) – i ta część **nie znika** przy rosnącej próbie.
- **Ogólna postać obu:** $\text{prognoza punktowa} \pm \text{kwantyl} \times \text{błąd standardowy}$.
- **Przykład z życia:** „średni czas dojazdu do pracy wynosi 30–32 min” (przedział ufności dla średniej) vs „jutro dojedziesz w 22–40 min” (przedział predykcji dla jednego dojazdu).
- Szczegóły i wzory: [W4 – błąd ex ante i przedział predykcji](#wyklad-04-wzory).

### Szeregi czasowe – podstawowe pojęcia <a id="wstep-szeregi"></a>

#### Szereg czasowy i jego składowe
- **Definicja:** ciąg obserwacji tej samej zmiennej uporządkowanych w czasie ($y_1, y_2, \dots, y_T$), np. miesięczna sprzedaż.
- **Składowe:** **trend** (długookresowy kierunek), **sezonowość** (regularne wahania w cyklu roku, tygodnia), **wahania cykliczne** (koniunktura, kilka lat), **składnik losowy** (nieregularny szum). Metody z [W2](#wyklad-02) i [W3](#wyklad-03) różnią się tym, które składowe uwzględniają.

#### Autokorelacja
- **Definicja:** korelacja zmiennej z jej własnymi wartościami z przeszłości (np. $y_t$ z $y_{t-1}$). **Autokowariancja rzędu $k$:** $\gamma_k = \text{cov}(y_t, y_{t-k})$; $\gamma_0$ to zwykła wariancja.
- **Po ludzku:** jeśli w tym miesiącu prognoza była za niska, to w następnym też pewnie będzie za niska – błędy „ciągną się”.
- **Dlaczego to ważne:**
  - autokorelacja **reszt** modelu oznacza, że model pominął jakąś dynamikę (np. trend, sezonowość, wpływ $y_{t-1}$) ([W4](#wyklad-04-pojecia));
  - autokorelacja **różnic strat** w testach DM i CW sprawia, że zwykły $SE = s/\sqrt n$ jest za mały → trzeba użyć estymatora **HAC** ([W1](#wyklad-01-wzory), [W4](#wyklad-04-wzory)).
- **Przykład:** prognozy na 4 kwartały naprzód robione co kwartał „zachodzą na siebie” (prognoza z I kw. i z II kw. dotyczą w dużej części tych samych zdarzeń) – ich błędy są autokorelowane z natury.

#### Heteroskedastyczność
- **Definicja:** sytuacja, w której wariancja składnika losowego **nie jest stała** (np. rośnie z poziomem zmiennej). Przeciwieństwo: **homoskedastyczność** (stała wariancja).
- **Przykład:** błędy prognoz wydatków bogatych gospodarstw domowych są w złotówkach dużo większe niż ubogich.
- **HAC** = *heteroskedasticity and autocorrelation consistent* – estymator wariancji odporny na oba problemy (Newey–West).

#### Stacjonarność (krótko)
- **Po ludzku:** szereg stacjonarny „zachowuje się podobnie” w każdym okresie – stała średnia, stała wariancja, autokorelacja zależna tylko od odstępu w czasie. Szereg z trendem nie jest stacjonarny. Temat ma pojawić się w dalszej części przedmiotu (program w [W1](#wyklad-01)).

### Regresja i metoda najmniejszych kwadratów – intuicja <a id="wstep-regresja"></a>

- **Model regresji** opisuje, jak średnia zmiennej **objaśnianej** $Y$ (to, co prognozujemy) zależy od zmiennych **objaśniających** $X$ (to, co wpływa): $Y = \beta_0 + \beta_1 X + \varepsilon$.
- **Interpretacja parametrów:** $\beta_0$ – wyraz wolny (poziom $Y$, gdy $X = 0$; często bez sensu ekonomicznego); $\beta_1$ – o ile średnio zmienia się $Y$, gdy $X$ rośnie o 1 jednostkę (**ceteris paribus**).
- **Metoda najmniejszych kwadratów (MNK, ang. OLS)** – wybiera taką prostą, dla której suma kwadratów pionowych odległości punktów od prostej (reszt) jest najmniejsza. Dla jednej zmiennej:

$$
b_1 = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sum (x_i - \bar x)^2} = \frac{\text{cov}(x,y)}{s_x^2}, \qquad b_0 = \bar y - b_1 \bar x
$$

- **Przykład liczbowy (dane z sekcji o korelacji):** $x$ = 1, 2, 3; $y$ = 10, 14, 15. $\sum(x-\bar x)(y - \bar y) = 5$, $\sum(x - \bar x)^2 = 2$ → $b_1 = 2{,}5$, $b_0 = 13 - 2{,}5 \cdot 2 = 8$. Model: $\hat y = 8 + 2{,}5x$ – każdy dodatkowy 1 tys. zł reklamy to średnio +2,5 tys. szt. sprzedaży.
- **Reszta** $\hat e_i = y_i - \hat y_i$ – to, czego model nie wyjaśnił dla obserwacji $i$ (np. dla $x = 2$: $\hat y = 8 + 2{,}5 \cdot 2 = 13$, reszta $= 14 - 13 = 1$).
- **Współczynnik determinacji**

$$
R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{\sum \hat e_i^2}{\sum (y_i - \bar y)^2}
$$

  – jaka część zmienności $Y$ jest wyjaśniona przez model (0–1). W przykładzie: wartości dopasowane $10{,}5;\ 13;\ 15{,}5$, reszty $-0{,}5;\ 1;\ -0{,}5$, $SSE = 0{,}25 + 1 + 0{,}25 = 1{,}5$, $SST = 9 + 1 + 4 = 14$ → $R^2 = 1 - 1{,}5/14 \approx 0{,}89$ (dla jednej zmiennej $R^2 = r^2 = 0{,}945^2$).
- **Pułapka (kluczowa w W4):** wysoki $R^2$ opisuje dopasowanie **do danych użytych do estymacji**, a nie jakość prognoz. Dodanie zmiennych zawsze podnosi $R^2$, ale może pogorszyć prognozy (**przeuczenie, overfitting**) – stąd ocena **poza próbą** ([W4](#wyklad-04-pojecia)).

### Matematyka pomocnicza <a id="wstep-matematyka"></a>

#### Logarytm naturalny i funkcja wykładnicza
- $\ln$ – logarytm o podstawie $e \approx 2{,}718$; $\exp(x) = e^x$ to funkcja odwrotna: $\exp(\ln y) = y$ (dla $y > 0$).
- **Własności:** $\ln(ab) = \ln a + \ln b$; $\ln(a/b) = \ln a - \ln b$; $\ln(a^k) = k \ln a$. Dzięki nim model potęgowy $Y = A X^\beta$ po zlogarytmowaniu staje się liniowy: $\ln Y = \ln A + \beta \ln X$ ([W4](#wyklad-04-wzory)).
- **Najważniejsza praktyczna własność – małe zmiany procentowe:**

$$
\ln(y_1) - \ln(y_0) = \ln\!\left(\frac{y_1}{y_0}\right) \approx \frac{y_1 - y_0}{y_0} \quad \text{(dla zmian rzędu kilku procent)}
$$

| Zmiana rzeczywista | +1% | +5% | +10% | +30% |
|---|---|---|---|---|
| różnica logarytmów | 0,00995 | 0,0488 | 0,0953 | 0,2624 |

  Wniosek: dla małych zmian różnica logarytmów ≈ tempo zmian; dla dużych przybliżenie się psuje – wtedy liczymy dokładnie przez $\exp(\cdot) - 1$.

#### Pochodna jako efekt krańcowy
- **Po ludzku:** pochodna $\dfrac{dY}{dX}$ mówi, o ile zmieni się $Y$, gdy $X$ wzrośnie o (bardzo małą) jednostkę. Przy prostej $Y = \beta_0 + \beta_1 X$ efekt krańcowy jest stały ($= \beta_1$); przy krzywej – zależy od $X$.
- **Reguły, które wystarczą w tym przedmiocie:** $(X^k)' = kX^{k-1}$; $(\ln X)' = 1/X$; $(1/X)' = -1/X^2$; $(e^X)' = e^X$.
- **Przykład:** $Y = 10 + 4X - 0{,}2X^2$ → $Y' = 4 - 0{,}4X$; przy $X = 5$ efekt krańcowy $= 2$; przy $X = 10$ – zero (maksimum funkcji).

#### Macierze w MNK (minimum)
- **Macierz $\mathbf{X}$** – tabela danych: każdy wiersz to obserwacja, każda kolumna to zmienna objaśniająca (pierwsza kolumna z jedynkami odpowiada wyrazowi wolnemu). **$\mathbf{y}$** – kolumna wartości zmiennej objaśnianej.
- **Transpozycja $\mathbf{X}'$** – zamiana wierszy z kolumnami. **Iloczyn $\mathbf{X}'\mathbf{X}$** – kwadratowa macierz sum: dla regresji z jedną zmienną

$$
\mathbf{X}'\mathbf{X} = \begin{pmatrix} n & \sum x_i \\ \sum x_i & \sum x_i^2 \end{pmatrix}, \qquad
\mathbf{X}'\mathbf{y} = \begin{pmatrix} \sum y_i \\ \sum x_i y_i \end{pmatrix}
$$

- **Odwrotność macierzy 2×2:** $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (istnieje, gdy $ad - bc \ne 0$). „Pełny rząd kolumnowy” w [W4](#wyklad-04-wzory) oznacza właśnie, że $\mathbf{X}'\mathbf{X}$ da się odwrócić – żadna kolumna nie jest kombinacją liniową innych (np. nie wstawiamy ceny w zł i tej samej ceny w groszach).
- Pełny przykład liczbowy z macierzami: [W4 – Zadanie A](#wyklad-04-przyklady).

### Podstawy ekonomiczne potrzebne do interpretacji <a id="wstep-ekonomia"></a>

#### Ceteris paribus
- **Definicja:** „przy pozostałych warunkach niezmienionych”. Parametr $\beta_j$ w regresji z wieloma zmiennymi pokazuje wpływ $X_j$ na $Y$ przy **stałych** pozostałych zmiennych.
- **Przykład:** „wzrost ceny o 1 zł obniża sprzedaż o 200 szt. ceteris paribus” – przy tej samej reklamie, dochodach klientów, cenach konkurencji.

#### Elastyczność (elasticity)

$$
E_{Y,X} = \frac{\Delta Y / Y}{\Delta X / X} \approx \frac{\partial Y}{\partial X}\cdot\frac{X}{Y}
$$

- **Oznaczenia:** $\Delta Y / Y$ – względna (procentowa) zmiana $Y$; $\Delta X / X$ – względna zmiana $X$.
- **Co mówi ten wzór:** o ile **procent** zmieni się $Y$, gdy $X$ wzrośnie o 1%. Bez jednostek – można porównywać rynki i produkty.
- **Przykład liczbowy:** cena biletu do kina rośnie z 25 do 27,50 zł (+10%), liczba widzów spada z 1000 do 920 (−8%). $E = -8\% / 10\% = -0{,}8$ – popyt **nieelastyczny** ($|E| < 1$): przychód rośnie (25 000 → 25 300 zł).
- **Rodzaje:** $|E| > 1$ – elastyczny, $|E| < 1$ – nieelastyczny; elastyczność dochodowa $> 1$ – dobra luksusowe, $0$–$1$ – dobra podstawowe, $< 0$ – dobra niższego rzędu.
- **Gdzie w przedmiocie:** w modelu potęgowym ($\ln Y = \ln A + \beta \ln X$) parametr $\beta$ **jest** elastycznością ([W4](#wyklad-04-wzory)).

#### Koszt jednostkowy i korzyści skali
- **Definicja:** koszt jednostkowy (przeciętny) $KJ = \dfrac{\text{koszty stałe} + \text{koszty zmienne}}{\text{produkcja}} = \dfrac{KS}{PR} + kz$.
- **Po ludzku:** koszty stałe (czynsz, maszyny) „rozkładają się” na więcej sztuk, więc koszt jednej sztuki maleje wraz z produkcją, ale nie spadnie poniżej kosztu zmiennego na sztukę $kz$. To jest dokładnie kształt **hiperboli** $KJ = \beta_0 + \beta_1 / PR$ z [W4](#wyklad-04-wzory): $\beta_0$ ≈ jednostkowy koszt zmienny, $\beta_1$ ≈ koszty stałe.
- **Przykład:** piekarnia: koszty stałe 6000 zł/mies., koszt zmienny 2 zł/bochenek. Przy 1000 bochenków $KJ = 6 + 2 = 8$ zł, przy 3000 – $2 + 2 = 4$ zł, przy 6000 – $1 + 2 = 3$ zł.

#### Popyt a dochód (krzywe Engla)
- **Po ludzku:** wraz ze wzrostem dochodu wydatki na dobra podstawowe (chleb) rosną coraz wolniej i dochodzą do nasycenia; dobra wyższego rzędu (wakacje) pojawiają się dopiero od pewnego progu dochodu; dobra luksusowe rosną bez ograniczeń. Te trzy przypadki opisują **funkcje Törnqvista** I, II, III z [W4](#wyklad-04-wzory).

#### Funkcja straty jako koszt decyzji
- **Po ludzku:** błąd prognozy kosztuje – za mało towaru to utracona sprzedaż, za dużo – koszty magazynowania i przeterminowania. **Funkcja straty** $L(e)$ przekłada błąd na koszt. Kwadratowa ($e^2$) mocno karze duże pomyłki, bezwzględna ($|e|$) – proporcjonalnie. Wybór funkcji straty decyduje, która prognoza jest „optymalna” (średnia vs mediana – [W4](#wyklad-04-pojecia)) i jak porównujemy metody (DM, CW).

### Mapa: co jest potrzebne do którego wykładu

| Pojęcie podstawowe | Gdzie używane |
|---|---|
| średnia, wariancja, odchylenie standardowe | wszędzie; mierniki błędów (W1), metody średnich (W2) |
| kowariancja, korelacja | dekompozycja Theila (W1), MNK (W4) |
| wartość oczekiwana warunkowa | funkcja regresji, optymalna prognoza (W4) |
| rozkład normalny, t, kwantyle | test DM (W1), przedział predykcji, test CW (W4) |
| błąd standardowy, stopnie swobody | DM (W1), $m^*_\tau$ i CW (W4) |
| testowanie hipotez, p-value | DM (W1), CW (W4) |
| autokorelacja, HAC | DM (W1), diagnostyka reszt i CW (W4) |
| logarytm, zmiany procentowe | przeciętne tempo zmian (W2), modele wykładnicze i potęgowe (W4) |
| pochodna, elastyczność | efekty krańcowe i elastyczności w modelach nieliniowych (W4) |
| macierze | MNK i klasyczny błąd predykcji (W4) |

### Pytania kontrolne

1. Dlaczego wariancję z próby dzielimy przez $n - 1$, a nie przez $n$?
2. Czym różni się przedział ufności dla średniej od przedziału predykcji? Który jest szerszy i dlaczego?
3. Statystyka testu jednostronnego wynosi 1,80. Czy odrzucisz $H_0$ na poziomie 5%? A gdyby test był dwustronny?
4. Ceny wzrosły ze 100 do 104. Ile wynosi różnica logarytmów i jak ją zinterpretować?
5. Elastyczność cenowa popytu wynosi −1,5. Co się stanie z przychodem po podwyżce ceny?

<details><summary>Odpowiedzi</summary>

1. Bo do obliczenia odchyleń używamy średniej oszacowanej z tych samych danych – to „zużywa” jeden stopień swobody; dzielnik $n - 1$ daje nieobciążone oszacowanie wariancji populacji.
2. Przedział ufności dotyczy średniej (parametru) i zwęża się przy rosnącej próbie. Przedział predykcji dotyczy pojedynczej przyszłej obserwacji i zawiera dodatkowo jej losowość (nowy składnik losowy), która nie znika – dlatego jest zawsze szerszy.
3. Jednostronnie: $1{,}80 > 1{,}645$ → odrzucamy $H_0$. Dwustronnie: $1{,}80 < 1{,}96$ → nie odrzucamy.
4. $\ln 104 - \ln 100 = \ln 1{,}04 \approx 0{,}0392$ – ceny wzrosły o ok. 3,9% (dokładnie o 4%; przybliżenie logarytmiczne trochę zaniża).
5. Popyt elastyczny ($|E| > 1$): procentowy spadek ilości jest większy niż wzrost ceny, więc przychód **spadnie**.

</details>

---

## Wykład 1 – Pojęcie prognozy. Błąd prognozy ex post <a id="wyklad-01"></a>

**Źródło:** `W01_prognoza.pdf`, `Błędy prognozy EX-POST wzory.docx` · **Przedmiot/dziedzina:** Prognozowanie i symulacje (ekonometria, statystyka) – dr Przemysław Garsztka, UEP · **Data dodania:** 2026-10-03

### W skrócie

Wykład wprowadza podstawowy słownik przedmiotu: czym jest prognoza, czym różni się od symulacji, przewidywania i szacowania oraz jak prognozy się klasyfikuje. Druga, ważniejsza rachunkowo część dotyczy **oceny jakości prognoz** – mierników błędu ex post (RMSE, MSE, MAE, MAPE, dostosowany MAPE, współczynnik Theila i jego dekompozycja) oraz progów dopuszczalności prognozy. Na koniec pojawia się **test Diebolda–Mariano**, który pozwala sprawdzić, czy jedna metoda prognozowania jest *istotnie statystycznie* lepsza od drugiej. Te narzędzia będą używane przez cały semestr do porównywania metod (naiwnych, średnich ruchomych, wygładzania wykładniczego, modeli ekonometrycznych).

> Plik `Błędy prognozy EX-POST wzory.docx` to zestawienie wzorów z tej samej części wykładu (błędy ex post, Theil) – został włączony do tego rozdziału zamiast tworzenia osobnego.

**Organizacja przedmiotu (ze slajdów):** zaliczenie – kolokwium/egzamin w formie quizu na Moodle (dokończenie obliczeń, interpretacja raportów Excela i obliczonych wielkości, pytania testowe wielokrotnego wyboru). Zaliczenie od 50%, ocena bardzo dobra od 90%. Program obejmuje m.in.: metody naiwne i średnie, modele adaptacyjne i wyrównywanie wykładnicze, liniowe i nieliniowe modele ekonometryczne, modele segmentowe, wahania cykliczne i sezonowe (analiza harmoniczna), modele probitowe i logitowe, szeregi czasowe (stacjonarność), uczenie maszynowe i sieci neuronowe (Statistica). Literatura: Guzik, Appenzeller, Jurek *Prognozowanie i symulacje*; Cieślak (red.) *Prognozowanie gospodarcze*; Maddala *Ekonometria*; Guzik *Podstawy ekonometrii*; Charemza, Deadman *Nowa ekonometria*.

### Kluczowe pojęcia <a id="wyklad-01-pojecia"></a>

#### Prognoza
- **Definicja (formalnie):** niepewny sąd **bezwarunkowy** o kształtowaniu się zjawiska w ściśle określonym momencie w przyszłości („co będzie w momencie $t$”). Prognoza to:
  - sąd kategoryczny o zajściu pewnego zjawiska,
  - w określonym momencie czasu w przyszłości,
  - przy czym wartość logiczna tego sądu (prawda/fałsz) **nie jest znana** w chwili jego formułowania.
- **Po ludzku:** prognoza to konkretne zdanie typu „w grudniu 2027 r. sprzedaż wyniesie 120 tys. szt.” – bez żadnego „jeśli”, z podaną datą, i takie, którego prawdziwości jeszcze nie da się sprawdzić.
- **Przykład z życia:** „Inflacja CPI w Polsce w czerwcu 2027 r. wyniesie 3,1%” – to prognoza.
- **Co NIE jest prognozą (przykłady z wykładu):**
  1. „*Jeżeli* Polska wejdzie do G20, to PKB na osobę w 2015 r. wyniesie 3500 euro” – sąd **warunkowy** („jeżeli A, to B”) → to raczej symulacja.
  2. „*Kiedyś* PKB na osobę w Polsce wyniesie 3500 euro” – brak **determinanty czasowej**.
  3. „Jutro dwa razy dwa będzie cztery” – wartość logiczna jest **znana z góry**.

**Inne definicje (ze slajdów):**
- *Z. Hellwig:* prognoza (statystyczna) to sąd, którego prawdziwość jest zdarzeniem losowym, a prawdopodobieństwo tego sądu jest znane i wystarczająco duże do celów praktycznych.
- *Z. Pawłowski:* prognoza (ekonometryczna) jest wynikiem wnioskowania o przyszłości na podstawie modelu opisującego wycinek badanych zjawisk; ponieważ zjawiska są stochastyczne, prognoza też ma charakter stochastyczny i korzysta z rachunku prawdopodobieństwa.

#### Prognozowanie (predykcja) a przewidywanie i szacowanie
- **Definicja (formalnie):** prognozowanie (predykcja) to przewidywanie przyszłych zdarzeń, którego głównym celem jest **wsparcie procesu decyzyjnego** i zmniejszenie związanego z nim ryzyka.
  - Zdarzenia nieznane mogą leżeć w przeszłości lub w przyszłości.
  - Wnioskowanie o zdarzeniach z **przeszłości** (istniejących, ale nieznanych) to **szacowanie** – np. *interpolacja (interpolation)*.
  - Wnioskowanie o zdarzeniach z **przyszłości** to **przewidywanie** – np. *ekstrapolacja (extrapolation)*.
- **Po ludzku:** jeśli brakuje Ci danych o sprzedaży z marca (a masz luty i kwiecień), to „uzupełniasz dziurę” – to szacowanie. Jeśli pytasz o maj, którego jeszcze nie było – to przewidywanie.

#### Symulacja
- **Definicja (formalnie):** niepewny sąd **warunkowy** o kształtowaniu się zjawiska („co by było, gdyby”). Determinanta czasowa może wystąpić, ale nie musi. Prognoza zawsze dotyczy przyszłości, symulacja – niekoniecznie.
- **Po ludzku:** symulacja to scenariusz „a co jeśli…?”: „gdyby NBP podniósł stopy o 1 pkt proc., kredyty hipoteczne spadłyby o X%”.
- **Kiedy używa się symulacji w prognozowaniu:** gdy rozwój zjawiska podlega perturbacjom, nie ma pewności co do ścieżek rozwoju albo z innych względów trzeba analizować wiele wariantów przyszłości.
- **Preprognozy:** rozsądne symulacje traktuje się jako prognozy wstępne (robocze). Ostatecznie prognozą nazywa się **najbardziej wiarygodną** z preprognoz, a jeśli jest ich kilka – podaje się **wachlarz** możliwych kierunków rozwoju.

#### Klasyfikacje prognoz
1. **Ilościowe vs jakościowe**
   - *Ilościowe* – dotyczą wielkości mierzalnych:
     - **punktowe** – jedna liczba („ludność w 2020 r. wyniesie 40 mln”),
     - **przedziałowe** – przedział („ludność w 2020 r. wyniesie od 39 do 41 mln”).
   - *Jakościowe* – dotyczą zmiennej niemierzalnej (np. nastroje społeczne); zwykle słowny opis.
2. **Krótko-, średnio-, długookresowe** (wg M. Cieślak) – kryterium nie jest liczba lat, tylko **rodzaj zmian**, jakie mogą zajść do momentu prognozowanego:
   - *krótkookresowa* – tylko zmiany **ilościowe**,
   - *średniookresowa* – zmiany ilościowe + **niewielkie (nieistotne)** zmiany jakościowe,
   - *długookresowa* – zmiany ilościowe + **poważne** zmiany jakościowe.
   - **Przykład:** prognoza sprzedaży smartfonów na przyszły miesiąc to krótki okres (rynek ten sam). Prognoza na 15 lat – długi okres, bo może się zmienić sama technologia (zmiana jakościowa).
   - **Uwaga / typowy błąd:** nie utożsamiaj „krótkookresowej” z „do 1 roku” – dla rynku walut 1 rok to może być już długi okres, dla demografii – krótki.
3. **Badawcze vs realistyczne (ostateczne)**
   - *Badawcze* – wszechstronne rozpoznanie przyszłości, wiele jej wersji; nie muszą być bardzo wiarygodne. Ich zadania: ukazanie przyszłego kształtu zjawiska, **ostrzeganie** (prognozy ostrzegawcze), informowanie o zmianach, aktywizowanie do działań wspierających (gdy prognoza korzystna) lub zapobiegających (gdy niekorzystna).
   - *Realistyczne (ostateczne)* – te prognozy badawcze, których wiarygodność jest **bardzo wysoka**.

#### Rodzaje procedur prognostycznych
1. Procedury proste (np. metody naiwne, średnie – kolejne wykłady),
2. Metody ekonometryczne,
3. Metody analogowe,
4. Metody heurystyczne,
5. Metody scenariuszowe.

#### Błąd prognozy
- **Definicja (formalnie):** różnica między „prawdziwą” wartością zmiennej prognozowanej $y_\tau$ a prognozą $y^*_\tau$: $q_\tau = y_\tau - y^*_\tau$. W momencie formułowania „autentycznej” prognozy błąd **nie jest znany** – trzeba go oszacować.
- **Po ludzku:** o ile się pomyliliśmy. Dodatni $q$ – niedoszacowaliśmy (prognoza za niska), ujemny – przeszacowaliśmy (prognoza za wysoka).

- **Konwencja znaku w tych notatkach:** zawsze **rzeczywistość minus prognoza** ($q = y - y^*$), zgodnie z ustaleniem prowadzącego (na slajdach bywa odwrotnie: $y^* - y$). W miarach opartych na kwadratach lub wartościach bezwzględnych (MSE, RMSE, MAE, MAPE, Theil, test DM ze stratą kwadratową) znak i tak nie wpływa na wynik.

#### Prognoza wygasła i błąd ex post
- **Definicja (formalnie):** *prognoza wygasła* to prognoza sporządzona na moment $t \le T$, dla którego **znana jest już** wartość prognozowanej zmiennej, więc jej trafność można zweryfikować. Prognozy wygasłe muszą być sporządzane **według tej samej procedury** i **na tę samą odległość** (horyzont), co prognoza autentyczna.
- **Zasada szacowania:** wnioskowanie przez analogię – trafność przyszłych prognoz będzie podobna do trafności prognoz z przeszłości. Za oszacowanie błędu prognozy na moment $\tau > T$ przyjmuje się **średnią z błędów prognoz wygasłych**.
- **Błąd ex post** (łac. „po fakcie”) – błąd liczony, gdy znamy już rzeczywistą wartość. Przedział $[n+1;\ \dots;\ T]$ to **przedział (empirycznej) weryfikacji prognoz**.
- **Po ludzku:** chcesz wiedzieć, jak dobra będzie Twoja prognoza na przyszły rok. Nie możesz tego sprawdzić, więc „udajesz”, że jesteś w przeszłości: odcinasz ostatnie okresy danych, prognozujesz je tą samą metodą, porównujesz z tym, co naprawdę się stało, i uśredniasz pomyłki.
- **Przykład z życia:** masz dane miesięczne 2020–2025. Budujesz model na danych do końca 2024 r. ($n$ = ostatni okres „uczący”), prognozujesz 12 miesięcy 2025 r. ($n+1, \dots, T$) i porównujesz z faktycznymi wartościami.
- **Uwaga / typowy błąd:** jeśli autentyczna prognoza ma horyzont 3 miesiące, to prognozy wygasłe też muszą być robione 3 miesiące naprzód – inaczej błąd będzie zaniżony.

#### Dopuszczalność prognozy
- **Definicja (formalnie):** generalnie prognoza jest **dopuszczalna**, jeżeli względny błąd ex post $\eta$ nie przekracza **10%**. W różnych zastosowaniach wymagana jest wyższa precyzja:

| Rodzaj prognozy | Próg $\eta$ |
|---|---|
| badawcze | $< 10\%$ |
| realistyczne | $< 3\%$ |
| krótkoterminowe | $< 5\%$ |
| długoterminowe | $< 10\%$ lub $< 20\%$ |
| makroekonomiczne dla dużych podmiotów (rząd, międzynarodowy koncern) | $< 1{,}5\%$ |

#### Test Diebolda–Mariano (DM)
- **Definicja (formalnie):** test równej oczekiwanej dokładności prognostycznej dwóch metod. Porównuje dwie sekwencje prognoz tej samej zmiennej, dla tych samych momentów i tego samego horyzontu. Metody **nie muszą** być modelami ekonometrycznymi (mogą to być np. metoda naiwna, średnia ruchoma, wygładzanie wykładnicze, Holt).
- **Po ludzku:** metoda A ma RMSE = 4,1, metoda B – 4,5. Czy A jest naprawdę lepsza, czy to przypadek w tej konkretnej próbie? DM odpowiada na to pytanie.
- **Wniosek ze slajdu:** niższy RMSE lub MAE **opisuje próbę**, ale DM **testuje**, czy różnica strat jest **statystycznie istotna**.
- Szczegóły i wzory – w sekcji [Wzory](#wyklad-01-wzory).

### Wzory <a id="wyklad-01-wzory"></a>

**Wspólne oznaczenia dla wzorów 1–8:**

| Symbol | Znaczenie |
|---|---|
| $Y_i$ (lub $y_i$) | rzeczywista (zaobserwowana) wartość zmiennej w okresie $i$ |
| $Y_i^*$ (lub $y^*_i$) | prognoza wygasła na okres $i$ |
| $q_i$ | błąd prognozy w okresie $i$ |
| $n$ | ostatni okres przed przedziałem weryfikacji |
| $T$ | ostatni okres z danymi (koniec przedziału weryfikacji) |
| $T-n$ | liczba prognoz wygasłych (długość przedziału weryfikacji) |
| $[n+1;\ \dots;\ T]$ | przedział weryfikacji prognoz |

**Dane do przykładów liczbowych (wspólne dla wzorów 1–8):** sklep prognozował sprzedaż (w tys. PLN) na 4 kolejne miesiące; $n$ = 0 umownie, $T-n = 4$.

| $i$ | $Y_i$ (rzeczywista) | $Y_i^*$ (prognoza) | $q_i = Y_i - Y_i^*$ | $q_i^2$ | $\lvert q_i\rvert$ | $\lvert q_i/Y_i\rvert$ |
|---|---|---|---|---|---|---|
| 1 | 100 | 95 | 5 | 25 | 5 | 0,0500 |
| 2 | 110 | 112 | −2 | 4 | 2 | 0,0182 |
| 3 | 120 | 126 | −6 | 36 | 6 | 0,0500 |
| 4 | 115 | 110 | 5 | 25 | 5 | 0,0435 |
| **Σ** | 445 | 443 | 2 | 90 | 18 | 0,1617 |

#### 1. Błąd bezwzględny prognozy w okresie $i$

$$
q_i = Y_i - Y_i^*
$$

- **Oznaczenia:** jak w tabeli wyżej; jednostka – taka jak zmiennej (np. tys. PLN).
- **Co mówi ten wzór:** o ile w jednym okresie prognoza rozminęła się z rzeczywistością.
- **Przykład liczbowy:** w miesiącu 1: $q_1 = 100 - 95 = 5$ tys. PLN – prognoza była o 5 tys. PLN za niska.
- **Kiedy stosować / założenia:** do oceny pojedynczej prognozy; do oceny metody potrzebne są miary średnie (poniżej). Konwencja: $q_i > 0$ – prognoza za niska, $q_i < 0$ – prognoza za wysoka.

#### 2. Względny błąd prognozy w okresie $i$

$$
\Psi_i = \left| \frac{Y_i - Y_i^*}{Y_i} \right| \cdot 100\%
$$

- **Oznaczenia:** $\Psi_i$ – względny błąd prognozy w okresie $i$ [%].
- **Co mówi ten wzór:** jaki procent rzeczywistej wartości stanowi pomyłka. Pozwala porównywać trafność dla zmiennych o różnej skali.
- **Przykład liczbowy:** $\Psi_1 = \left|\frac{100-95}{100}\right| \cdot 100\% = 5\%$; $\Psi_2 = \left|\frac{110-112}{110}\right| \cdot 100\% \approx 1{,}82\%$.
- **Kiedy stosować / założenia:** $Y_i \neq 0$; przy wartościach bliskich zera błąd względny „eksploduje”.

#### 3. Średni kwadratowy błąd prognozy – RMSE (*root mean squared error*)

$$
S^* = \sqrt{\frac{1}{T-n} \sum_{i=n+1}^{T} q_i^2}
$$

- **Oznaczenia:** $S^*$ – średni kwadratowy błąd prognozy, w jednostkach zmiennej.
- **Co mówi ten wzór:** o ile **przeciętnie** prognozy odchylają się od rzeczywistości. Dzięki podnoszeniu do kwadratu **duże pomyłki ważą nieproporcjonalnie więcej** niż małe.
- **Przykład liczbowy:**
  1. Suma kwadratów błędów: $25 + 4 + 36 + 25 = 90$.
  2. Dzielimy przez liczbę prognoz: $90 / 4 = 22{,}5$ (to jest MSE).
  3. Pierwiastek: $S^* = \sqrt{22{,}5} \approx 4{,}74$ tys. PLN.
  
  Interpretacja: prognozy sprzedaży mylą się przeciętnie o ok. 4,74 tys. PLN.
- **Kiedy stosować / założenia:** gdy duże błędy są szczególnie kosztowne. Jest wrażliwy na pojedyncze duże pomyłki (obserwacje odstające). Ma jednostkę zmiennej – nie nadaje się do porównywania zmiennych o różnej skali.

#### 4. Kwadratowy błąd prognozy – MSE (*mean squared error*)

$$
S^{*2} = \frac{1}{T-n} \sum_{i=n+1}^{T} q_i^2
$$

- **Oznaczenia:** $S^{*2}$ – kwadrat RMSE; jednostka = kwadrat jednostki zmiennej (np. (tys. PLN)²).
- **Co mówi ten wzór:** to samo co RMSE, tylko bez pierwiastka – wygodniejszy w rachunkach (np. w dekompozycji Theila, w teście DM), trudniejszy w interpretacji.
- **Przykład liczbowy:** $S^{*2} = 90/4 = 22{,}5$ (tys. PLN)².
- **Kiedy stosować / założenia:** do porównań metod i obliczeń pośrednich; do raportowania lepszy RMSE.

#### 5. Współczynnik dopuszczalności (względny błąd ex post) $\eta$

$$
\eta = \frac{S^*}{Y^*} \cdot 100\%
$$

- **Oznaczenia:** $S^*$ – RMSE z prognoz wygasłych; $Y^*$ – prognoza (wartość prognozowana); $\eta$ [%].
- **Co mówi ten wzór:** jaką część prognozy stanowi (przeciętny) błąd prognozy – działa jak współczynnik zmienności. **Im mniejsze $\eta$, tym prognoza precyzyjniejsza.** Porównujemy z progami z tabeli dopuszczalności (ogólnie: $\eta < 10\%$).
- **Przykład liczbowy:** prognoza autentyczna na kolejny miesiąc wynosi $Y^* = 118$ tys. PLN, a $S^* = 4{,}74$:
  $\eta = \frac{4{,}74}{118} \cdot 100\% \approx 4{,}02\%$.
  Interpretacja: błąd stanowi ok. 4% prognozy → prognoza **dopuszczalna** jako badawcza ($<10\%$) i krótkoterminowa ($<5\%$), ale **nie** jako realistyczna ($<3\%$).
- **Kiedy stosować / założenia:** do decyzji „czy prognozę można używać”.

> ⚠️ Do sprawdzenia: na slajdzie w mianowniku stoi $Y^*$ bez indeksu. Najbardziej naturalna interpretacja (zgodna z opisem „jaką część prognozy stanowi błąd”) to wartość prognozy autentycznej; w części podręczników w mianowniku stoi średnia z prognoz wygasłych $\bar{Y}^*$ lub średnia wartości rzeczywistych. W naszym przykładzie $\bar Y^* = 110{,}75$ dałoby $\eta \approx 4{,}28\%$.

#### 6. Średni błąd prognozy – MAE (*mean absolute error*)

$$
\mu = \frac{1}{T-n} \sum_{i=n+1}^{T} |q_i|
$$

- **Oznaczenia:** $\mu$ – średni błąd bezwzględny, w jednostkach zmiennej.
- **Co mówi ten wzór:** średnia „odległość” prognozy od rzeczywistości; każda pomyłka waży proporcjonalnie do swojej wielkości (w odróżnieniu od RMSE).
- **Przykład liczbowy:** $\mu = \frac{5+2+6+5}{4} = \frac{18}{4} = 4{,}5$ tys. PLN.
  Interpretacja: przeciętnie mylimy się o 4,5 tys. PLN. Zawsze $\text{MAE} \le \text{RMSE}$ (tu $4{,}5 \le 4{,}74$) – im większa różnica, tym bardziej błędy są nierówne (pojedyncze duże pomyłki).
- **Kiedy stosować / założenia:** gdy wszystkie pomyłki są „równie kosztowne na jednostkę”; mniej wrażliwy na wartości odstające niż RMSE.

> ⚠️ Do sprawdzenia: na slajdzie wzór MAE zawiera mnożnik $\cdot 100\%$. MAE jest wyrażone w jednostkach zmiennej (nie w procentach), więc mnożnik wygląda na pozostałość po wzorze MAPE – najpewniej literówka.

#### 7. Średni względny błąd prognozy – MAPE (*mean absolute percentage error*)

$$
\bar\Psi = \frac{1}{T-n} \sum_{i=n+1}^{T} \left| \frac{Y_i - Y_i^*}{Y_i} \right| \cdot 100\% = \frac{1}{T-n} \sum_{i=n+1}^{T} \left| \frac{q_i}{Y_i} \right| \cdot 100\%
$$

- **Oznaczenia:** $\bar\Psi$ – średni względny błąd prognozy [%].
- **Co mówi ten wzór:** o ile procent przeciętnie mylą się prognozy. Bez jednostek → można porównywać trafność dla różnych zmiennych (np. sprzedaż w sztukach vs w PLN).
- **Przykład liczbowy:**
  1. Błędy względne: $0{,}0500;\ 0{,}0182;\ 0{,}0500;\ 0{,}0435$.
  2. Suma: $0{,}1617$.
  3. Średnia: $0{,}1617 / 4 \approx 0{,}0404$, czyli $\bar\Psi \approx 4{,}04\%$.
  
  Interpretacja: prognozy mylą się przeciętnie o ok. 4% wartości rzeczywistej.
- **Kiedy stosować / założenia:** $Y_i \neq 0$, najlepiej $Y_i$ wyraźnie dodatnie. MAPE jest **asymetryczny**: przeszacowanie może dać błąd > 100%, a niedoszacowanie (przy $Y^* \ge 0$) najwyżej 100%.

> ⚠️ Do sprawdzenia: na slajdzie i w DOCX średni względny błąd oznaczono $\Psi_i$ (z indeksem $i$), tak samo jak błąd w pojedynczym okresie. Po zsumowaniu po $i$ wynik nie zależy już od $i$ – w notatkach używam $\bar\Psi$, żeby odróżnić miarę średnią od jednookresowej.

#### 8. Dostosowany średni względny błąd prognozy (*symmetric MAPE*)

$$
\Theta = \frac{1}{T-n} \sum_{i=n+1}^{T} \left| \frac{Y_i - Y_i^*}{(Y_i + Y_i^*)/2} \right| \cdot 100\%, \qquad \Theta \in [0\%,\ 200\%]
$$

- **Oznaczenia:** $\Theta$ – dostosowany średni względny błąd [%]; $(Y_i + Y_i^*)/2$ – średnia z wartości rzeczywistej i prognozy.
- **Co mówi ten wzór:** jak MAPE, ale błąd odnosimy do **średniej** z wartości rzeczywistej i prognozy, a nie do samej wartości rzeczywistej. Dzięki temu miara jest **ograniczona** (od 0% do 200%) i bardziej symetryczna względem przeszacowań i niedoszacowań.
- **Przykład liczbowy:**
  1. $i=1$: $\frac{5}{(100+95)/2} = \frac{5}{97{,}5} \approx 0{,}0513$
  2. $i=2$: $\frac{2}{111} \approx 0{,}0180$
  3. $i=3$: $\frac{6}{123} \approx 0{,}0488$
  4. $i=4$: $\frac{5}{112{,}5} \approx 0{,}0444$
  5. Suma $\approx 0{,}1625$, średnia $\approx 0{,}0406$ → $\Theta \approx 4{,}06\%$.
  
  Interpretacja: przy małych błędach $\Theta \approx$ MAPE; różnice widać przy dużych pomyłkach.
- **Kiedy stosować / założenia:** gdy wartości rzeczywiste bywają małe albo chcemy uniknąć asymetrii MAPE. Wartość 200% oznacza skrajny przypadek (np. $Y_i = 0$, a $Y_i^* \ne 0$). *(uzupełnienie spoza wykładu: w literaturze anglojęzycznej ta miara to sMAPE.)*

#### 9. Współczynnik Theila (*Theil's inequality coefficient*)

$$
I^2 = \frac{\sum_{i=n+1}^{T} (Y_i - Y_i^*)^2}{\sum_{i=n+1}^{T} Y_i^2}
$$

- **Oznaczenia:** $I^2$ – kwadrat współczynnika Theila (bez jednostek); $I = \sqrt{I^2}$.
- **Co mówi ten wzór:** suma kwadratów błędów odniesiona do sumy kwadratów wartości rzeczywistych. $I^2 = 0$ – prognozy idealne. Pierwiastek $I$ można interpretować jako przeciętny względny błąd prognoz.
- **Przykład liczbowy:**
  1. Licznik: $\sum q_i^2 = 90$.
  2. Mianownik: $100^2 + 110^2 + 120^2 + 115^2 = 10000 + 12100 + 14400 + 13225 = 49725$.
  3. $I^2 = 90 / 49725 \approx 0{,}00181$, więc $I \approx 0{,}0425$, czyli ok. 4,25%.
- **Kiedy stosować / założenia:** przy ocenie prognoz ex post, szczególnie gdy chcemy poznać **źródła** błędu (dekompozycja poniżej).

#### 10. Dekompozycja współczynnika Theila

$$
I^2 = I_1^2 + I_2^2 + I_3^2
$$

gdzie

$$
I_1^2 = \frac{\left(\bar{Y} - \bar{Y}^*\right)^2}{\frac{1}{T-n}\sum_{i=n+1}^{T} Y_i^2}, \qquad
I_2^2 = \frac{\left(S_r - S_p\right)^2}{\frac{1}{T-n}\sum_{i=n+1}^{T} Y_i^2}, \qquad
I_3^2 = \frac{2 S_r S_p (1 - r)}{\frac{1}{T-n}\sum_{i=n+1}^{T} Y_i^2}
$$

oraz

$$
S_r = \sqrt{\frac{1}{T-n} \sum_{i=n+1}^{T} \left(Y_i - \bar{Y}\right)^2}, \qquad
S_p = \sqrt{\frac{1}{T-n} \sum_{i=n+1}^{T} \left(Y_i^* - \bar{Y}^*\right)^2}
$$

$$
r = \frac{\frac{1}{T-n} \sum_{i=n+1}^{T} \left(Y_i - \bar{Y}\right)\left(Y_i^* - \bar{Y}^*\right)}{S_r \cdot S_p}
$$

**Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $\bar Y$, $\bar Y^*$ | średnia wartości rzeczywistych i średnia prognoz w przedziale weryfikacji |
| $S_r$ | odchylenie standardowe wartości **r**zeczywistych |
| $S_p$ | odchylenie standardowe **p**rognoz |
| $r$ | współczynnik korelacji liniowej Pearsona między wartościami rzeczywistymi a prognozami |
| $I_1^2$ | **obciążoność** prognozy – nieodgadnięcie wartości średniej zmiennej prognozowanej |
| $I_2^2$ | **niedostateczna elastyczność** – nieodgadnięcie wahań (zmienności) zmiennej prognozowanej |
| $I_3^2$ | **niedostateczna zgodność kierunku** – prognozy nie podążają za rzeczywistym kierunkiem zmian |

- **Co mówi ten wzór:** rozkłada całkowity błąd na trzy przyczyny:
  - $I_1^2$ duże → prognozy są systematycznie za wysokie albo za niskie (przesunięte w górę/dół),
  - $I_2^2$ duże → prognozy wahają się za mało (zbyt „płaskie”) albo za mocno w porównaniu z rzeczywistością,
  - $I_3^2$ duże → prognozy „nie trafiają w rytm” – rosną, gdy rzeczywistość spada, i odwrotnie ($r$ daleko od 1).
  
  Zwykle porównuje się **udziały** $I_k^2 / I^2$ (sumują się do 100%). Najmniej groźny jest składnik $I_3^2$ (losowy, trudny do usunięcia); duże $I_1^2$ lub $I_2^2$ sugerują, że metodę można poprawić.
- **Skąd się bierze (wyprowadzenie):** licznik i mianownik $I^2$ dzielimy przez $T-n$, wtedy licznik to MSE. Z własności wariancji:
  1. $\text{MSE} = \frac{1}{T-n}\sum (Y_i - Y_i^*)^2 = (\bar Y - \bar Y^*)^2 + \frac{1}{T-n}\sum \big[(Y_i - \bar Y) - (Y_i^* - \bar Y^*)\big]^2$ – średni kwadrat = kwadrat średniej różnicy + wariancja różnicy.
  2. Wariancja różnicy: $S_r^2 + S_p^2 - 2\,\text{cov} = S_r^2 + S_p^2 - 2 r S_r S_p$.
  3. Dodajemy i odejmujemy $2 S_r S_p$: $S_r^2 - 2S_rS_p + S_p^2 + 2S_rS_p - 2rS_rS_p = (S_r - S_p)^2 + 2 S_r S_p (1-r)$.
  4. Zatem $\text{MSE} = (\bar Y - \bar Y^*)^2 + (S_r - S_p)^2 + 2S_rS_p(1-r)$; po podzieleniu przez $\frac{1}{T-n}\sum Y_i^2$ dostajemy $I^2 = I_1^2 + I_2^2 + I_3^2$.
  
  *(wyprowadzenie – uzupełnienie spoza wykładu; na slajdzie podano tylko wynik)*
- **Przykład liczbowy (dane z tabeli):**
  1. Średnie: $\bar Y = 445/4 = 111{,}25$; $\bar Y^* = 443/4 = 110{,}75$.
  2. Odchylenia $Y_i - \bar Y$: $-11{,}25;\ -1{,}25;\ 8{,}75;\ 3{,}75$ → kwadraty sumują się do $218{,}75$ → $S_r = \sqrt{218{,}75/4} = \sqrt{54{,}69} \approx 7{,}395$.
  3. Odchylenia $Y_i^* - \bar Y^*$: $-15{,}75;\ 1{,}25;\ 15{,}25;\ -0{,}75$ → kwadraty sumują się do $482{,}75$ → $S_p = \sqrt{120{,}69} \approx 10{,}986$.
  4. Kowariancja: $\frac{1}{4}\big[(-11{,}25)(-15{,}75) + (-1{,}25)(1{,}25) + (8{,}75)(15{,}25) + (3{,}75)(-0{,}75)\big] = \frac{306{,}25}{4} = 76{,}56$ → $r = \frac{76{,}56}{7{,}395 \cdot 10{,}986} \approx 0{,}942$.
  5. Składniki MSE:
     - $(\bar Y - \bar Y^*)^2 = 0{,}5^2 = 0{,}25$,
     - $(S_r - S_p)^2 = (-3{,}591)^2 \approx 12{,}89$,
     - $2 S_r S_p (1-r) \approx 2 \cdot 81{,}24 \cdot 0{,}0576 \approx 9{,}36$,
     - suma $\approx 22{,}50$ = MSE ✓.
  6. Mianownik: $\frac{1}{4} \cdot 49725 = 12431{,}25$. Stąd $I_1^2 \approx 0{,}00002$, $I_2^2 \approx 0{,}00104$, $I_3^2 \approx 0{,}00075$, razem $\approx 0{,}00181 = I^2$ ✓.
  7. Udziały: $I_1^2$: ok. 1%, $I_2^2$: ok. 57%, $I_3^2$: ok. 42%.
  
  Interpretacja: prognozy prawie nie są obciążone (średnio trafiają w poziom), ale **główny problem to elastyczność** – $S_p > S_r$, czyli prognozy wahają się wyraźnie mocniej niż rzeczywista sprzedaż (metoda „przereagowuje”).
- **Kiedy stosować / założenia:** $S_r$, $S_p$ i $r$ liczymy z dzielnikiem $T-n$ (nie $T-n-1$) – tylko wtedy suma składników dokładnie równa się $I^2$.

> ⚠️ Do sprawdzenia: w pliku DOCX podano wzór $I^2 = I_1^2 + I_2^2 + I_3^2$ oraz $S_r$ i $S_p$, ale brakuje wzorów na $I_1^2$, $I_2^2$, $I_3^2$ i $r$ – uzupełniono je ze slajdu 24. Na slajdzie w mianowniku $r$ użyto małych liter $s_r \cdot s_p$ – to te same wielkości co $S_r$, $S_p$.

#### 11. Test Diebolda–Mariano – przypadek $h = 1$

**Krok 1 – dane:** $y_t$ (rzeczywiste), $y^*_{A,t}$ i $y^*_{B,t}$ (prognozy metod A i B), $t = 1, \dots, T$.

**Krok 2 – błędy i różnica strat:**

$$
e_{A,t} = y_t - y^*_{A,t}, \qquad e_{B,t} = y_t - y^*_{B,t}, \qquad d_t = L(e_{A,t}) - L(e_{B,t})
$$

**Krok 3 – hipotezy:**

$$
H_0: E(d_t) = 0 \qquad \text{vs.} \qquad H_1: E(d_t) \neq 0
$$

**Krok 4 – statystyka:**

$$
\bar d = \frac{1}{T}\sum_{t=1}^{T} d_t, \qquad
s_d^2 = \frac{1}{T-1}\sum_{t=1}^{T} \left(d_t - \bar d\right)^2, \qquad
SE(\bar d) = \frac{s_d}{\sqrt{T}}, \qquad
DM = \frac{\bar d}{SE(\bar d)}
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $L(\cdot)$ | *funkcja straty (loss function)*, np. $L(e) = e^2$ (kwadratowa) lub $L(e) = \lvert e\rvert$ (bezwzględna) |
| $d_t$ | różnica strat metody A i B w okresie $t$; $d_t < 0$ → metoda A miała mniejszą stratę |
| $\bar d$ | średnia różnica strat |
| $s_d$ | odchylenie standardowe różnic strat |
| $SE(\bar d)$ | błąd standardowy średniej różnicy strat |
| $h$ | horyzont prognozy (ile okresów naprzód) |

- **Co mówi ten wzór:** DM to zwykły test $t$ dla średniej różnicy strat. Przy $H_0$ (obie metody równie dokładne) w wersji asymptotycznej $DM \sim N(0,1)$. Test jest **dwustronny**: odrzucamy $H_0$, gdy $|DM| > 1{,}96$ (przy $\alpha = 0{,}05$). Znak DM mówi, która metoda jest lepsza ($DM < 0$ → A).
- **Przykład liczbowy:** 5 okresów, funkcja straty kwadratowa.

| $t$ | $e_{A,t}$ | $e_{B,t}$ | $e_A^2$ | $e_B^2$ | $d_t$ |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 9 | −5 |
| 2 | −1 | −2 | 1 | 4 | −3 |
| 3 | 3 | 2 | 9 | 4 | 5 |
| 4 | −2 | −3 | 4 | 9 | −5 |
| 5 | 1 | 2 | 1 | 4 | −3 |

  1. $\bar d = (-5-3+5-5-3)/5 = -11/5 = -2{,}2$ → metoda A średnio lepsza.
  2. Odchylenia od średniej: $-2{,}8;\ -0{,}8;\ 7{,}2;\ -2{,}8;\ -0{,}8$; suma kwadratów: $7{,}84 + 0{,}64 + 51{,}84 + 7{,}84 + 0{,}64 = 68{,}8$.
  3. $s_d^2 = 68{,}8 / 4 = 17{,}2$, $s_d \approx 4{,}147$.
  4. $SE(\bar d) = 4{,}147 / \sqrt{5} \approx 1{,}855$.
  5. $DM = -2{,}2 / 1{,}855 \approx -1{,}19$.
  
  Interpretacja: $|DM| = 1{,}19 < 1{,}96$ → **brak podstaw do odrzucenia $H_0$**. Choć metoda A miała w próbie niższy MSE, różnica nie jest statystycznie istotna (przy tak krótkiej próbie wersja asymptotyczna jest zresztą tylko przybliżeniem).
- **Kiedy stosować / założenia:** prognozy tej samej zmiennej, tych samych momentów i tego samego horyzontu; dla $h = 1$ i **braku autokorelacji** $d_t$. Gdy $d_t$ jest autokorelacyjne lub $h > 1$ – zwykły SE zastępujemy estymatorem długookresowej wariancji (wzór 12). Slajd cytuje też poprawkę Harveya, Leybourne'a i Newbolda (1997) dla małych prób – bez podania wzoru.

#### 12. Test DM przy prognozach wielookresowych – autokorelacja i HAC

**Ogólna postać:**

$$
DM = \frac{\bar d}{\sqrt{\hat\Omega / T}}, \qquad \Omega = \gamma_0 + 2\sum_{k=1}^{\infty} \gamma_k
$$

**Wariant 3A – horyzont $h$, prognozy nakładające się:**

$$
\hat\Omega = \hat\gamma_0 + 2\sum_{k=1}^{h-1} \hat\gamma_k
$$

**Wariant 3B – HAC / Newey–West (z wagami Bartletta):**

$$
\hat\Omega_{NW} = \hat\gamma_0 + 2\sum_{k=1}^{q} \left(1 - \frac{k}{q+1}\right)\hat\gamma_k, \qquad w_k = 1 - \frac{k}{q+1}
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $\Omega$ | długookresowa wariancja procesu $d_t$ – wyznacza błąd standardowy $\bar d$ |
| $\gamma_k$ ($\hat\gamma_k$) | autokowariancja $d_t$ dla opóźnienia $k$ (jej oszacowanie); $\gamma_0$ – zwykła wariancja |
| $q$ | maksymalne uwzględnione opóźnienie (*bandwidth / truncation lag*) |
| $w_k$ | waga autokowariancji rzędu $k$ (*waga Bartletta*) |

- **Co mówi ten wzór:** jeśli błędy z kolejnych okresów są skorelowane (np. prognozy 4 kwartały naprzód robione co kwartał „zachodzą na siebie”), to zwykła wariancja zaniża niepewność. Dodajemy więc autokowariancje. W wariancie Newey–West dalsze opóźnienia dostają coraz mniejsze wagi, co gwarantuje nieujemność $\hat\Omega$.
- **Przykład liczbowy:**
  - Wariant 3A, $h = 4$: uwzględniamy autokowariancje $k = 1, 2, 3$. Dla $h = 1$ suma jest pusta ($\hat\Omega = \hat\gamma_0$ – zwykły przypadek).
  - Wagi Bartletta dla $q = 3$: $w_1 = 1 - \frac14 = 0{,}75$, $w_2 = 0{,}5$, $w_3 = 0{,}25$. Jeśli np. $\hat\gamma_0 = 10$, $\hat\gamma_1 = 4$, $\hat\gamma_2 = 2$, $\hat\gamma_3 = 1$, to $\hat\Omega_{NW} = 10 + 2(0{,}75 \cdot 4 + 0{,}5 \cdot 2 + 0{,}25 \cdot 1) = 10 + 2 \cdot 4{,}25 = 18{,}5$ – prawie dwa razy więcej niż sama wariancja, więc $|DM|$ będzie odpowiednio mniejsze.
- **Kiedy stosować / założenia – minimalna reguła dydaktyczna ze slajdu:**
  - $h = 1$: zacznij od zwykłego SE, czyli $q = 0$;
  - $h > 1$ i prognozy nakładające się: zacznij od $q = h - 1$;
  - następnie sprawdź **odporność** wyniku na alternatywne wartości $q$ (jeśli $d_t$ ma dodatkową autokorelację, sprawdź większe $q$).

### Przykłady praktyczne

**Zadanie 1 – czy prognoza jest dopuszczalna?**
Firma prognozuje kwartalne zamówienia (w tys. szt.). Prognozy wygasłe i realizacje z ostatnich 3 kwartałów: $Y = (50;\ 54;\ 52)$, $Y^* = (48;\ 55;\ 56)$. Prognoza autentyczna na kolejny kwartał: $Y^*_{T+1} = 57$. Czy prognoza jest dopuszczalna jako krótkoterminowa?

1. Błędy $q_i = Y_i - Y_i^*$: $2;\ -1;\ -4$.
2. Kwadraty: $4;\ 1;\ 16$; suma $= 21$.
3. MSE $= 21/3 = 7$; RMSE $S^* = \sqrt{7} \approx 2{,}65$ tys. szt.
4. $\eta = 2{,}65 / 57 \cdot 100\% \approx 4{,}64\%$.
5. Wniosek: $4{,}64\% < 5\%$ → prognoza **dopuszczalna jako krótkoterminowa** (i badawcza), ale nie spełnia wymogu dla prognozy realistycznej ($<3\%$).

**Zadanie 2 – która metoda lepsza wg MAE i MAPE?**
Rzeczywiste: $Y = (200;\ 220;\ 210)$. Metoda A: $(190;\ 225;\ 215)$, metoda B: $(205;\ 205;\ 212)$.

| | błędy $\lvert q\rvert$ | MAE | błędy względne | MAPE |
|---|---|---|---|---|
| A | 10; 5; 5 | $20/3 \approx 6{,}67$ | 5,00%; 2,27%; 2,38% | $\approx 3{,}22\%$ |
| B | 5; 15; 2 | $22/3 \approx 7{,}33$ | 2,50%; 6,82%; 0,95% | $\approx 3{,}42\%$ |

Wniosek: metoda A ma niższe MAE i MAPE – w tej próbie jest lepsza. Czy różnica jest **istotna**, rozstrzygnąłby dopiero test Diebolda–Mariano (przy 3 obserwacjach – raczej nie).

### Powiązania

- Mierniki błędów ex post będą używane do porównywania metod z kolejnych wykładów: naiwnych i opartych na średnich, wygładzania wykładniczego (w tym Holta), modeli ekonometrycznych.
- Dekompozycja Theila korzysta z pojęć ze statystyki opisowej: średnia, odchylenie standardowe, kowariancja i korelacja Pearsona.
- Test DM to zastosowanie testu istotności dla średniej (statystyka $t$/rozkład normalny) i pojęcia autokorelacji z analizy szeregów czasowych.

### Pytania kontrolne

1. Dlaczego zdanie „Jeśli kurs EUR spadnie poniżej 4 zł, eksport spadnie o 5%” nie jest prognozą? Czym jest?
2. Czym różni się prognoza krótkookresowa od długookresowej według kryterium M. Cieślak?
3. Co to jest prognoza wygasła i jakie dwa warunki musi spełniać, by można ją było użyć do oceny błędu prognozy autentycznej?
4. RMSE = 5, MAE = 2. Co ta różnica mówi o rozkładzie błędów?
5. W dekompozycji Theila udział $I_1^2$ wynosi 70%. Co jest głównym problemem prognoz i jak można go poprawić?
6. Metoda A ma niższy RMSE niż B, ale statystyka DM wynosi 0,8. Jaki wniosek?

<details><summary>Odpowiedzi</summary>

1. To sąd **warunkowy** („jeżeli A, to B”), a prognoza musi być bezwarunkowa. To **symulacja** (odpowiada na pytanie „co by było, gdyby”); brakuje też dokładnej determinanty czasowej.
2. Do momentu prognozowanego w krótkim okresie mogą zajść tylko zmiany **ilościowe**; w długim – zmiany ilościowe i **poważne zmiany jakościowe**.
3. To prognoza na moment $t \le T$, dla którego znamy już rzeczywistą wartość. Musi być sporządzona **tą samą procedurą** i **na tę samą odległość (horyzont)** co prognoza autentyczna.
4. Duża przewaga RMSE nad MAE oznacza, że błędy są nierówne – większość pomyłek jest mała, ale zdarzają się pojedyncze duże (RMSE silnie je „karze”).
5. **Obciążoność** – prognozy systematycznie przeszacowują lub niedoszacowują średni poziom zmiennej. Można to poprawić np. korektą o średni błąd lub zmianą metody (np. uwzględnieniem trendu).
6. $|DM| = 0{,}8 < 1{,}96$ → nie odrzucamy $H_0$ o równej dokładności; przewaga A w RMSE może być przypadkowa – opisuje tylko próbę.

</details>

---

## Wykład 2 – Procedury proste: metody naiwne i średnie <a id="wyklad-02"></a>

**Źródło:** `W02_metody_proste.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje (statystyka, szeregi czasowe) · **Data dodania:** 2026-10-03

### W skrócie

Wykład omawia **procedury proste** (cz. 1) – najprostsze metody prognozowania, które nie wymagają szacowania modelu ekonometrycznego. Metody są pogrupowane według tego, jak zachowuje się zjawisko: (1) **stały poziom** – zasada *status quo* (ostatnia wartość, średnia), (2) **tendencja rozwojowa** – przedłużenie ostatniego lub przeciętnego przyrostu (bezwzględnego albo względnego), średnie ruchome, (3) **tendencja z sezonowością** – przyrosty liczone między analogicznymi sezonami. Mimo prostoty metody te są ważnym punktem odniesienia (*benchmark*): bardziej złożona metoda ma sens tylko wtedy, gdy jest od nich wyraźnie lepsza (por. mierniki błędów i test DM z [Wykładu 1](#wyklad-01-wzory)).

### Kluczowe pojęcia <a id="wyklad-02-pojecia"></a>

#### Prognoza według zasady status quo
- **Definicja (formalnie):** stosowana, gdy w zjawisku **brak wyraźnej tendencji rozwojowej** (zachowany jest stały poziom zjawiska). Dwa warianty:
  - *Wariant 1:* w przyszłości będzie tak, jak było **ostatnio** (metoda naiwna),
  - *Wariant 2:* w przyszłości będzie tak, jak **średnio** było w ostatnim okresie (np. roku).
- **Po ludzku:** „jutro będzie tak jak dziś” albo „będzie tak jak zwykle”.
- **Przykład z życia:** prognoza miesięcznego rachunku za internet (stały abonament) – ostatnia wartość jest świetną prognozą.
- **Uwaga / typowy błąd:** przy zjawisku z trendem metoda status quo systematycznie się spóźnia (prognozy za niskie przy wzroście) – to widać jako duży składnik obciążoności $I_1^2$ w dekompozycji Theila.

#### Metoda naiwna (naive forecast)
- **Definicja (formalnie):** $Y_t^* = Y_{t-1}$ – prognozą jest ostatnia znana wartość. Przy sezonowości (np. kwartalnej) – wartość z **analogicznego sezonu** poprzedniego cyklu: $Y_t^* = Y_{t-4}$.
- **Po ludzku:** sprzedaż lodów w lipcu prognozujemy nie na podstawie czerwca, tylko lipca zeszłego roku.
- **Uwaga:** metoda daje **płaską** ścieżkę prognoz – ta sama liczba na wszystkie kolejne okresy (na slajdzie: 265,4 tys. zł na każdy kwartał 2009 r.).

#### Prognoza według tendencji rozwojowej
- **Definicja (formalnie):** stosowana, gdy w zjawisku można zdiagnozować **tendencję rozwojową**, ale **nie szacujemy jej metodami ekonometrycznymi**. Warianty:
  - *Wariant 1:* w przyszłości będzie tak, jak **ostatnio wzrósł** poziom,
  - *Wariant 2:* w przyszłości będzie tak, jak **średnio w przeszłości wzrastał** poziom.
- Przyrost można mierzyć:
  - **bezwzględnie** (*absolute*) – o ile jednostek (np. +13,3 tys. zł na kwartał) → ścieżka prognoz to **linia prosta**,
  - **względnie** (*relative*) – o ile procent (np. +9,8% na kwartał) → ścieżka prognoz to **krzywa wykładnicza** (procent składany).
- **Przykład z życia:** wynagrodzenia rosną zwykle w tempie procentowym (względnym), a np. liczba zainstalowanych przez gminę latarni – raczej o stałą liczbę rocznie (bezwzględnie).

#### Rozszerzający się stożek prognoz
- **Wykres ze slajdu:** okresy 1–3 to dane (220,1; 252,1; 265,4 tys. zł), okresy 4–8 to prognozy. Z ostatniej obserwacji wychodzą trzy linie prognoz:

```chart
{
  "title": "Koszty operacyjne – trzy warianty prognozy",
  "x": { "label": "okres", "values": [1, 2, 3, 4, 5, 6, 7, 8] },
  "y": { "label": "tys. zł", "min": 0, "max": 450, "step": 50 },
  "split": { "after": 3, "left": "dane", "right": "prognozy" },
  "series": [
    { "name": "dane", "color": "text", "values": [220.1, 252.1, 265.4, null, null, null, null, null] },
    { "name": "ostatni przyrost bezwzględny (+13,3)", "color": "orange", "dash": true,
      "values": [null, null, 265.4, 278.7, 292.0, 305.3, 318.6, 331.9] },
    { "name": "przeciętny przyrost bezwzględny (+22,65)", "color": "gray", "dash": true,
      "values": [null, null, 265.4, 288.05, 310.7, 333.35, 356.0, 378.65] },
    { "name": "przeciętne tempo względne (+9,8%)", "color": "yellow", "dash": true,
      "values": [null, null, 265.4, 291.43, 320.02, 351.42, 385.89, 423.74] }
  ]
}
```

  - dolna (pomarańczowa) – ostatni przyrost bezwzględny (+13,3 na okres), od 278,7 do 331,9,
  - środkowa (szara) – przeciętny przyrost bezwzględny (+22,65), od 288,05 do 378,65,
  - górna (żółta) – przeciętne tempo względne (+9,8%), od 291,4 do 423,7 (zakrzywia się ku górze).
- **Po ludzku:** im dalej w przyszłość, tym bardziej prognozy z różnych (równie „rozsądnych”) założeń się rozjeżdżają – niepewność rośnie z horyzontem. Na trzech obserwacjach nie da się rozstrzygnąć, które założenie jest właściwe.

#### Średnia ruchoma (moving average)
- **Definicja (formalnie):** prognoza jest średnią z $k$ **ostatnich** obserwacji; $k$ nazywane jest **stałą wygładzania**. W wersji **ważonej** nowsze obserwacje mają większe wagi: $0 < w_1 < w_2 < \dots < w_k \le 1$.
- **Po ludzku:** zamiast brać pod uwagę całą historię (jak prosta średnia) albo tylko ostatnią wartość (jak metoda naiwna), bierzemy „okno” kilku ostatnich okresów, które przesuwa się wraz z czasem.
- **Przykład z życia:** średnia temperatura z ostatnich 7 dni jako prognoza na jutro; średnia z 3 ostatnich miesięcy sprzedaży jako plan zatowarowania.
- **Uwaga / typowy błąd:**
  - małe $k$ → prognoza szybko reaguje na zmiany, ale też na przypadkowe skoki; duże $k$ → prognoza gładka, ale reaguje z opóźnieniem,
  - średnia ruchoma (prosta i ważona) **nie przedłuża trendu** – przy rosnącym szeregu będzie systematycznie zaniżać prognozy.

> ⚠️ Do sprawdzenia: slajd 11 jest zatytułowany „Wariant 2: w przyszłości będzie tak, jak średnio w przeszłości wzrastał poziom”, ale podane wzory (prosta średnia arytmetyczna, średnie ruchome) uśredniają **poziomy** zmiennej, a nie przyrosty. Średnie te pasują raczej do zasady status quo (wariant 2: „jak średnio było”). Dla tendencji rozwojowej uśrednia się przyrosty – co robi wzór na $\bar c_{bezwzg}$.

#### Prognoza według tendencji rozwojowej z sezonowością
- **Definicja (formalnie):** gdy diagnozujemy tendencję rozwojową (bez szacowania ekonometrycznego) i dodatkowo zakładamy **sezonowe zmiany** w szeregu. Warianty:
  - *Wariant 1:* będzie tak, jak **ostatnio wzrósł poziom pomiędzy analogicznymi sezonami** ostatnich cykli,
  - *Wariant 2:* będzie tak, jak **średnio wzrósł poziom pomiędzy sezonami ostatniego cyklu**.
- **Po ludzku:** prognozę na II kwartał budujemy z II kwartału zeszłego roku, poprawionego o to, o ile ostatnio „rok do roku” urosła sprzedaż.
- **Sezon i cykl:** *cykl* to pełny okres powtarzania się wzorca (np. rok), *sezon* to jego część (np. kwartał); $N$ – liczba sezonów w cyklu (dla danych kwartalnych $N = 4$, miesięcznych $N = 12$).

### Wzory <a id="wyklad-02-wzory"></a>

**Dane ze slajdów (koszty operacyjne, tys. zł):** I'08 = 220,1; II'08 = 252,1; III'08 = 265,4.

#### 1. Metoda naiwna (status quo, wariant 1)

$$
Y_t^* = Y_{t-1} \qquad\qquad \text{przy sezonowości kwartalnej:}\quad Y_t^* = Y_{t-4}
$$

- **Oznaczenia:** $Y_t^*$ – prognoza na okres $t$; $Y_{t-1}$ – ostatnia znana wartość; $Y_{t-4}$ – wartość sprzed 4 kwartałów (ten sam kwartał rok wcześniej).
- **Co mówi ten wzór:** jutro będzie jak dziś (albo: ten kwartał będzie jak ten sam kwartał rok temu).
- **Przykład liczbowy (slajd):** ostatnie koszty III'08 = 265,4 tys. zł → prognozy na I'09, II'09, III'09, IV'09 = **265,4** tys. zł każda.
- **Kiedy stosować / założenia:** brak trendu, stały poziom zjawiska (lub stały wzorzec sezonowy przy wersji $Y_{t-4}$). Najprostszy punkt odniesienia dla innych metod.

#### 2. Prosta średnia arytmetyczna (status quo, wariant 2)

$$
Y_t^* = \frac{Y_1 + Y_2 + \dots + Y_{t-1}}{t-1}
$$

- **Oznaczenia:** $Y_1, \dots, Y_{t-1}$ – wszystkie dotychczasowe obserwacje; $t-1$ – ich liczba.
- **Co mówi ten wzór:** prognozą jest średnia z całej dostępnej historii; każda obserwacja ma tę samą wagę.
- **Przykład liczbowy (slajd):** $Y^* = \frac{220{,}1 + 252{,}1 + 265{,}4}{3} = \frac{737{,}6}{3} \approx 245{,}9 \approx 246$ tys. zł → prognoza 246 tys. zł na każdy kwartał 2009 r.
- **Kiedy stosować / założenia:** zjawisko waha się losowo wokół stałego poziomu. Przy trendzie (jak tutaj – koszty rosną) średnia będzie wyraźnie zaniżona: 246 jest poniżej nawet ostatniej obserwacji.

#### 3. Metoda naiwna z jednookresową tendencją rozwojową (wariant 1)

$$
Y_t^* = Y_{t-1} + (Y_{t-1} - Y_{t-2}) \qquad \text{(przyrost bezwzględny)}
$$

$$
Y_t^* = \frac{Y_{t-1}}{Y_{t-2}} \cdot Y_{t-1} \qquad \text{(przyrost względny)}
$$

- **Oznaczenia:** $Y_{t-1} - Y_{t-2}$ – ostatni przyrost bezwzględny; $Y_{t-1}/Y_{t-2}$ – ostatni indeks dynamiki (np. 1,05 = wzrost o 5%).
- **Co mówi ten wzór:** zakładamy, że poziom wzrośnie znowu o tyle samo (jednostek lub procent), co ostatnio.
- **Przykład liczbowy (slajd, wersja bezwzględna):**
  1. Ostatni przyrost: $265{,}4 - 252{,}1 = 13{,}3$.
  2. IV'08: $265{,}4 + 13{,}3 = 278{,}7$.
  3. Prognozy na kolejne okresy powstają przez dalsze dodawanie 13,3:

| Okres | IV'08 | I'09 | II'09 | III'09 | IV'09 |
|---|---|---|---|---|---|
| $KOP^*$ | 278,7 | 292,0 | 305,3 | 318,6 | 331,9 |

  (na slajdzie: „=265,4+(265,4−252,1)”, „=278,7+(278,7−265,4)” – czyli prognozę traktuje się dalej jak obserwację).
- **Przykład liczbowy (wersja względna – własny):** $Y^*_{IV'08} = \frac{265{,}4}{252{,}1} \cdot 265{,}4 \approx 1{,}0528 \cdot 265{,}4 \approx 279{,}4$.
- **Kiedy stosować / założenia:** zjawisko z wyraźnym trendem, a ostatni przyrost jest reprezentatywny. Bardzo wrażliwe na przypadkowe wahania ostatniego okresu.

#### 4. Metoda naiwna z wielookresową tendencją – przeciętny przyrost bezwzględny

$$
Y_t^* = Y_{t-1} + \bar c_{bezwzg}, \qquad \bar c_{bezwzg} = \frac{Y_k - Y_p}{k - p}
$$

- **Oznaczenia:** $Y_p$ – wartość na **p**oczątku okresu, z którego liczymy przyrost; $Y_k$ – wartość na **k**ońcu; $k - p$ – liczba okresów między nimi; $\bar c_{bezwzg}$ – przeciętny przyrost bezwzględny na okres (w jednostkach zmiennej).
- **Co mówi ten wzór:** poziom będzie rósł o tyle jednostek na okres, ile przeciętnie rósł w przeszłości. Przeciętny przyrost to po prostu (zmiana całkowita) / (liczba okresów) – wartości pośrednie się „skracają”.
- **Przykład liczbowy (slajd):**
  1. $\bar c_{bezwzg} = \frac{265{,}4 - 220{,}1}{3 - 1} = \frac{45{,}3}{2} = 22{,}65$ tys. zł na kwartał.
  2. IV'08: $265{,}4 + 22{,}65 = 288{,}05$; I'09: $288{,}05 + 22{,}65 = 310{,}7$ itd.

| Okres | IV'08 | I'09 | II'09 | III'09 | IV'09 |
|---|---|---|---|---|---|
| $KOP^*$ | 288,05 | 310,70 | 333,35 | 356,00 | 378,65 |

- **Kiedy stosować / założenia:** trend w przybliżeniu **liniowy** (stałe przyrosty). Uwaga: wynik zależy tylko od pierwszej i ostatniej obserwacji – jeśli któraś z nich jest nietypowa, przeciętny przyrost będzie zafałszowany.

#### 5. Metoda naiwna z wielookresową tendencją – przeciętne tempo względne

$$
Y_t^* = (1 + \bar c_{wzgl}) \cdot Y_{t-1}, \qquad \bar c_{wzgl} = \sqrt[k-p]{\frac{Y_k}{Y_p}} - 1
$$

- **Oznaczenia:** $\bar c_{wzgl}$ – przeciętne tempo wzrostu na okres (ułamek, np. 0,098 = 9,8%); $\sqrt[k-p]{\cdot}$ – pierwiastek stopnia $k-p$ (średnia geometryczna indeksów dynamiki).
- **Co mówi ten wzór:** poziom będzie rósł o stały **procent** na okres. Używamy średniej **geometrycznej**, bo procenty się składają (mnożą), a nie dodają.
- **Przykład liczbowy (slajd):**
  1. $\frac{265{,}4}{220{,}1} \approx 1{,}2058$.
  2. $\sqrt{1{,}2058} \approx 1{,}0981$, więc $\bar c_{wzgl} \approx 0{,}0981$ (9,81% na kwartał).
  3. IV'08: $265{,}4 \cdot 1{,}0981 \approx 291{,}44$; I'09: $291{,}44 \cdot 1{,}0981 \approx 320{,}02$ itd.

| Okres | IV'08 | I'09 | II'09 | III'09 | IV'09 |
|---|---|---|---|---|---|
| $KOP^*$ | 291,44 | 320,02 | 351,42 | 385,89 | 423,74 |

- **Kiedy stosować / założenia:** trend **wykładniczy** (stałe tempo procentowe) – typowy dla cen, płac, PKB nominalnego. Przy dłuższym horyzoncie prognozy szybko „odjeżdżają” w górę (patrz stożek prognoz).

> ⚠️ Do sprawdzenia: na slajdzie 9 współczynnik oznaczono jako $c_{bezwgl}$, choć jest to przeciętne tempo **względne** ($c_{wzgl}$) – literówka. Ponadto prognoza na I'09 podana jest jako 320,23, a z rachunku $291{,}435 \cdot 1{,}098096 \approx 320{,}02$; dalsze wartości ze slajdu (351,42; 385,89; 423,74) są zgodne z 320,02, więc 320,23 to najpewniej pomyłka w przepisywaniu.

#### 6. Średnia ruchoma prosta

$$
Y_t^* = \frac{1}{k} \sum_{i=t-k}^{t-1} Y_i
$$

- **Oznaczenia:** $k$ – liczba wyrazów średniej (stała wygładzania); sumujemy $k$ ostatnich obserwacji: od $Y_{t-k}$ do $Y_{t-1}$.
- **Co mówi ten wzór:** prognoza to średnia z ostatnich $k$ okresów; każda z nich waży $1/k$, starsze nie liczą się wcale.
- **Przykład liczbowy (slajd, sprzedaż kwartalna, $k = 4$):**

| Rok | 1998 | | | | 1999 | | | | 2000 | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kwartał | I | II | III | IV | I | II | III | IV | I | II | III | IV |
| Sprzedaż | 21 | 22 | 21 | 20 | 21 | 20 | 22 | 21 | 20 | 21 | 22 | – |
| $Y^*$ | – | – | – | – | 21 | 21 | 20,5 | 20,75 | 21 | 20,75 | 21 | 21 |

  Rachunek dla I'99: $\frac{21 + 22 + 21 + 20}{4} = 21$; dla III'99: $\frac{21 + 20 + 21 + 20}{4} = 20{,}5$; dla IV'00 (prognoza na przyszłość): $\frac{21 + 20 + 21 + 22}{4} = 21$.
- **Kiedy stosować / założenia:** brak trendu, losowe wahania wokół stałego poziomu. Dla danych kwartalnych $k = 4$ ma dodatkową zaletę – każda średnia obejmuje po jednym z każdego kwartału, więc wahania sezonowe się „wyrównują”. *(uzupełnienie spoza wykładu)*

#### 7. Średnia ruchoma ważona

$$
Y_t^* = \sum_{i=t-k}^{t-1} Y_i \cdot w_{i-(t-k-1)}, \qquad 0 < w_1 < w_2 < \dots < w_k \le 1
$$

- **Oznaczenia:** $w_1$ – waga **najstarszej** obserwacji w oknie ($Y_{t-k}$), $w_k$ – waga **najnowszej** ($Y_{t-1}$). Indeks $i-(t-k-1)$ przebiega od 1 do $k$. Wagi powinny sumować się do 1 – *(warunek $\sum w_j = 1$ nie jest zapisany na slajdzie, ale spełnia go przykład: $0{,}2 + 0{,}3 + 0{,}5 = 1$)*.
- **Co mówi ten wzór:** jak średnia ruchoma, ale świeższe dane liczą się bardziej – prognoza szybciej reaguje na zmiany.
- **Przykład liczbowy ($k = 3$, $w_3 = 0{,}5$, $w_2 = 0{,}3$, $w_1 = 0{,}2$, dane jak wyżej):**
  - prognoza na I'99 (z II, III, IV'98): $0{,}2 \cdot 22 + 0{,}3 \cdot 21 + 0{,}5 \cdot 20 = 4{,}4 + 6{,}3 + 10 = 20{,}7$,
  - prognoza na IV'00 (z I, II, III'00): $0{,}2 \cdot 20 + 0{,}3 \cdot 21 + 0{,}5 \cdot 22 = 4 + 6{,}3 + 11 = 21{,}3$.

| Kwartał | IV'98 | I'99 | II'99 | III'99 | IV'99 | I'00 | II'00 | III'00 | IV'00 |
|---|---|---|---|---|---|---|---|---|---|
| $Y^*$ (z rachunku) | 21,3 | 20,7 | 20,7 | 20,3 | 21,2 | 21,1 | 20,7 | 20,7 | 21,3 |

- **Kiedy stosować / założenia:** brak trendu, ale chcemy szybszej reakcji na zmiany niż w zwykłej średniej ruchomej. Dobór wag jest arbitralny – można go optymalizować, minimalizując błąd ex post (np. RMSE z [W1](#wyklad-01-wzory)).

> ⚠️ Do sprawdzenia: w tabeli na slajdzie 13 wartości $Y^*$ (21,3; 20,7; 20,7; 20,3; 21,2; 21,1; 20,7; 20,7) stoją pod kwartałami I'99–IV'00, ale z rachunku wynika, że są to prognozy na IV'98–III'00 (przesunięcie o jeden kwartał). Przy $k = 3$ pierwszą prognozę można policzyć już na IV'98 (z I–III'98 = 21,3). Poprawne wartości dla I'99–IV'00 to: 20,7; 20,7; 20,3; 21,2; 21,1; 20,7; 20,7; 21,3.

#### 8. Tendencja z sezonowością – wariant 1 (ostatni przyrost między analogicznymi sezonami)

$$
Y_t^* = Y_{t-N} + \left(Y_{t-1} - Y_{t-N-1}\right)
$$

- **Oznaczenia:** $N$ – liczba sezonów w cyklu (kwartały: $N = 4$); $Y_{t-N}$ – wartość z tego samego sezonu poprzedniego cyklu; $Y_{t-1} - Y_{t-N-1}$ – ostatni przyrost „rok do roku” (między poprzednim sezonem a tym samym sezonem cykl wcześniej).
- **Co mówi ten wzór:** bierzemy ten sam kwartał rok temu (to załatwia sezonowość) i dodajemy, o ile ostatnio urosła zmienna rok do roku (to załatwia trend).
- **Przykład liczbowy (slajd, nowe dane sprzedaży):**

| Rok | 1998 | | | | 1999 | | | | 2000 | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kwartał | I | II | III | IV | I | II | III | IV | I | II | III | IV |
| $t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Sprzedaż | 21 | 22 | 21 | 20 | 21 | 23 | 22 | 21 | 22 | 24 | 22 | – |
| $Y^*$ | – | – | – | – | – | 22 | 22 | 21 | 22 | 24 | 23 | 21 |

  - II'99 ($t = 6$): $Y_2 + (Y_5 - Y_1) = 22 + (21 - 21) = 22$,
  - II'00 ($t = 10$): $Y_6 + (Y_9 - Y_5) = 23 + (22 - 21) = 24$,
  - IV'00 ($t = 12$, prognoza na przyszłość): $Y_8 + (Y_{11} - Y_7) = 21 + (22 - 22) = 21$.
- **Kiedy stosować / założenia:** zjawisko z sezonowością o **stałej amplitudzie** (addytywną) i trendem. Potrzeba co najmniej $N + 1$ obserwacji, by policzyć pierwszą prognozę.

#### 9. Tendencja z sezonowością – wariant 2 (przeciętny przyrost w ostatnim cyklu)

$$
Y_t^* = Y_{t-N} + N \cdot \bar\Delta_{T-N}
$$

- **Oznaczenia:** $\bar\Delta_{T-N}$ – przeciętny przyrost zmiennej $Y$ **z sezonu na sezon** zaobserwowany w ostatnim cyklu; $\Delta_t = Y_t - Y_{t-1}$.
- **Co mówi ten wzór:** ten sam sezon cykl wcześniej plus $N$ razy przeciętny przyrost z sezonu na sezon (bo od $Y_{t-N}$ do $Y_t$ upływa $N$ sezonów).
- **Przykład liczbowy (slajd):** przyrosty $\Delta$: II'98 = 1; III'98 = −1; IV'98 = −1; I'99 = 1; II'99 = 2; III'99 = −1; IV'99 = −1; I'00 = 1; II'00 = 2; III'00 = −2. Prognoza na IV'00: przeciętny przyrost z 4 ostatnich sezonów $= \frac{-1 + 1 + 2 - 2}{4} = 0$, więc $Y^* = Y_8 + 4 \cdot 0 = 21$. Tabela $Y^*$ na slajdzie jest identyczna jak dla wariantu 1: 22; 22; 21; 22; 24; 23; 21.
- **Dlaczego wyniki są identyczne? (własna obserwacja):** jeśli $\bar\Delta$ liczymy z $N$ ostatnich przyrostów, to $N \cdot \bar\Delta = \Delta_{t-N} + \dots + \Delta_{t-1} = Y_{t-1} - Y_{t-N-1}$ (suma przyrostów „teleskopuje się”). Wtedy wariant 2 sprowadza się dokładnie do wariantu 1. Warianty różnią się dopiero, gdy $\bar\Delta$ liczymy z innego okna (np. z ustalonego, pełnego ostatniego cyklu kalendarzowego).
- **Kiedy stosować / założenia:** jak w wariancie 1.

> ⚠️ Do sprawdzenia: oznaczenie $\bar\Delta_{T-N}$ sugeruje przyrost liczony względem końca próby $T$ (stały dla wszystkich prognoz), a tabela na slajdzie liczy go „kroczącą” metodą (z $N$ ostatnich przyrostów przed $t$). Warto dopytać, którą wersję stosować na kolokwium.

### Przykłady praktyczne

**Zadanie 1 – metoda naiwna czy średnia ruchoma? (dane ze slajdu 12)**
Porównaj trafność metody naiwnej ($Y_t^* = Y_{t-1}$) i średniej ruchomej $k = 4$ w okresie I'99–III'00 za pomocą MAE.

| Kwartał | I'99 | II'99 | III'99 | IV'99 | I'00 | II'00 | III'00 |
|---|---|---|---|---|---|---|---|
| Sprzedaż $Y$ | 21 | 20 | 22 | 21 | 20 | 21 | 22 |
| Naiwna $Y^*$ | 20 | 21 | 20 | 22 | 21 | 20 | 21 |
| $\lvert q\rvert$ naiwna | 1 | 1 | 2 | 1 | 1 | 1 | 1 |
| ŚR(4) $Y^*$ | 21 | 21 | 20,5 | 20,75 | 21 | 20,75 | 21 |
| $\lvert q\rvert$ ŚR(4) | 0 | 1 | 1,5 | 0,25 | 1 | 0,25 | 1 |

1. MAE naiwna $= \frac{1+1+2+1+1+1+1}{7} = \frac{8}{7} \approx 1{,}14$.
2. MAE ŚR(4) $= \frac{0+1+1{,}5+0{,}25+1+0{,}25+1}{7} = \frac{5}{7} \approx 0{,}71$.
3. Wniosek: średnia ruchoma jest wyraźnie trafniejsza – szereg nie ma trendu i waha się losowo wokół ok. 21, więc uśrednianie „wycina” szum, a metoda naiwna powiela każde przypadkowe wahnięcie.

**Zadanie 2 – przyrost bezwzględny czy względny?**
Przychody firmy: 2023 r. – 400 tys. zł, 2025 r. – 484 tys. zł. Wyznacz prognozy na 2026 i 2027 r. obiema metodami wielookresowymi.

1. $\bar c_{bezwzg} = \frac{484 - 400}{2} = 42$ → 2026: $484 + 42 = 526$; 2027: $526 + 42 = 568$ tys. zł.
2. $\bar c_{wzgl} = \sqrt{\frac{484}{400}} - 1 = \sqrt{1{,}21} - 1 = 1{,}1 - 1 = 0{,}1$ → 2026: $484 \cdot 1{,}1 = 532{,}4$; 2027: $532{,}4 \cdot 1{,}1 = 585{,}64$ tys. zł.
3. Wniosek: różnica rośnie z horyzontem (6,4 tys. zł w 2026 r., 17,6 tys. zł w 2027 r.) – to właśnie „rozszerzający się stożek prognoz”. Wybór metody zależy od tego, czy firma rośnie o stałą kwotę, czy w stałym tempie procentowym.

### Powiązania

- Trafność wszystkich procedur prostych ocenia się miernikami z [Wykładu 1](#wyklad-01-wzory) (MAE, RMSE, MAPE), a istotność różnic między nimi – testem Diebolda–Mariano.
- Średnia ruchoma ważona z wagami rosnącymi dla nowszych obserwacji jest wstępem do **wygładzania wykładniczego** ([Wykład 3](#wyklad-03)), gdzie wagi maleją wykładniczo i obejmują całą historię.
- Przeciętne tempo względne to **średnia geometryczna** indeksów dynamiki – znana ze statystyki opisowej (indeksy łańcuchowe).

### Pytania kontrolne

1. Kiedy stosuje się prognozę według zasady status quo, a kiedy według tendencji rozwojowej?
2. Dlaczego do wyznaczenia przeciętnego tempa wzrostu używa się średniej geometrycznej, a nie arytmetycznej?
3. Co się dzieje z prognozą ze średniej ruchomej, gdy zwiększamy $k$?
4. Szereg miesięczny ze sprzedażą lodów ma wyraźną sezonowość. Jak zapisać dla niego metodę naiwną sezonową?
5. Dlaczego prognozy z różnych procedur „rozjeżdżają się” wraz z horyzontem?

<details><summary>Odpowiedzi</summary>

1. Status quo – gdy brak wyraźnej tendencji (stały poziom zjawiska). Tendencja rozwojowa – gdy można zdiagnozować trend, ale nie szacujemy go modelem ekonometrycznym.
2. Bo zmiany procentowe się **składają** (mnożą): wzrost o 10%, a potem o 10% to łącznie $1{,}1 \cdot 1{,}1 = 1{,}21$, czyli 21%, a nie 20%. Średnia geometryczna daje stałe tempo, które po $k-p$ okresach odtwarza dokładnie całkowitą zmianę $Y_k / Y_p$.
3. Prognoza staje się gładsza (mniej reaguje na przypadkowe wahania), ale reaguje z większym opóźnieniem na rzeczywiste zmiany poziomu.
4. $Y_t^* = Y_{t-12}$ – prognozą na dany miesiąc jest wartość z tego samego miesiąca rok wcześniej.
5. Bo każda procedura przyjmuje inne założenie o przyszłych przyrostach (ostatni / przeciętny, bezwzględny / względny), a różnice w przyrostach kumulują się z każdym kolejnym okresem – niepewność rośnie z horyzontem („stożek prognoz”).

</details>

---

## Wykład 3 – Metody adaptacyjne: wygładzanie wykładnicze <a id="wyklad-03"></a>

**Źródło:** `W03_metody_adaptacyjne.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje (szeregi czasowe) · **Data dodania:** 2026-10-03

### W skrócie

Wykład przedstawia rodzinę metod **wygładzania wykładniczego** (*exponential smoothing*) – metod adaptacyjnych, w których prognoza jest na bieżąco korygowana o popełniony błąd, a starsze obserwacje dostają wykładniczo malejące wagi. Omówiono trzy modele, z których każdy dodaje kolejną składową szeregu: **prosty model Browna** (tylko poziom), **liniowy model Holta** (poziom + trend) i **model Wintersa** w wersji addytywnej i multiplikatywnej (poziom + trend + sezonowość), wraz ze sposobami ustalania wartości początkowych. Przykłady liczbowe pokazują pełne obliczenia w arkuszu i ocenę trafności średnim błędem kwadratowym ex post ([W1](#wyklad-01-wzory)). To jedne z najczęściej stosowanych w praktyce metod prognozowania krótkookresowego (sprzedaż, zapasy, popyt).

### Kluczowe pojęcia <a id="wyklad-03-pojecia"></a>

#### Wygładzanie wykładnicze (exponential smoothing)
- **Definicja (formalnie – cechy ze slajdu):**
  - znajduje zastosowanie w prognozowaniu **szeregów czasowych**,
  - spełnia postulaty dotyczące **postarzania informacji**,
  - ma (w ograniczonym zakresie) **własności adaptacyjne** do zmian strukturalnych szeregu,
  - w zależności od składowych szeregu (poziom, trend, sezonowość) można osobno „modelować” każdą ze składowych.
- **Po ludzku:** prognoza to „poprzednia prognoza + kawałek ostatniej pomyłki”. Jeśli ostatnio prognoza była za niska, następną trochę podnosimy. Starsze dane wciąż się liczą, ale tym mniej, im są starsze.
- **Przykład z życia:** kierownik sklepu zamawia pieczywo: „zamawiam tyle co wczoraj, ale skoro wczoraj zabrakło 10 bochenków, dodam 3” – to intuicyjne wygładzanie wykładnicze z $\alpha = 0{,}3$.

#### Postarzanie informacji
- **Definicja:** postulat, by nowsze obserwacje miały większy wpływ na prognozę niż starsze.
- **Po ludzku:** sprzedaż z zeszłego miesiąca mówi więcej o przyszłym miesiącu niż sprzedaż sprzed 3 lat.
- **Porównanie:** prosta średnia daje wszystkim obserwacjom równe wagi (brak postarzania), średnia ruchoma – równe wagi w oknie i zero poza nim ([W2](#wyklad-02-wzory)), a wygładzanie wykładnicze – wagi malejące płynnie i wykładniczo: $\alpha,\ \alpha(1-\alpha),\ \alpha(1-\alpha)^2, \dots$

#### Metoda adaptacyjna
- **Definicja:** metoda, która sama „dostosowuje się” do zmian w szeregu dzięki uwzględnianiu bieżących błędów prognozy.
- **Uwaga:** adaptacja jest **ograniczona** – po nagłej zmianie poziomu (np. otwarcie konkurencyjnego sklepu obok) prognozy dochodzą do nowego poziomu stopniowo, z opóźnieniem zależnym od $\alpha$.

#### Współczynnik wygładzania $\alpha$ (smoothing constant)
- **Definicja (formalnie):** parametr z przedziału $(0, 1)$. **Im większy, tym bardziej metoda reaguje na błędy prognozy.**
- **Po ludzku:** $\alpha$ bliskie 1 → prognoza „goni” ostatnią obserwację (zbliża się do metody naiwnej); $\alpha$ bliskie 0 → prognoza jest bardzo gładka i powolna (zbliża się do średniej z długiej historii).
- **Uwaga / typowy błąd:** $\alpha$ nie jest „prawdopodobieństwem” ani „procentem trafności”; w praktyce dobiera się je tak, by **minimalizować błąd ex post** (np. RMSE) na danych historycznych. *(uzupełnienie spoza wykładu)*

#### Składowe szeregu czasowego w modelach Holta i Wintersa
- **Poziom (średni poziom zjawiska)** $F_t$ – „gdzie szereg jest teraz” po odfiltrowaniu przypadkowych wahań.
- **Tendencja rozwojowa (trend)** $S_t$ – o ile przeciętnie poziom zmienia się z okresu na okres.
- **Sezonowość** $C_t$ – systematyczne odchylenie danego sezonu (np. kwartału) od poziomu.
  - **addytywna** – sezon dodaje/odejmuje stałą liczbę jednostek (np. „w IV kwartale +20 tys. szt.”),
  - **multiplikatywna** – sezon zmienia wartość o stały procent (np. „w IV kwartale o 15% więcej”); wahania rosną razem z poziomem szeregu.
- **Przykład z życia:** sprzedaż choinek – silna sezonowość (grudzień); sprzedaż e-booków – trend wzrostowy; sprzedaż lodów w rosnącej sieci sklepów – trend i sezonowość multiplikatywna (latem rośnie tym bardziej, im większa sieć).

### Wzory <a id="wyklad-03-wzory"></a>

#### 1. Prosty model wygładzania wykładniczego (model Browna)

$$
Y_t^* = \alpha \cdot Y_{t-1} + (1-\alpha) \cdot Y_{t-1}^* \qquad \text{lub równoważnie} \qquad Y_t^* = Y_{t-1}^* + \alpha \cdot q_{t-1}, \qquad q_t = Y_t - Y_t^*
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $Y_t^*$ | prognoza na okres $t$ |
| $Y_{t-1}$ | ostatnia rzeczywista obserwacja |
| $Y_{t-1}^*$ | poprzednia prognoza (na okres $t-1$) |
| $\alpha$ | współczynnik wygładzania, $\alpha \in (0, 1)$ |
| $q_{t-1}$ | błąd poprzedniej prognozy (rzeczywistość minus prognoza) |

- **Co mówi ten wzór:** nowa prognoza to średnia ważona ostatniej obserwacji i ostatniej prognozy. Druga postać pokazuje mechanizm adaptacji: poprzednią prognozę korygujemy o część $\alpha$ jej błędu.
- **Przejście między postaciami (krok po kroku):** $\alpha Y_{t-1} + (1-\alpha)Y_{t-1}^* = \alpha Y_{t-1} + Y_{t-1}^* - \alpha Y_{t-1}^* = Y_{t-1}^* + \alpha\,(Y_{t-1} - Y_{t-1}^*) = Y_{t-1}^* + \alpha\, q_{t-1}$.
- **Przykład liczbowy:** $Y_{t-1} = 40$, $Y_{t-1}^* = 40{,}333$, $\alpha = 0{,}6$: $Y_t^* = 0{,}6 \cdot 40 + 0{,}4 \cdot 40{,}333 = 24 + 16{,}133 = 40{,}133$. Ta sama wartość z postaci błędowej: $q_{t-1} = 40 - 40{,}333 = -0{,}333$, więc $Y_t^* = 40{,}333 + 0{,}6 \cdot (-0{,}333) = 40{,}133$.
- **Kiedy stosować / założenia:** szereg **bez trendu i bez sezonowości** (stały poziom + losowe wahania). Prognoza na kilka okresów naprzód jest **płaska** (ta sama wartość dla $T+1, T+2, \dots$) *(uzupełnienie spoza wykładu)*. Przy trendzie prognozy systematycznie „nie nadążają”.

> ⚠️ Do sprawdzenia: na slajdzie druga postać zapisana jest jako $Y_t^* = Y_{t-1} + \alpha \cdot q_{t-1}$ (bez gwiazdki przy $Y_{t-1}$). Z przekształcenia pierwszej postaci wynika $Y_t^* = Y_{t-1}^* + \alpha \cdot q_{t-1}$ – brak gwiazdki to najpewniej literówka.

#### 2. Model uwzględniający wszystkie obserwacje (rozwinięcie rekurencji)

$$
Y_t^* = \alpha Y_{t-1} + \alpha(1-\alpha) Y_{t-2} + \alpha(1-\alpha)^2 Y_{t-3} + \dots + (1-\alpha)^{t-1} Y_1^*
$$

- **Wyprowadzenie (ze slajdu, z komentarzem):**
  1. Startujemy z $Y_t^* = \alpha Y_{t-1} + (1-\alpha) Y_{t-1}^*$.
  2. Za $Y_{t-1}^*$ wstawiamy ten sam wzór o okres wcześniej: $Y_{t-1}^* = \alpha Y_{t-2} + (1-\alpha) Y_{t-2}^*$.
  3. Wymnażamy: $Y_t^* = \alpha Y_{t-1} + \alpha(1-\alpha) Y_{t-2} + (1-\alpha)^2 Y_{t-2}^*$.
  4. Powtarzamy podstawianie aż do $Y_1^*$ – każde podstawienie dokłada kolejny czynnik $(1-\alpha)$.
- **Oznaczenia:** $Y_1^*$ – wartość początkowa; $\alpha(1-\alpha)^j$ – waga obserwacji sprzed $j+1$ okresów.
- **Co mówi ten wzór:** prognoza to średnia ważona **wszystkich** przeszłych obserwacji, z wagami malejącymi **wykładniczo** (stąd nazwa metody). Wagi (razem z wagą wartości początkowej) sumują się do 1.
- **Przykład liczbowy (wagi dla $\alpha = 0{,}6$ i $\alpha = 0{,}2$):**

| Obserwacja | $Y_{t-1}$ | $Y_{t-2}$ | $Y_{t-3}$ | $Y_{t-4}$ |
|---|---|---|---|---|
| waga, $\alpha = 0{,}6$ | 0,600 | 0,240 | 0,096 | 0,038 |
| waga, $\alpha = 0{,}2$ | 0,200 | 0,160 | 0,128 | 0,102 |

  Przy $\alpha = 0{,}6$ trzy ostatnie obserwacje dają łącznie 93,6% wagi – metoda ma „krótką pamięć”; przy $\alpha = 0{,}2$ – tylko 48,8%, pamięć jest długa.
- **Kiedy stosować / założenia:** to nie jest osobna metoda do liczenia, tylko wyjaśnienie, *dlaczego* rekurencja realizuje postulat postarzania informacji. Widać też, że wpływ wartości początkowej $Y_1^*$ zanika jak $(1-\alpha)^{t-1}$ – przy małym $\alpha$ i krótkim szeregu wybór startu ma duże znaczenie.

#### 3. Wartość początkowa w modelu Browna

$$
Y_1^* = Y_1 \qquad \text{lub} \qquad Y_1^* = \frac{1}{l} \sum_{i=1}^{l} Y_i
$$

- **Oznaczenia:** $l$ – liczba pierwszych obserwacji, z których liczymy średnią startową.
- **Co mówi ten wzór:** metoda rekurencyjna potrzebuje „punktu startu”: albo pierwsza obserwacja, albo średnia z kilku pierwszych (mniej wrażliwa na przypadkowość pierwszej obserwacji).
- **Przykład liczbowy (slajd):** $l = 3$, $Y_1^* = \frac{40 + 39 + 42}{3} = 40{,}333$.

**Pełny przykład ze slajdu – sprzedaż kwartalna, $\alpha = 0{,}6$:**

| Okres | $t$ | $Y_t$ | $Y_t^*$ | $(Y_t - Y_t^*)^2$ |
|---|---|---|---|---|
| I'98 | 1 | 40 | $(40+39+42)/3 = 40{,}333$ | 0,111 |
| II | 2 | 39 | $0{,}6 \cdot 40 + 0{,}4 \cdot 40{,}333 = 40{,}133$ | 1,284 |
| III | 3 | 42 | $0{,}6 \cdot 39 + 0{,}4 \cdot 40{,}133 = 39{,}453$ | 6,486 |
| IV | 4 | 38 | $0{,}6 \cdot 42 + 0{,}4 \cdot 39{,}453 = 40{,}981$ | 8,888 |
| I'99 | 5 | 39 | $0{,}6 \cdot 38 + 0{,}4 \cdot 40{,}981 = 39{,}193$ | 0,037 |
| II | 6 | 41 | 39,077 | 3,698 |
| III | 7 | 42 | 40,231 | 3,130 |
| IV | 8 | 40 | 41,292 | 1,670 |
| I'00 | 9 | 39 | 40,517 | 2,301 |
| II | 10 | 41 | 39,607 | 1,941 |
| III | 11 | 38 | 40,443 | 5,967 |
| IV | 12 | 39 | 38,977 | 0,001 |
| **2001** | **13** | | **38,991** | |
| | | | **Suma** | **35,51** |
| | | | $S^*$ | **1,72** |

- Prognoza na okres 13: $0{,}6 \cdot 39 + 0{,}4 \cdot 38{,}977 = 23{,}4 + 15{,}591 = 38{,}991$.
- Błąd ex post: $S^* = \sqrt{35{,}51 / 12} = \sqrt{2{,}959} \approx 1{,}72$ – prognozy mylą się przeciętnie o ok. 1,72 jednostki sprzedaży (przy poziomie ok. 40 to ok. 4,3%, czyli prognoza dopuszczalna wg progu 10% z [W1](#wyklad-01-pojecia)).

> ⚠️ Do sprawdzenia: na slajdzie w wierszu I'99 wynik zapisano jako „39193” – brakuje przecinka (powinno być 39,193). Ponadto do sumy błędów wliczono okres 1, w którym „prognoza” jest średnią obejmującą tę samą obserwację – to nie jest prawdziwa prognoza wygasła, więc ściśle biorąc błąd ex post powinien obejmować okresy 2–12.

#### 4. Liniowy model wygładzania wykładniczego Holta

**Średni poziom zjawiska:**

$$
F_{t-1} = \alpha \cdot Y_{t-1} + (1-\alpha) \cdot (F_{t-2} + S_{t-2})
$$

**Tendencja rozwojowa:**

$$
S_{t-1} = \beta \cdot (F_{t-1} - F_{t-2}) + (1-\beta) \cdot S_{t-2}
$$

**Wartości początkowe:** $F_1 = Y_1$, $S_1 = Y_2 - Y_1$.

**Prognoza:**

$$
Y_t^* = F_{t-1} + S_{t-1} \quad \text{(na jeden okres naprzód)}, \qquad Y_t^* = F_n + (t-n) \cdot S_n, \quad t > n \quad \text{(poza próbą)}
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $F_t$ | wygładzony (średni) poziom zjawiska w okresie $t$ |
| $S_t$ | wygładzona tendencja rozwojowa (przyrost na okres) |
| $\alpha$ | współczynnik wygładzania poziomu, $\alpha \in (0,1)$ |
| $\beta$ | współczynnik wygładzania trendu, $\beta \in (0,1)$ |
| $n$ | ostatni okres z danymi |
| $t - n$ | horyzont prognozy (ile okresów za końcem danych) |

- **Co mówi ten wzór:**
  - Nowy poziom = kompromis między tym, co zaobserwowaliśmy ($Y_{t-1}$), a tym, czego się spodziewaliśmy (poprzedni poziom + trend).
  - Nowy trend = kompromis między ostatnią zmianą poziomu ($F_{t-1} - F_{t-2}$) a dotychczasowym trendem.
  - Prognoza na $h$ okresów naprzód = ostatni poziom + $h$ razy ostatni trend (linia prosta).
- **Przykład liczbowy (slajd, $\alpha = 0{,}8$, $\beta = 0{,}4$):** dane $Y$: 19, 28, 35, 39, 46, 53, 58, 63, 75, 84, 96, 104.
  1. Start: $F_1 = 19$, $S_1 = 28 - 19 = 9$.
  2. $t = 2$: $F_2 = 0{,}8 \cdot 28 + 0{,}2 \cdot (19 + 9) = 22{,}4 + 5{,}6 = 28$; $S_2 = 0{,}4 \cdot (28 - 19) + 0{,}6 \cdot 9 = 3{,}6 + 5{,}4 = 9$. Prognoza na $t = 2$: $F_1 + S_1 = 28$ (trafiona z konstrukcji – nie liczy się do błędu).
  3. $t = 3$: prognoza $Y_3^* = F_2 + S_2 = 37$, błąd $(35 - 37)^2 = 4$. Aktualizacja: $F_3 = 0{,}8 \cdot 35 + 0{,}2 \cdot 37 = 28 + 7{,}4 = 35{,}4$; $S_3 = 0{,}4 \cdot (35{,}4 - 28) + 0{,}6 \cdot 9 = 2{,}96 + 5{,}4 = 8{,}36$.
  4. $t = 4$: $Y_4^* = 35{,}4 + 8{,}36 = 43{,}76$, błąd $(39 - 43{,}76)^2 \approx 22{,}7$. $F_4 = 0{,}8 \cdot 39 + 0{,}2 \cdot 43{,}76 = 39{,}95$; $S_4 = 0{,}4 \cdot (39{,}95 - 35{,}4) + 0{,}6 \cdot 8{,}36 = 6{,}84$.

| $t$ | $Y_t$ | $F_t$ | $S_t$ | $Y_t^* = F_{t-1} + S_{t-1}$ | $(Y_t - Y_t^*)^2$ |
|---|---|---|---|---|---|
| 1 | 19 | 19 | 9 | – | – |
| 2 | 28 | 28 | 9 | 28 | – |
| 3 | 35 | 35,4 | 8,36 | 37 | 4 |
| 4 | 39 | 39,95 | 6,84 | 43,76 | 22,7 |
| 5 | 46 | 46,16 | 6,59 | 46,79 | 0,6 |
| 6 | 53 | 52,95 | 6,67 | 52,75 | 0,1 |
| 7 | 58 | 58,32 | 6,15 | 59,62 | 2,6 |
| 8 | 63 | 63,30 | 5,68 | 64,48 | 2,2 |
| 9 | 75 | 73,79 | 7,61 | 68,97 | 36,3 |
| 10 | 84 | 83,48 | 8,44 | 81,40 | 6,7 |
| 11 | 96 | 95,18 | 9,74 | 91,92 | 16,7 |
| 12 | 104 | 104,19 | 9,45 | 104,93 | 0,9 |
| 13 | | | | **113,63** | |
| | | | | **Suma** | **92,71** |

  5. Prognoza na $t = 13$: $F_{12} + S_{12} = 104{,}19 + 9{,}45 \approx 113{,}6$.
  6. Błąd ex post (10 prognoz, $t = 3, \dots, 12$): $s^* = \sqrt{92{,}71 / 10} \approx 3{,}04$.
- **Kiedy stosować / założenia:** szereg z **trendem (w przybliżeniu liniowym lokalnie)**, bez sezonowości. Parametry $\alpha$, $\beta$ dobiera się zwykle minimalizując RMSE ex post.

> ⚠️ Do sprawdzenia: w tabeli na slajdzie wiersz $t = 13$ zawiera (na zielono) formuły „0,8·104 + 0,2·(95,18 + 9,74)” i „0,4·(104,19 − 95,18) + 0,6·9,74” – to są obliczenia $F_{12}$ i $S_{12}$ (używają $Y_{12} = 104$), a nie $F_{13}$, $S_{13}$ (dla $t = 13$ nie ma jeszcze obserwacji). Slajdy 6 i 7 są identyczne (duplikat).

#### 5. Model Wintersa – wersja addytywna

$$
\begin{aligned}
F_{t-1} &= \alpha\,(Y_{t-1} - C_{t-1-r}) + (1-\alpha)(F_{t-2} + S_{t-2}) \\
S_{t-1} &= \beta\,(F_{t-1} - F_{t-2}) + (1-\beta)\,S_{t-2} \\
C_{t-1} &= \gamma\,(Y_{t-1} - F_{t-1}) + (1-\gamma)\,C_{t-1-r}
\end{aligned}
$$

**Równanie prognozy:**

$$
Y_t^* = F_n + S_n\,(t-n) + C_{t-r}
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $F_t$, $S_t$ | poziom i trend – jak w modelu Holta |
| $C_t$ | wskaźnik (składnik) sezonowy dla okresu $t$ |
| $r$ | długość cyklu sezonowego (liczba sezonów, np. 4 dla kwartałów, 12 dla miesięcy) |
| $C_{t-1-r}$ | składnik sezonowy tego samego sezonu z poprzedniego cyklu |
| $\gamma$ | współczynnik wygładzania sezonowości, $\gamma \in (0,1)$ |

- **Co mówi ten wzór:**
  - Poziom liczymy z danych **oczyszczonych z sezonowości** ($Y - C$), żeby np. wysoka sprzedaż w grudniu nie „podbiła” poziomu na cały rok.
  - Trend – dokładnie jak u Holta.
  - Składnik sezonowy aktualizujemy: nowe odchylenie obserwacji od poziomu ($Y - F$) mieszamy z wartością sprzed cyklu.
  - Prognoza = poziom + trend × horyzont + **składnik sezonowy odpowiedniego sezonu**.
- **Przykład liczbowy (własny, $r = 4$, $\alpha = 0{,}5$, $\beta = 0{,}3$, $\gamma = 0{,}2$):** sprzedaż kwartalna $Y_1, \dots, Y_8$ = 10, 14, 8, 12, 12, 16, 10, 14.
  1. Wartości początkowe (wzory 7 poniżej): średnia 1. cyklu $= 44/4 = 11$, średnia 2. cyklu $= 52/4 = 13$.
     - $C_1 = 10 - 11 = -1$, $C_2 = 14 - 11 = 3$, $C_3 = 8 - 11 = -3$, $C_4 = 12 - 11 = 1$,
     - $F_5 = Y_5 = 12$, $S_5 = 13 - 11 = 2$.
  2. Prognoza na $t = 6$: $Y_6^* = F_5 + S_5 + C_2 = 12 + 2 + 3 = 17$ (rzeczywiście: 16, błąd $-1$).
  3. Aktualizacja po zaobserwowaniu $Y_6 = 16$:
     - $F_6 = 0{,}5 \cdot (16 - 3) + 0{,}5 \cdot (12 + 2) = 6{,}5 + 7 = 13{,}5$,
     - $S_6 = 0{,}3 \cdot (13{,}5 - 12) + 0{,}7 \cdot 2 = 0{,}45 + 1{,}4 = 1{,}85$,
     - $C_6 = 0{,}2 \cdot (16 - 13{,}5) + 0{,}8 \cdot 3 = 0{,}5 + 2{,}4 = 2{,}9$.
  4. Prognoza na $t = 7$: $Y_7^* = F_6 + S_6 + C_3 = 13{,}5 + 1{,}85 - 3 = 12{,}35$ (rzeczywiście: 10).
  
  Interpretacja: wzorzec sezonowy (II kwartał wysoko, III nisko) jest odtwarzany poprawnie, ale prognozy są zawyżone – przyczyną jest zbyt duży startowy trend (patrz ⚠️ przy wzorach 7).
- **Kiedy stosować / założenia:** trend + sezonowość o **stałej amplitudzie** (wahania sezonowe w jednostkach nie zależą od poziomu).

#### 6. Model Wintersa – wersja multiplikatywna

$$
\begin{aligned}
F_{t-1} &= \alpha \cdot \frac{Y_{t-1}}{C_{t-1-r}} + (1-\alpha)(F_{t-2} + S_{t-2}) \\
S_{t-1} &= \beta \cdot (F_{t-1} - F_{t-2}) + (1-\beta) \cdot S_{t-2} \\
C_{t-1} &= \gamma \cdot \frac{Y_{t-1}}{F_{t-1}} + (1-\gamma) \cdot C_{t-1-r}
\end{aligned}
$$

**Równanie prognozy:**

$$
Y_t^* = \left[F_n + S_n\,(t-n)\right] \cdot C_{t-r}
$$

- **Oznaczenia:** jak w wersji addytywnej; tutaj $C_t$ jest **wskaźnikiem** (mnożnikiem) sezonowym, np. $C = 1{,}15$ oznacza sezon o 15% powyżej poziomu, $C = 0{,}9$ – o 10% poniżej.
- **Co mówi ten wzór:** różnice wobec wersji addytywnej: sezonowość usuwamy przez **dzielenie** ($Y/C$), a w prognozie przywracamy przez **mnożenie**. Dzięki temu wahania sezonowe rosną proporcjonalnie do poziomu.
- **Przykład liczbowy (własny):** $F_n = 200$, $S_n = 5$, wskaźnik sezonowy dla prognozowanego kwartału $C_{t-r} = 1{,}2$, horyzont $t - n = 2$: $Y_t^* = (200 + 5 \cdot 2) \cdot 1{,}2 = 210 \cdot 1{,}2 = 252$. W wersji addytywnej z $C = 40$ (te same 20% przy poziomie 200) wyszłoby $210 + 40 = 250$ – różnica rośnie wraz z poziomem.
- **Kiedy stosować / założenia:** trend + sezonowość, której **amplituda rośnie z poziomem** szeregu (typowe dla sprzedaży rosnących firm, ruchu turystycznego). Wymaga dodatnich wartości szeregu.

> *(uzupełnienie spoza wykładu)* W równaniu prognozy $C_{t-r}$ oznacza ostatni dostępny składnik sezonowy dla tego samego sezonu. Przy horyzoncie dłuższym niż jeden cykl ($t - n > r$) $C_{t-r}$ jeszcze nie istnieje – bierze się wtedy $C_{t-2r}$ itd., czyli ostatnio oszacowany wskaźnik tego sezonu.

#### 7. Model Wintersa – wartości początkowe

**Wersja addytywna:**

$$
F_{r+1} = Y_{r+1}, \qquad
S_{r+1} = \frac{1}{r}\sum_{i=r+1}^{2r} Y_i - \frac{1}{r}\sum_{i=1}^{r} Y_i, \qquad
C_j = Y_j - \frac{1}{r}\sum_{i=1}^{r} Y_i \quad \text{dla } j = 1, \dots, r
$$

**Wersja multiplikatywna:**

$$
F_{r+1} = Y_{r+1}, \qquad
S_{r+1} = \frac{1}{r}\sum_{i=r+1}^{2r} Y_i - \frac{1}{r}\sum_{i=1}^{r} Y_i, \qquad
C_j = \frac{Y_j}{\frac{1}{r}\sum_{i=1}^{r} Y_i} \quad \text{dla } j = 1, \dots, r
$$

- **Oznaczenia:** $\frac{1}{r}\sum_{i=1}^{r} Y_i$ – średnia z pierwszego cyklu; $\frac{1}{r}\sum_{i=r+1}^{2r} Y_i$ – średnia z drugiego cyklu.
- **Co mówi ten wzór:**
  - poziom startowy = pierwsza obserwacja drugiego cyklu,
  - trend startowy = różnica średnich z dwóch pierwszych cykli,
  - składniki sezonowe = odchylenia (różnice lub ilorazy) obserwacji z pierwszego cyklu od jego średniej.
- **Przykład liczbowy (dane z przykładu addytywnego):** średnie cykli 11 i 13 → $S_5 = 2$; $C_1, \dots, C_4 = -1;\ 3;\ -3;\ 1$ (suma 0 – tak powinno być w wersji addytywnej). W wersji multiplikatywnej: $C_j = Y_j / 11$: $0{,}909;\ 1{,}273;\ 0{,}727;\ 1{,}091$ (suma 4 = $r$).
- **Kiedy stosować / założenia:** potrzebne są co najmniej **dwa pełne cykle** danych ($2r$ obserwacji).

> ⚠️ Do sprawdzenia:
> 1. Na slajdach pod znakami sum stoi $Y_r$ zamiast $Y_i$ (indeks sumowania to $i$) – literówka; w notatkach zapisano $Y_i$.
> 2. Różnica średnich z dwóch kolejnych cykli to przyrost poziomu na **cały cykl** ($r$ okresów), a $S$ w równaniach oznacza przyrost **na jeden okres**. W wielu podręcznikach trend startowy dzieli się dodatkowo przez $r$: $S_{r+1} = \frac{1}{r^2}\left(\sum_{i=r+1}^{2r} Y_i - \sum_{i=1}^{r} Y_i\right)$. W przykładzie dałoby to $S_5 = 0{,}5$ i prognozę $Y_6^* = 12 + 0{,}5 + 3 = 15{,}5$ (rzeczywiście 16) zamiast 17. Warto ustalić, którą wersję stosować na kolokwium.

### Przykłady praktyczne

**Zadanie 1 – wpływ $\alpha$ na reakcję prognozy**
Sprzedaż przez 3 tygodnie była stała: 100 szt., prognoza też wynosiła 100. W 4. tygodniu sprzedaż skoczyła do 130 szt. i została na tym poziomie. Policz prognozy na tygodnie 5–7 dla $\alpha = 0{,}2$ i $\alpha = 0{,}8$.

| Tydzień | $Y$ | $Y^*$ ($\alpha = 0{,}2$) | $Y^*$ ($\alpha = 0{,}8$) |
|---|---|---|---|
| 4 | 130 | 100 | 100 |
| 5 | 130 | $0{,}2 \cdot 130 + 0{,}8 \cdot 100 = 106$ | $0{,}8 \cdot 130 + 0{,}2 \cdot 100 = 124$ |
| 6 | 130 | $0{,}2 \cdot 130 + 0{,}8 \cdot 106 = 110{,}8$ | $0{,}8 \cdot 130 + 0{,}2 \cdot 124 = 128{,}8$ |
| 7 | 130 | $0{,}2 \cdot 130 + 0{,}8 \cdot 110{,}8 = 114{,}64$ | $0{,}8 \cdot 130 + 0{,}2 \cdot 128{,}8 = 129{,}76$ |

Wniosek: przy $\alpha = 0{,}8$ prognoza dochodzi do nowego poziomu prawie od razu, przy $\alpha = 0{,}2$ – powoli (po 3 tygodniach wciąż brakuje ok. 15 szt.). Za to przy $\alpha = 0{,}2$ jednorazowy, przypadkowy skok mniej „zaburzyłby” prognozy. To jest właśnie ograniczona adaptacyjność.

**Zadanie 2 – prognoza z modelu Holta na kilka okresów (dane ze slajdu)**
Ostatnie wartości: $F_{12} = 104{,}19$, $S_{12} = 9{,}45$, $n = 12$. Wyznacz prognozy na $t = 13, 14, 15$.

1. $Y_{13}^* = F_{12} + 1 \cdot S_{12} = 104{,}19 + 9{,}45 = 113{,}64$.
2. $Y_{14}^* = 104{,}19 + 2 \cdot 9{,}45 = 123{,}09$.
3. $Y_{15}^* = 104{,}19 + 3 \cdot 9{,}45 = 132{,}54$.

Interpretacja: model Holta przedłuża ostatni oszacowany trend liniowo; prognozy rosną o 9,45 na okres. Dla porównania – prosty model Browna dałby płaską prognozę na poziomie ok. 104 dla wszystkich trzech okresów, systematycznie zaniżoną przy wyraźnym trendzie.

### Powiązania

- Wygładzanie wykładnicze uogólnia procedury z [Wykładu 2](#wyklad-02): przy $\alpha \to 1$ prosty model Browna staje się metodą naiwną, a wagi wykładnicze to „płynna” wersja średniej ruchomej ważonej.
- Model Holta to adaptacyjny odpowiednik przedłużania przeciętnego przyrostu bezwzględnego ($\bar c_{bezwzg}$ z W2), a model Wintersa – metod z tendencją i sezonowością z W2.
- Trafność ocenia się miernikami ex post z [Wykładu 1](#wyklad-01-wzory) (na slajdach – $S^*$), a porównanie np. Browna z Holtem można przeprowadzić testem Diebolda–Mariano (slajd o DM w W1 wymienia wprost: naiwna, średnia ruchoma, wygładzanie wykładnicze, Holt).

### Pytania kontrolne

1. Co oznacza, że wygładzanie wykładnicze „spełnia postulat postarzania informacji”? Jak to widać we wzorze?
2. Jak zmienia się zachowanie prognozy przy $\alpha$ bliskim 0, a jak przy bliskim 1?
3. Dlaczego w modelu Holta potrzebne są dwa równania, a w modelu Wintersa trzy?
4. Kiedy wybrać wersję addytywną, a kiedy multiplikatywną modelu Wintersa?
5. W modelu Holta $F_n = 50$, $S_n = 4$. Jaka jest prognoza na 3 okresy naprzód?

<details><summary>Odpowiedzi</summary>

1. Nowsze obserwacje mają większy wpływ na prognozę niż starsze. W rozwiniętym wzorze waga obserwacji sprzed $j+1$ okresów wynosi $\alpha(1-\alpha)^j$ – maleje wykładniczo z wiekiem obserwacji.
2. $\alpha \to 0$: prognoza bardzo gładka, prawie nie reaguje na nowe dane (długa pamięć, wolna adaptacja). $\alpha \to 1$: prognoza prawie równa ostatniej obserwacji (metoda naiwna) – szybka reakcja, ale też na przypadkowy szum.
3. Holt modeluje dwie składowe – poziom i trend; Winters dodaje trzecią – sezonowość. Każda składowa ma własne równanie wygładzania i własny parametr ($\alpha$, $\beta$, $\gamma$).
4. Addytywną – gdy wahania sezonowe mają stałą wielkość w jednostkach niezależnie od poziomu szeregu; multiplikatywną – gdy wahania sezonowe rosną proporcjonalnie do poziomu (stały procent).
5. $Y^* = F_n + 3 \cdot S_n = 50 + 12 = 62$.

</details>

---

## Wykład 4 – Modele regresji i ocena prognoz: błąd ex ante, modele nieliniowe, test Clarka–Westa <a id="wyklad-04"></a>

**Źródło:** `W04_Prognozowanie_modele_i_Clark_West_stud.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje – prognozowanie ekonometryczne (regresja, ocena trafności prognoz) · **Data dodania:** 2026-10-24

### W skrócie

Wykład przechodzi od procedur „mechanicznych” (W2, W3) do **prognozowania ekonometrycznego**, czyli prognoz z modelu regresji, który opisuje zależność zmiennej prognozowanej od zmiennych objaśniających. Ma cztery części: (I) model liniowy, MNK i prognoza punktowa; (II) **błąd ex ante** i **przedział predykcji**, czyli jak dokładna będzie prognoza, zanim poznamy rzeczywistą wartość; (III) **modele nieliniowe** (kwadratowy, logarytmiczny, hiperboliczny, wykładniczy, potęgowy, funkcje Törnqvista) i poprawny powrót z logarytmów do poziomów; (IV) **ocena prognoz poza próbą** i **test Clarka–Westa**, który sprawdza, czy dodatkowa zmienna naprawdę poprawia prognozy. To jest rdzeń praktycznego prognozowania w ekonomii: od budżetu reklamy do sprzedaży, od produkcji do kosztów, od czasu do depozytów bankowych.

> Podstawy potrzebne do tego wykładu (wartość oczekiwana warunkowa, rozkład t, błąd standardowy, testy, logarytmy, elastyczność, macierze) są w [Wprowadzeniu](#wstep).

> ⚠️ Do sprawdzenia: w PDF brakuje slajdu 14 i 62, a dwa slajdy „Dodatek” mają numery spoza kolejności (Czebyszew – 63, umieszczony po slajdzie 26; HAC Neweya–Westa – 61, umieszczony po slajdzie 57). Treść wydaje się kompletna, ale wersja „stud” mogła mieć usunięte slajdy (np. z rozwiązaniami ćwiczeń).

### Kluczowe pojęcia <a id="wyklad-04-pojecia"></a>

#### Zadanie prognostyczne
- **Definicja (ze slajdu):** zanim zbudujemy model, odpowiadamy na cztery pytania:
  1. **Co** prognozujemy: poziom sprzedaży, jej zmianę czy tempo wzrostu?
  2. **Na jaki moment** i z jakim wyprzedzeniem (horyzont $h$)?
  3. **Jakie informacje** znamy w chwili sporządzania prognozy?
  4. **Jak ocenimy błąd** i do jakiej decyzji użyjemy prognozy?
- **Po ludzku:** „prognoza sprzedaży” to za mało. Prognoza sprzedaży lodów w sztukach na lipiec, robiona w kwietniu, na potrzeby zamówienia u dostawcy, oceniana stratą kwadratową – to dobrze postawione zadanie.
- **Uwaga / typowy błąd:** używanie w modelu informacji, której w chwili prognozy jeszcze nie znamy (np. lipcowej temperatury przy prognozie robionej w kwietniu) – model wygląda świetnie na danych historycznych, ale w praktyce nie da się go użyć.

#### Model ekonometryczny
- **Definicja (formalnie):** $Y_i = F\big(f(\boldsymbol\beta, x_{i1}, x_{i2}, \dots), \varepsilon_i\big)$, najczęściej w postaci addytywnej $Y_i = f(\boldsymbol\beta, x_{i1}, x_{i2}, \dots) + \varepsilon_i$, gdzie:
  - $f$ – **systematyczna** część zależności,
  - $\boldsymbol\beta$ – nieznane **parametry**, które szacujemy na danych,
  - $\varepsilon_i$ – **składnik losowy**: wpływ czynników pominiętych i przypadkowych.
- **Po ludzku:** sprzedaż = (część, którą da się wyjaśnić ceną, reklamą, sezonem) + (reszta, której nie przewidzimy: pogoda, humor klientów, przypadek).
- **Przykład z życia:** sprzedaż kawy w kawiarni $= 50 + 3 \cdot (\text{liczba studentów w okolicy, w setkach}) - 10 \cdot (\text{cena w zł}) + \varepsilon$.

#### Funkcja regresji i optymalna prognoza
- **Definicja (ze slajdu):** funkcja regresji opisuje **średnią warunkową** $E(Y \mid X = x)$; model przybliża tę zależność wybraną funkcją. Przy **stracie kwadratowej** optymalną prognozą jest **średnia warunkowa**, przy **stracie bezwzględnej** – **mediana warunkowa**.
- **Po ludzku:** jeśli każda pomyłka kosztuje proporcjonalnie do jej kwadratu, najlepiej celować w średnią. Jeśli koszt rośnie liniowo z pomyłką – w medianę. Dla rozkładów symetrycznych (np. normalnego) to ta sama liczba; różnica pojawia się przy rozkładach skośnych – np. po transformacji logarytmicznej (wzór 17).
- **Przykład z życia:** czas dostawy kuriera ma rozkład skośny (zwykle 1–2 dni, czasem 10). Średnia to 2,5 dnia, mediana 2 dni. Klientowi, którego „boli” każdy dzień spóźnienia tak samo, lepiej podać medianę.

#### Etapy budowy prognozy (ze slajdu)
1. Ustalamy cel, horyzont i zbiór dostępnych informacji.
2. Wybieramy zmienne i postać modelu, następnie estymujemy parametry.
3. Sprawdzamy reszty i stabilność relacji (diagnostyka).
4. Wyznaczamy prognozę, jej niepewność i ocenę poza próbą.

#### Model liniowy w parametrach
- **Definicja (formalnie):** $Y_i = \beta_1 x_{i1} + \beta_2 x_{i2} + \dots + \beta_K x_{iK} + \varepsilon_i$. **Liniowość dotyczy parametrów $\beta$**, a nie zmiennych – zmiennymi mogą być $t$, $t^2$, $\ln X$, $1/X$ czy zmienne zero-jedynkowe sezonowe.
- **Po ludzku:** model jest „liniowy”, jeśli każdy parametr tylko mnoży jakąś (dowolnie przekształconą) zmienną i wyniki się sumują. $Y = \beta_0 + \beta_1 X + \beta_2 X^2$ rysuje parabolę, ale nadal jest liniowy w parametrach – można go oszacować zwykłą MNK.
- **Uwaga / typowy błąd:** $Y = \beta_0 + X^{\beta_1}$ **nie** jest liniowy w parametrach (parametr w wykładniku) – wymaga nieliniowej MNK albo transformacji.

#### Metoda najmniejszych kwadratów (MNK, ang. *ordinary least squares, OLS*)
- **Definicja (ze slajdu):** wybiera oszacowania $b_1, \dots, b_K$ tak, by **suma kwadratów reszt** $SSE = \sum \hat e_t^2$ była najmniejsza. Wartość dopasowana: $\hat y_t = b_1 x_{t1} + \dots + b_K x_{tK}$; reszta: $\hat e_t = y_t - \hat y_t$.
- **Po ludzku:** spośród wszystkich możliwych prostych (płaszczyzn) wybieramy tę, która „najmniej się myli” w sensie kwadratów pomyłek na danych historycznych.
- Wzory i przykład: [wzór 2](#wyklad-04-wzory) i [Zadanie A](#wyklad-04-przyklady). Intuicja: [Wprowadzenie – regresja](#wstep-regresja).

#### Diagnostyka modelu prognostycznego (pytania ze slajdu)
- Czy **znaki parametrów** i przebieg funkcji mają **sens ekonomiczny**? (np. czy wzrost ceny obniża popyt).
- Czy **reszty** zawierają trend, sezonowość lub **autokorelację**? (jeśli tak – model pominął jakąś systematyczną część).
- Czy **rozrzut reszt** jest w przybliżeniu stały? (homoskedastyczność).
- Czy zależność jest **stabilna** i działa także **poza próbą** estymacyjną?
- **Przykład:** model sprzedaży z dodatnim parametrem przy cenie własnej („droższe = lepiej się sprzedaje”) prawdopodobnie pominął jakąś zmienną (np. jakość, markę) – nawet przy wysokim $R^2$ nie należy mu ufać.

#### Prognoza punktowa z regresji i dostępność zmiennych objaśniających
- **Definicja (ze slajdu):** prognoza na $t+h$: $y^* = \hat y_{t+h|t} = \mathbf{x}'_{t+h}\mathbf{b}_t$. Parametry szacujemy **wyłącznie** na informacjach dostępnych do $t$; wartości przyszłych $X$ trzeba **znać, zaplanować lub prognozować**. W modelu z wyrazem wolnym odpowiedni element wektora $\mathbf{x}$ wynosi 1.
- **Rodzaje zmiennych objaśniających wg źródła wartości przyszłej (tabela ze slajdu):**

| Rodzaj X | Przykład | Źródło wartości przyszłej |
|---|---|---|
| znana z góry | trend, kwartał roku | kalendarz |
| decyzyjna | planowany budżet reklamy | przyjęty plan |
| nieznana | dochód, kurs, temperatura | osobna prognoza |
| scenariuszowa | stopa procentowa | wariant założeń |

- **Po ludzku:** model „sprzedaż zależy od temperatury” jest świetny do wyjaśniania przeszłości, ale do prognozy na lipiec potrzebujemy prognozy lipcowej temperatury – a ta ma własny błąd (wzór 9). Ze zmienną scenariuszową dostajemy de facto **symulację** („jeśli stopa wyniesie 5%…”, por. [W1](#wyklad-01-pojecia)).

#### Dopasowanie a prognozowanie
- **Ze slajdu:** $R^2$ opisuje dopasowanie do danych użytych do estymacji. Dodatkowe zmienne mogą **poprawić dopasowanie i pogorszyć prognozy**. Dobry model prognostyczny trzeba porównać z **prostym punktem odniesienia (benchmarkiem)** – np. metodą naiwną z [W2](#wyklad-02).
- **Po ludzku:** student, który wykuł odpowiedzi na pytania z zeszłorocznego egzaminu, ma „100% dopasowania”, ale na nowym egzaminie może wypaść gorzej niż ten, kto zrozumiał zasady. Model z 10 zmiennymi na 15 obserwacjach „wykuwa” przypadkowy szum (**przeuczenie, overfitting**).

#### Niepewność prognozy – cztery źródła (ze slajdu)
1. Przyszła wartość $Y$ zawiera **nowy składnik losowy** (nieusuwalny).
2. Parametry modelu znamy **tylko z oszacowania** (błąd estymacji – maleje z liczbą obserwacji).
3. Przyszłe $X$ również mogą być **nieznane** (błąd prognozy $X$).
4. **Zmiana mechanizmu gospodarczego** (zmiana strukturalna) może zwiększyć błąd ponad ocenę modelową – tego żaden wzór nie uwzględnia.
- **Przykład z życia:** model popytu na paliwo oszacowany na latach 2015–2019 nie przewidział skutków pandemii 2020 r. – to źródło nr 4, niewidoczne w przedziale predykcji.

#### Błąd ex ante a błąd ex post
- **Definicja (ze slajdu):** znak błędu: $e_{t+h} = y_{t+h} - \hat y_{t+h|t}$ (rzeczywistość minus prognoza – zgodnie z konwencją z [W1](#wyklad-01-pojecia)).
  - **Ex post** („po fakcie”): znamy już realizację i obliczamy **konkretny** błąd.
  - **Ex ante** („przed faktem”): przed realizacją szacujemy **skalę możliwego** błędu.
- **Po ludzku:** ex ante = „spodziewam się pomylić o ok. ±0,86 tys. szt.” (powiedziane w grudniu); ex post = „pomyliłem się o 0,4 tys. szt.” (stwierdzone w styczniu).
- **Powiązanie z W1:** w [W1](#wyklad-01-pojecia) błąd przyszłej prognozy szacowaliśmy **przez analogię** z błędami prognoz wygasłych. W W4 poznajemy drugą drogę: **wzór modelowy** $m^*_\tau$, wynikający z założeń modelu regresji.

#### Przedział predykcji a przedział dla średniej
- **Definicja (ze slajdu):** przedział dla **nowej obserwacji** jest szerszy niż przedział dla **średniej**, bo uwzględnia przyszły szok (składnik „1” we wzorze 5).
- **Po ludzku:** średnią sprzedaż wszystkich sklepów sieci przy budżecie reklamy 50 tys. zł znamy dość dokładnie; sprzedaż **jednego konkretnego** sklepu w **jednym** miesiącu – dużo mniej dokładnie.
- **Pytania ze slajdu „Interpretacja przedziału” – z odpowiedziami:**
  - *Czy większa próba usuwa losowość przyszłej obserwacji?* – Nie. Zmniejsza tylko niepewność parametrów; składnik „1” zostaje.
  - *Czy przedział warunkowy obejmuje ryzyko zmiany scenariusza X?* – Nie. Jest liczony **przy przyjętym** $x^*_\tau$.
  - *Czy wąski przedział chroni przed zmianą strukturalną?* – Nie. Zakłada, że mechanizm się nie zmieni.
  - *Czy sam mały błąd ex ante dowodzi trafności poza próbą?* – Nie. To ocena **modelowa**, zależna od założeń; trafność trzeba sprawdzić na prognozach wygasłych poza próbą.

#### Autokorelacja i zmienna wariancja błędów (ze slajdu)
- Autokorelacja reszt może oznaczać **pominiętą dynamikę** modelu (np. brak $y_{t-1}$, trendu, sezonowości).
- Zmienna wariancja (heteroskedastyczność) wymaga oceny wariancji **przyszłego** błędu – np. przy rosnącym poziomie zmiennej przyszłe błędy będą większe niż przeciętne w próbie.
- **Odporne błędy standardowe** parametrów (np. HAC) **nie rozwiązują całego problemu predykcji** – poprawiają testy istotności parametrów, ale nie mówią, jak szeroki ma być przedział dla przyszłej obserwacji.
- Model **dynamiczny** (z opóźnieniami $y$) wymaga wzoru uwzględniającego horyzont i **propagację szoków** (błąd z prognozy na $t+1$ „przenosi się” na $t+2$ itd.).

#### Dopuszczalność prognozy w ujęciu ex ante
- **Ze slajdu:** $V_p = 100 \cdot m^*/|y^*_\tau|$ (wzór 11). **Próg dopuszczalności wynika z kosztów błędnej decyzji**; wskaźnik jest niestabilny, gdy prognoza jest bliska zeru – wtedy bardziej użyteczne są błąd w jednostkach $Y$ i szerokość przedziału.
- **Powiązanie z W1:** to ex-antowy odpowiednik współczynnika $\eta$ z [W1](#wyklad-01-wzory); progi (np. 5% dla krótkoterminowych, 1,5% dla makroprognoz dużych podmiotów) są te same.
- **Przykład:** prognoza zmiany zatrudnienia wynosi +0,1 tys. osób przy $m^* = 0{,}5$ → $V_p = 500\%$. Liczba nic nie mówi – lepiej podać przedział, np. od −0,9 do +1,1 tys.

#### Trzy klasy modeli nieliniowych (ze slajdu)
1. **Nieliniowe względem $X$, ale liniowe w parametrach** – parabola, logarytm, hiperbola → zwykła MNK na przekształconych zmiennych objaśniających.
2. **Liniowe po transformacji $Y$** – modele wykładnicze i potęgowe → MNK dla $\ln Y$.
3. **Nieliniowe w parametrach** – często wymagają **nieliniowej MNK** (np. funkcje Törnqvista).
- **Uwaga ze slajdu:** transformacja wpływa na **założenia dotyczące składnika losowego** – np. w modelu $\ln Y = \alpha + \beta X + u$ składnik losowy działa **multiplikatywnie** na $Y$ ($Y = e^{\alpha + \beta X}\cdot e^u$), więc błędy w poziomach rosną wraz z poziomem.

#### Ocena prognoz poza próbą (out-of-sample)
- **Zasady (ze slajdu):**
  - oddzielamy okres **estymacji** od okresu **oceny**,
  - w każdej dacie używamy **wyłącznie informacji już dostępnych**,
  - modele porównujemy na **tych samych datach** i dla **tego samego horyzontu**,
  - **reszty dopasowania nie zastępują błędów prognoz poza próbą**.
- **Po ludzku:** to dokładnie idea prognoz wygasłych z [W1](#wyklad-01-pojecia) – udajemy, że jesteśmy w przeszłości, i sprawdzamy, jak model by sobie poradził z danymi, których „jeszcze nie widział”.

#### Schematy aktualizacji modelu (tabela ze slajdu)

| Schemat | Próba estymacyjna | Cechy |
|---|---|---|
| stały (*fixed*) | $1, \dots, R$ dla każdej prognozy | brak ponownej estymacji |
| rozszerzający (*expanding / recursive*) | $1, \dots, R$, potem $1, \dots, R+1$ | wykorzystuje całą historię |
| przesuwający (*rolling*) | $1, \dots, R$, potem $2, \dots, R+1$ | stała długość okna |

- **Przykład:** dane miesięczne 2015–2024 (120 obs.), $R = 96$ (do końca 2022). Prognoza na I 2023: wszystkie schematy szacują model na obs. 1–96. Prognoza na II 2023: stały – nadal 1–96; rozszerzający – 1–97; przesuwający – 2–97.
- **Kiedy który *(uzupełnienie spoza wykładu)*:** rozszerzający – gdy mechanizm jest stabilny (więcej danych = dokładniejsze parametry); przesuwający – gdy podejrzewamy zmiany strukturalne (stare dane mogą szkodzić); stały – najtańszy obliczeniowo.

#### Co może oznaczać „istotność prognozy”? (ze slajdu)
To trzy **różne** pytania – nie należy ich mylić:
1. **Istotność współczynnika modelu** – test $t$ lub $F$ **w próbie** (czy $\beta_j \ne 0$).
2. **Obciążenie prognoz** – czy średni błąd (ME) jest równy zero (przykład testu: [Wprowadzenie – testy](#wstep-testy)).
3. **Trafność względna** – czy model **poprawia prognozy** względem benchmarku (test DM z [W1](#wyklad-01-wzory) lub test Clarka–Westa).
- **Przykład:** zmienna może być istotna w próbie (p = 0,01), a mimo to nie poprawiać prognoz poza próbą – np. gdy zależność była przypadkowa lub zanikła.

#### Modele zagnieżdżone (nested models)
- **Definicja (ze slajdu):** model bazowy $M_0$: $y_{t+1} = \alpha + \phi y_t + \varepsilon_{t+1}$; model rozszerzony $M_1$: $y_{t+1} = \alpha + \phi y_t + \gamma x_t + \varepsilon_{t+1}$. $M_0$ otrzymujemy z $M_1$ przez **ograniczenie** $\gamma = 0$. Pytanie: czy informacja $x_t$ poprawia przewidywanie $y_{t+1}$?
- **Po ludzku:** model mniejszy jest „szczególnym przypadkiem” większego. Np. $M_0$: sprzedaż w tym miesiącu zależy od sprzedaży z zeszłego miesiąca; $M_1$: to samo plus wskaźnik nastrojów konsumentów GUS.
- **Przykład modeli niezagnieżdżonych:** $M_A$ ze zmienną „temperatura”, $M_B$ ze zmienną „cena” – żaden nie jest szczególnym przypadkiem drugiego → tu stosuje się DM, nie CW.

#### Test Clarka–Westa (CW) – idea korekty
- **Definicja (ze slajdu):** gdy prawdziwe $\gamma = 0$, większy model estymuje **zbędny parametr**; ta estymacja **dodaje szum** do prognoz. Surowa różnica MSE może przez to **faworyzować model bazowy**. Korekta CW uwzględnia różnicę między prognozami modeli.
- **Po ludzku:** nawet jeśli $x_t$ jest bezwartościowe, oszacowane $\hat\gamma$ nigdy nie wyjdzie dokładnie 0 – model rozszerzony będzie trochę „szarpał” prognozami w losowe strony i dostanie wyższe MSE. Zwykły test DM „karze” więc większy model za sam fakt szacowania dodatkowego parametru i rzadko wykrywa rzeczywistą poprawę (**mała moc**). CW dodaje z powrotem ten oczekiwany „koszt szumu”, żeby porównanie było uczciwe.
- **Wniosek ze slajdu:** istotny CW może wystąpić **także bez niższego surowego MSE** modelu $M_1$. Wniosek dotyczy danej próby, horyzontu i schematu estymacji.

#### Dobór testu i raportowanie (tabela ze slajdu)

| Sytuacja | Podejście |
|---|---|
| modele zagnieżdżone, strata kwadratowa | CW przy spełnieniu jego założeń |
| modele niezagnieżdżone | np. Diebold–Mariano z odpowiednią wariancją |
| jedna prognoza | przedział predykcji, bez testu CW |
| wiele modeli i wariantów | uwaga na wielokrotne testowanie |

- **Wielokrotne testowanie *(wyjaśnienie spoza wykładu)*:** jeśli porównasz z benchmarkiem 20 bezwartościowych modeli na poziomie 5%, to średnio jeden „wyjdzie istotny” przez przypadek.

### Wzory <a id="wyklad-04-wzory"></a>

#### 1. Model ekonometryczny – postać ogólna

$$
Y_i = F\big(f(\boldsymbol\beta, x_{i1}, x_{i2}, \dots), \varepsilon_i\big) = f(\boldsymbol\beta, x_{i1}, x_{i2}, \dots) + \varepsilon_i
$$

- **Oznaczenia:** $Y_i$ – zmienna objaśniana (prognozowana); $x_{ij}$ – $j$-ta zmienna objaśniająca dla obserwacji $i$; $\boldsymbol\beta$ – wektor parametrów; $f$ – część systematyczna; $\varepsilon_i$ – składnik losowy.
- **Co mówi ten wzór:** każda obserwacja to „to, co wyjaśnia model” plus „to, czego nie wyjaśnia”. Druga równość to szczególny (najczęstszy) przypadek, gdy składnik losowy jest **dodawany**.
- **Przykład liczbowy:** $f = 20 + 0{,}8X$, dla $X = 50$ część systematyczna $= 60$; jeśli zaobserwowano $Y = 63$, to „zrealizowany” składnik losowy (reszta) $= 3$.
- **Kiedy stosować / założenia:** zakładamy zwykle $E(\varepsilon_i) = 0$ – wtedy $f$ jest średnią warunkową $E(Y \mid X)$.

#### 2. Model liniowy w parametrach i estymator MNK

$$
Y_i = \beta_1 x_{i1} + \beta_2 x_{i2} + \dots + \beta_K x_{iK} + \varepsilon_i
$$

$$
\hat y_t = b_1 x_{t1} + \dots + b_K x_{tK}, \qquad \hat e_t = y_t - \hat y_t, \qquad SSE = \sum_t \hat e_t^2 \to \min
$$

$$
\mathbf{b} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $K$ | liczba parametrów (u nas też $p$ – „wraz ze stałą”) |
| $b_j$ | oszacowanie MNK parametru $\beta_j$ |
| $\hat y_t$ | wartość dopasowana (teoretyczna) |
| $\hat e_t$ | reszta |
| $SSE$ | suma kwadratów reszt (*sum of squared errors*) |
| $\mathbf{X}$ | macierz obserwacji zmiennych objaśniających ($n \times K$), z kolumną jedynek dla wyrazu wolnego |
| $\mathbf{y}$ | wektor obserwacji zmiennej objaśnianej ($n \times 1$) |

- **Co mówi ten wzór:** MNK wybiera parametry minimalizujące sumę kwadratów reszt; zapis macierzowy daje wynik od razu dla dowolnej liczby zmiennych. Dla jednej zmiennej sprowadza się do $b_1 = \sum(x_i - \bar x)(y_i - \bar y) / \sum(x_i - \bar x)^2$, $b_0 = \bar y - b_1\bar x$ ([Wprowadzenie](#wstep-regresja)).
- **Skąd się bierze *(szkic – uzupełnienie spoza wykładu)*:** $SSE(\mathbf{b}) = (\mathbf{y} - \mathbf{X}\mathbf{b})'(\mathbf{y} - \mathbf{X}\mathbf{b})$. Przyrównujemy pochodną po $\mathbf{b}$ do zera: $-2\mathbf{X}'(\mathbf{y} - \mathbf{X}\mathbf{b}) = \mathbf{0}$ → $\mathbf{X}'\mathbf{X}\,\mathbf{b} = \mathbf{X}'\mathbf{y}$ (tzw. układ równań normalnych) → mnożymy obustronnie przez $(\mathbf{X}'\mathbf{X})^{-1}$.
- **Przykład liczbowy:** pełne obliczenie macierzowe – [Zadanie A](#wyklad-04-przyklady).
- **Kiedy stosować / założenia:** $\mathbf{X}$ musi mieć **pełny rząd kolumnowy** (żadna zmienna nie jest liniową kombinacją innych, obserwacji jest więcej niż parametrów) – inaczej $(\mathbf{X}'\mathbf{X})^{-1}$ nie istnieje.

#### 3. Prognoza punktowa z regresji

$$
y^* = \hat y_{t+h|t} = \mathbf{x}'_{t+h}\,\mathbf{b}_t
$$

- **Oznaczenia:** $\mathbf{x}_{t+h}$ – wektor wartości zmiennych objaśniających przyjętych dla okresu prognozowanego (z jedynką dla wyrazu wolnego); $\mathbf{b}_t$ – oszacowania na danych dostępnych do $t$; $h$ – horyzont.
- **Co mówi ten wzór:** podstawiamy przyszłe (znane, zaplanowane lub prognozowane) wartości $X$ do oszacowanego równania.
- **Przykład liczbowy (slajd 12 + ćwiczenie 1):** trend liniowy produkcji oszacowany na latach 1997–2007 ($n = 11$, $t = 1$ dla 1997): $\hat y_t = 13{,}054 + 1{,}127t$. Rok 2009 to $t = 13$, horyzont $h = 2$:
  $y^*_{13} = 13{,}054 + 1{,}127 \cdot 13 = 13{,}054 + 14{,}651 = 27{,}705$.
  Tu $\mathbf{x}_{13} = (1;\ 13)$, $\mathbf{b} = (13{,}054;\ 1{,}127)$.
- **Kiedy stosować / założenia:** zależność oszacowana w próbie obowiązuje także w okresie prognozy; parametry szacowane tylko na informacji dostępnej do $t$.

#### 4. RMSE ex ante – definicja

$$
\text{RMSE}_{\text{ex ante}} = \sqrt{E\big(e_{t+h}^2 \mid \text{dostępne informacje}\big)}, \qquad e_{t+h} = y_{t+h} - \hat y_{t+h|t}
$$

- **Oznaczenia:** $E(\cdot \mid \cdot)$ – wartość oczekiwana warunkowa; $e_{t+h}$ – (przyszły, nieznany) błąd prognozy.
- **Co mówi ten wzór:** to „przeciętny błąd, jakiego się spodziewamy” – pierwiastek z oczekiwanego kwadratu przyszłego błędu, przy wiedzy dostępnej dziś. Ex post liczymy średnią ze **zrealizowanych** kwadratów błędów ([W1](#wyklad-01-wzory)); ex ante – **oczekiwaną** wartość.
- **Przykład:** w modelu regresji konkretny oszacowany odpowiednik to $m^*_\tau$ (wzór 5).
- **Kiedy stosować:** zawsze przy formułowaniu prognozy autentycznej – prognoza punktowa bez informacji o możliwym błędzie jest niepełna.

> ⚠️ Do sprawdzenia: na slajdzie wewnątrz wartości oczekiwanej stoi $\hat e^2_{t+h}$ (z daszkiem, jak reszta). Chodzi o przyszły błąd prognozy $e_{t+h}$ – daszek to najpewniej skrót notacyjny.

#### 5. Klasyczny wzór błędu predykcji (błąd ex ante w modelu regresji)

$$
m^*_\tau = s\sqrt{1 + \mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau}, \qquad s = \sqrt{\frac{SSE}{n-p}}, \qquad \tau = t + h
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| $m^*_\tau$ | średni błąd predykcji (ex ante) dla okresu $\tau$, w jednostkach $Y$ |
| $s$ | odchylenie standardowe reszt (błąd standardowy regresji) |
| $n$ | liczba obserwacji |
| $p$ | liczba parametrów **wraz ze stałą** |
| $\mathbf{x}^*_\tau$ | wektor wartości zmiennych objaśniających przyjętych dla prognozowanego okresu |
| $(\mathbf{X}'\mathbf{X})^{-1}$ | odwrotność macierzy z danych estymacyjnych |

- **Znaczenie składników (ze slajdu 19):**
  - **„1”** – losowość **przyszłej obserwacji** (nowy składnik losowy) → nie znika przy dużym $n$,
  - $\mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau$ – niepewność **oszacowanych parametrów** → maleje, gdy $n$ rośnie.
- **Skąd się bierze *(szkic – uzupełnienie spoza wykładu)*:** $e_\tau = y_\tau - \mathbf{x}^{*\prime}_\tau\mathbf{b} = \varepsilon_\tau - \mathbf{x}^{*\prime}_\tau(\mathbf{b} - \boldsymbol\beta)$. Przyszły szok $\varepsilon_\tau$ jest niezależny od $\mathbf{b}$ (oszacowanego na przeszłości), więc wariancje się sumują: $\text{Var}(e_\tau) = \sigma^2 + \mathbf{x}^{*\prime}_\tau\,\text{Var}(\mathbf{b})\,\mathbf{x}^*_\tau = \sigma^2\big[1 + \mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau\big]$, bo w MNK $\text{Var}(\mathbf{b}) = \sigma^2(\mathbf{X}'\mathbf{X})^{-1}$. Nieznane $\sigma$ zastępujemy przez $s$.
- **Co mówi ten wzór:** błąd prognozy jest **zawsze większy niż $s$** (bo dochodzi niepewność parametrów) i rośnie, gdy $\mathbf{x}^*_\tau$ oddala się od „typowych” wartości z próby.
- **Przykład liczbowy:** [Zadanie A](#wyklad-04-przyklady) (macierzowo) oraz wzór 7 (jedna zmienna).
- **Kiedy stosować / założenia:** dotyczy **nowej obserwacji** przy **znanym** $\mathbf{x}^*_\tau$ i **klasycznych założeniach** (składniki losowe niezależne, o stałej wariancji; model poprawnie wyspecyfikowany; mechanizm stabilny).

#### 6. Błąd prognozy średniej

$$
\overline{m^*_\tau} = s\sqrt{\mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau}
$$

- **Oznaczenia:** jak we wzorze 5; $\overline{m^*_\tau}$ – błąd oszacowania **średniej** $E(Y \mid \mathbf{x}^*_\tau)$, a nie pojedynczej obserwacji.
- **Co mówi ten wzór:** to wzór 5 bez składnika „1” – tylko niepewność parametrów. Dlatego **przedział dla nowej obserwacji jest szerszy niż przedział dla średniej**.
- **Przykład liczbowy (slajd 22):** dla trendu $\overline{m^*_{13}} = 0{,}696\sqrt{1/11 + 49/110} = 0{,}696\sqrt{0{,}5364} = 0{,}696 \cdot 0{,}7324 \approx 0{,}5097$, wobec $m^*_{13} = 0{,}8627$ dla pojedynczej obserwacji.
- **Kiedy stosować:** gdy interesuje nas przeciętna wartość (np. średnia sprzedaż wszystkich sklepów o danej charakterystyce), a nie konkretna realizacja.

#### 7. Błąd predykcji w modelu z jedną zmienną objaśniającą

$$
m^*_\tau = s\sqrt{1 + \frac{1}{n} + \frac{(x^*_\tau - \bar x)^2}{S_x}}, \qquad S_x = \sum_{i=1}^{n}(x_i - \bar x)^2
$$

- **Oznaczenia:** $x^*_\tau$ – wartość zmiennej objaśniającej w okresie prognozy; $\bar x$ – jej średnia w próbie; $S_x$ – suma kwadratów odchyleń $x$ od średniej.
- **Co mówi ten wzór:** to wzór 5 rozpisany dla $Y = \beta_0 + \beta_1 X$. Trzy składniki: losowość nowej obserwacji (1), niepewność poziomu ($1/n$), niepewność nachylenia (ostatni ułamek). **Niepewność parametrów jest najmniejsza przy $x^*_\tau = \bar x$**, a prognozowanie daleko od obserwowanych wartości $X$ zwiększa niepewność.
- **Przykład liczbowy (slajd 22 – trend):** $n = 11$, $p = 2$, $s = 0{,}696$, $\tau = 13$; dla $t = 1, \dots, 11$: $\bar t = 6$, $\sum(t - \bar t)^2 = 110$.
  1. $(x^*_\tau - \bar x)^2 = (13 - 6)^2 = 49$.
  2. Pod pierwiastkiem: $1 + \frac{1}{11} + \frac{49}{110} = 1 + 0{,}0909 + 0{,}4455 = 1{,}5364$.
  3. $m^*_{13} = 0{,}696 \cdot \sqrt{1{,}5364} = 0{,}696 \cdot 1{,}2395 \approx 0{,}8627$.
  
  Interpretacja: prognoza produkcji na 2009 r. (27,705) obarczona jest przeciętnym błędem ok. 0,86 jednostki. Dla porównania prognoza na $t = 6$ (środek próby) miałaby $m^* = 0{,}696\sqrt{1 + 1/11} \approx 0{,}727$, a na $t = 17$: $0{,}696\sqrt{1 + 1/11 + 121/110} \approx 1{,}030$.
- **Kiedy stosować / założenia:** jak we wzorze 5. Skąd $\sum(t - \bar t)^2 = 110$: odchylenia $-5, \dots, 5$, suma kwadratów $= 2(1 + 4 + 9 + 16 + 25) = 110$.

#### 8. Przedział predykcji

$$
y^*_\tau \pm t_{1-\alpha/2,\ n-p} \cdot m^*_\tau
$$

- **Oznaczenia:** $1 - \alpha$ – poziom ufności (dla 95%: $\alpha = 0{,}05$); $t_{1-\alpha/2,\,n-p}$ – kwantyl rozkładu t-Studenta z $n - p$ stopniami swobody ([Wprowadzenie](#wstep-rozklady)).
- **Co mówi ten wzór:** z prawdopodobieństwem $1 - \alpha$ przyszła wartość znajdzie się w tym przedziale (przy spełnionych założeniach). Kwantyl t (a nie 1,96) **uwzględnia estymację wariancji na skończonej próbie**.
- **Przykład liczbowy (ćwiczenie 2):** prognoza $27{,}705$, $m^* = 0{,}8627$, $t_{0{,}975;\,9} = 2{,}2622$.
  1. Połowa szerokości: $2{,}2622 \cdot 0{,}8627 \approx 1{,}952$.
  2. Dolna granica: $27{,}705 - 1{,}952 = 25{,}753$; górna: $27{,}705 + 1{,}952 = 29{,}657$.
  
  Interpretacja: z prawdopodobieństwem ok. 95% produkcja w 2009 r. wyniesie od 25,75 do 29,66 jednostki (jeśli trend nadal obowiązuje).
- **Wykres ze slajdu 25 (słownie):** oś pozioma – indeks czasu $t = 1, \dots, 17$; oś pionowa – produkcja. Środkowa linia to prosta trendu, nad i pod nią granice przedziału 95%. Granice są najbliżej siebie w środku okresu estymacji ($t \approx 6$) i **rozchodzą się** poza próbą ($t = 12, \dots, 17$) – im dalej ekstrapolujemy, tym przedział szerszy. Wzór zakłada, że trend nadal obowiązuje.
- **Kiedy stosować / założenia:** dokładność przedziału wymaga **normalnych, niezależnych błędów o stałej wariancji**. Przedział jest **warunkowy** względem przyjętego $x^*_\tau$.

#### 9. Nieznane przyszłe X – dodatkowa wariancja

$$
\text{dodatkowa wariancja} \approx \beta_1^2 \cdot \text{Var}(X_\tau - X^*_\tau)
$$

- **Oznaczenia:** $X_\tau$ – przyszła (losowa) wartość zmiennej objaśniającej; $X^*_\tau$ – jej prognoza; $X_\tau - X^*_\tau$ – błąd prognozy $X$; $\beta_1$ – wpływ $X$ na $Y$.
- **Co mówi ten wzór:** jeśli $X$ prognozujemy, to błąd prognozy $X$ „przenosi się” na $Y$ – pomnożony przez $\beta_1$ (stąd $\beta_1^2$ przy wariancji, por. własność $\text{Var}(bX) = b^2\text{Var}(X)$ we [Wprowadzeniu](#wstep-losowe)).
- **Przykład liczbowy (własny):** model sprzedaży $\hat y = 20 + 0{,}8X$, gdzie $X$ to dochód w regionie. Błąd predykcji przy znanym $X$: $m^* = 2{,}2$. Dochód prognozujemy z błędem o odchyleniu standardowym 5.
  1. Dodatkowa wariancja: $0{,}8^2 \cdot 5^2 = 0{,}64 \cdot 25 = 16$.
  2. Łączna wariancja: $2{,}2^2 + 16 = 4{,}84 + 16 = 20{,}84$.
  3. Łączny błąd: $\sqrt{20{,}84} \approx 4{,}57$ – ponad dwa razy więcej niż przy znanym $X$.
- **Kiedy stosować / założenia:** „w prostym przypadku” – gdy błąd prognozy $X$ jest niezależny od pozostałych błędów. Przy zależności błędów potrzebne są również **składniki kowariancji**.

#### 10. Przedział bez założenia normalności (nierówność Czebyszewa) – dodatek

$$
P\!\left(|e| < \frac{\sigma_e}{\sqrt{\alpha}}\right) \ge 1 - \alpha
$$

- **Oznaczenia:** $e$ – nieobciążony błąd prognozy o znanej wariancji $\sigma_e^2$; $\alpha$ – dopuszczalne prawdopodobieństwo wyjścia poza przedział.
- **Co mówi ten wzór:** **niezależnie od kształtu rozkładu** błąd przekroczy $\sigma_e/\sqrt\alpha$ z prawdopodobieństwem co najwyżej $\alpha$. Cena za brak założeń – przedział jest dużo szerszy.
- **Przykład liczbowy:** dla 95%: mnożnik $1/\sqrt{0{,}05} \approx 4{,}472$ (zamiast 1,96 lub 2,262). Dla trendu: $27{,}705 \pm 4{,}472 \cdot 0{,}8627 = 27{,}705 \pm 3{,}858$ → $[23{,}85;\ 31{,}56]$, prawie dwa razy szerszy niż przedział z wzoru 8.
- **Kiedy stosować / założenia:** gdy nie wierzymy w normalność błędów. Zastąpienie $\sigma_e$ oceną $m^*$ **wymaga ostrożności** i nie daje automatycznie dokładnej gwarancji.

#### 11. Względny błąd ex ante – ocena dopuszczalności

$$
V_p = 100 \cdot \frac{m^*_\tau}{|y^*_\tau|}\ [\%]
$$

- **Oznaczenia:** $V_p$ – względny błąd predykcji [%]; $m^*_\tau$ – błąd ex ante; $y^*_\tau$ – prognoza punktowa.
- **Co mówi ten wzór:** jaki procent prognozy stanowi jej oczekiwany błąd. Porównujemy z progiem dopuszczalności (por. tabela w [W1](#wyklad-01-pojecia)).
- **Przykład liczbowy (ćwiczenie 2):** $V_p = 100 \cdot 0{,}8627 / 27{,}705 \approx 3{,}11\%$.
  - Próg 5% (np. prognozy krótkoterminowe): $3{,}11\% < 5\%$ → **dopuszczalna**.
  - Próg 1,5% (makroprognozy dla dużych podmiotów): $3{,}11\% > 1{,}5\%$ → **niedopuszczalna**.
- **Kiedy stosować / założenia:** próg wynika z **kosztów błędnej decyzji**. Wskaźnik jest niestabilny, gdy prognoza jest bliska zeru – wtedy lepiej podać błąd w jednostkach $Y$ i szerokość przedziału.

#### 12. Model kwadratowy

$$
Y = \beta_0 + \beta_1 X + \beta_2 X^2 + \varepsilon, \qquad
\frac{\partial E(Y \mid X)}{\partial X} = \beta_1 + 2\beta_2 X, \qquad
X_z = -\frac{\beta_1}{2\beta_2}\ \ (\beta_2 \ne 0)
$$

- **Oznaczenia:** $\partial E(Y \mid X)/\partial X$ – **efekt krańcowy** (o ile zmieni się średnie $Y$ przy wzroście $X$ o jednostkę); $X_z$ – **punkt zwrotny** (maksimum, gdy $\beta_2 < 0$; minimum, gdy $\beta_2 > 0$).
- **Co mówi ten wzór:** efekt $X$ na $Y$ nie jest stały – zmienia się liniowo z $X$. W MNK używamy trzech kolumn: $1$, $X$ oraz $X^2$.
- **Przykład liczbowy (własny):** plon pszenicy (dt/ha) w zależności od nawożenia (dziesiątki kg/ha): $\hat Y = 10 + 4X - 0{,}2X^2$.
  1. Efekt krańcowy przy $X = 5$: $4 + 2 \cdot (-0{,}2) \cdot 5 = 4 - 2 = 2$ dt/ha na każde dodatkowe 10 kg.
  2. Punkt zwrotny: $X_z = -4 / (2 \cdot (-0{,}2)) = 10$; maksymalny plon $= 10 + 40 - 20 = 30$ dt/ha.
  3. Przy $X = 12$: $\hat Y = 10 + 48 - 28{,}8 = 29{,}2$ – nawożenie ponad punkt zwrotny obniża plon.
- **Kiedy stosować / założenia:** zależności z nasyceniem lub optimum (prawo malejących przychodów, krzywa kosztów w kształcie U). Pułapka: poza zakresem danych parabola może dać absurdalne prognozy (np. ujemny plon przy $X = 25$).

#### 13. Model logarytmiczny

$$
Y = \beta_0 + \beta_1 \ln X + \varepsilon, \qquad X > 0
$$

- **Oznaczenia:** $\ln X$ – logarytm naturalny zmiennej objaśniającej.
- **Co mówi ten wzór:** wzrost $X$ o **1%** zmienia średnią $Y$ o około $\beta_1/100$ **jednostki**. Efekt każdego kolejnego tysiąca złotych jest coraz mniejszy – liczy się zmiana **procentowa** $X$.
- **Przykład liczbowy (własny):** wydatki na żywność (zł/mies.) a dochód $X$ (zł/mies.): $\hat Y = -600 + 200\ln X$.
  1. Dochód 4000 zł: $\hat Y = -600 + 200 \cdot 8{,}294 \approx 1059$ zł.
  2. Wzrost dochodu o 1% → wydatki rosną o ok. $200/100 = 2$ zł (dokładnie $200 \cdot \ln 1{,}01 \approx 1{,}99$ zł).
  3. Wzrost dochodu o 10% → o $200 \cdot \ln 1{,}1 \approx 19{,}1$ zł (nie 20 – przybliżenie „1% → $\beta_1/100$” działa dla małych zmian).
- **Kiedy stosować / założenia:** zależności z malejącym efektem krańcowym, ale bez górnej granicy (wydatki a dochód, sprzedaż a reklama). Wymaga $X > 0$.

#### 14. Model hiperboliczny

$$
Y = \beta_0 + \frac{\beta_1}{X} + \varepsilon, \qquad X > 0
$$

- **Oznaczenia:** $1/X$ – przekształcona zmienna objaśniająca (do MNK wstawiamy kolumnę $Z = 1/X$).
- **Co mówi ten wzór:** gdy $X$ rośnie bez ograniczeń, systematyczna część $Y$ zbliża się do **asymptoty** $\beta_0$. Przy $\beta_1 > 0$ krzywa maleje coraz wolniej.
- **Przykład liczbowy (slajdy 34–35, ćwiczenie 3):** koszt jednostkowy KJ (tys. zł) a produkcja PR (tys. szt.), 15 obserwacji, PR od 100 do 152:
  $\widehat{KJ} = 42{,}7567 + 2268{,}9649/PR$, $R^2 = 0{,}9694$, $s = 0{,}4871$ tys. zł.
  1. $PR = 120$: $2268{,}9649/120 = 18{,}9080$ → $\widehat{KJ} = 61{,}665$ tys. zł.
  2. $PR = 160$: $2268{,}9649/160 = 14{,}1810$ → $\widehat{KJ} = 56{,}938$ tys. zł (slajd: ok. 56,94).
  3. Zmiana: $56{,}938 - 61{,}665 = -4{,}727$ tys. zł – wzrost produkcji o 40 tys. szt. obniża koszt jednostkowy o ok. 4,7 tys. zł.
  4. $PR = 160$ **nie należy** do próby (100–152) → to **ekstrapolacja**; błąd ex ante będzie większy niż w środku próby (wzór 7).
  5. Do wzoru błędu ex ante podstawiamy **przekształconą** zmienną: $z^*_\tau = 1/160 = 0{,}00625$, a $\bar z$ i $S_z$ liczymy z wartości $1/PR_i$ – bo to $Z = 1/PR$ jest zmienną w liniowym modelu.
  
  **Wykres ze slajdu 35 (słownie):** oś pozioma – produkcja PR od 100 do 160 tys. szt.; oś pionowa – koszt jednostkowy (52–68 tys. zł). Krzywa opada od ok. 65,4 (PR = 100) do ok. 56,9 (PR = 160) i spłaszcza się – spadek kosztu jest coraz wolniejszy.
  
  Interpretacja ekonomiczna: 42,7567 to **asymptotyczny poziom kosztu** (≈ koszt zmienny na jednostkę), a 2268,9649 odpowiada kosztom stałym rozkładanym na produkcję – klasyczne **korzyści skali** ([Wprowadzenie](#wstep-ekonomia)).
- **Kiedy stosować / założenia:** zależności z asymptotą (koszty jednostkowe, popyt na dobra podstawowe). $X > 0$.

#### 15. Model wykładniczy

$$
Y = \exp(\alpha + \beta X + u) \quad \Longrightarrow \quad \ln Y = \alpha + \beta X + u
$$

$$
\text{zmiana poziomu systematycznego } Y \text{ przy } \Delta X = 1: \quad \big[\exp(\beta) - 1\big]\cdot 100\% \ \approx\ \beta \cdot 100\%
$$

- **Oznaczenia:** $u$ – składnik losowy (w skali logarytmów); $\beta$ – parametr nachylenia w skali logarytmów.
- **Co mówi ten wzór:** wzrost $X$ o 1 jednostkę zmienia $Y$ o **stały procent**. Gdy $X = t$ (czas), $\exp(\beta) - 1$ to **stałe tempo wzrostu** na okres. W MNK zmienną objaśnianą jest $\ln Y$.
- **Przykład liczbowy (slajd 39 – depozyty):** dane kwartalne I kw. 2004 – III kw. 2006 ($n = 11$): $\widehat{\ln DEP_t} = 4{,}670916 + 0{,}110694\,t$, $R^2 = 0{,}9892$ (w skali log.), $s_u = 0{,}04052$.
  - Dokładne kwartalne tempo wzrostu: $\exp(0{,}110694) - 1 = 0{,}1171$, czyli **11,71%**.
  - Przybliżenie: $\beta \cdot 100\% = 11{,}07\%$ – przy tak dużym $\beta$ różnica jest już widoczna.
- **Kiedy stosować / założenia:** $Y > 0$; zjawiska o stałym tempie wzrostu (depozyty, PKB nominalny, liczba użytkowników). Przybliżenie $\beta \cdot 100\%$ jest dobre tylko dla małych $\beta$ (do ok. 0,05). $R^2$ w skali logarytmicznej nie jest porównywalny z $R^2$ modelu dla poziomów.

#### 16. Model potęgowy

$$
Y = A \cdot X_1^{\beta_1} \cdot X_2^{\beta_2} \cdot \exp(u) \quad \Longrightarrow \quad \ln Y = \ln A + \beta_1 \ln X_1 + \beta_2 \ln X_2 + u, \qquad Y, X_1, X_2 > 0
$$

$$
\text{wzrost } X_j \text{ o } 1\%: \quad \text{dokładnie } 100\big[(1{,}01)^{\beta_j} - 1\big]\%, \qquad \text{w przybliżeniu } \beta_j\%
$$

- **Oznaczenia:** $A$ – stała skali; $\beta_j$ – **elastyczność** systematycznej części $Y$ względem $X_j$ ([Wprowadzenie](#wstep-ekonomia)).
- **Co mówi ten wzór:** po zlogarytmowaniu obu stron model staje się liniowy (MNK dla $\ln Y$ na $\ln X_j$). Parametry mówią, o ile **procent** zmieni się $Y$ przy wzroście $X_j$ o 1%, ceteris paribus.
- **Przykład liczbowy (własny):** popyt na kawę: $Y = A \cdot \text{dochód}^{0{,}6} \cdot \text{cena}^{-1{,}2}$.
  1. Dochód +1%: dokładnie $100(1{,}01^{0{,}6} - 1) \approx 0{,}599\%$ ≈ 0,6% – przybliżenie świetne.
  2. Dochód +10%: dokładnie $100(1{,}1^{0{,}6} - 1) \approx 5{,}89\%$ (przybliżenie: 6%).
  3. Cena +10%: dokładnie $100(1{,}1^{-1{,}2} - 1) \approx -10{,}8\%$ (przybliżenie: −12%). Popyt cenowo elastyczny ($|{-1{,}2}| > 1$), dobro podstawowe względem dochodu ($0 < 0{,}6 < 1$).
- **Kiedy stosować / założenia:** wszystkie zmienne dodatnie; stałe elastyczności (funkcje popytu, funkcja produkcji Cobba–Douglasa).

#### 17. Powrót z logarytmów do poziomów: mediana, średnia, przedział

$$
\ln Y_0 \sim N(\mu, v) \quad \Longrightarrow \quad \text{mediana } Y_0 = \exp(\mu), \qquad \text{średnia } Y_0 = \exp\!\left(\mu + \frac{v}{2}\right)
$$

$$
\text{przedział predykcji dla } Y: \quad \Big[\exp\big(\hat\mu - t \cdot m^*_{\log}\big);\ \exp\big(\hat\mu + t \cdot m^*_{\log}\big)\Big], \qquad v = \big(m^*_{\log}\big)^2
$$

- **Oznaczenia:** $\mu$ ($\hat\mu$) – prognoza $\ln Y$; $v$ – wariancja prognostyczna w skali logarytmów; $m^*_{\log}$ – błąd ex ante w skali logarytmów; $t$ – kwantyl.
- **Co mówi ten wzór:** **$\exp(\text{prognoza } \ln Y)$ nie jest automatycznie prognozą średniej $Y$** – to mediana. Rozkład $Y$ jest prawoskośny, więc średnia jest wyższa od mediany o czynnik $\exp(v/2)$. Przedział liczymy w logarytmach i transformujemy **granice** – wynikowy przedział jest **niesymetryczny** wokół mediany.
- **Przykład liczbowy (slajd 41 – depozyty na IV kw. 2006):**
  1. $t_0 = 12$: $\hat\mu = 4{,}670916 + 0{,}110694 \cdot 12 = 5{,}99924$.
  2. Mediana: $\exp(5{,}99924) = 403{,}12$ mln zł.
  3. $m^*_{\log} = 0{,}04826$, $v = 0{,}04826^2 = 0{,}002329$; średnia: $\exp(5{,}99924 + 0{,}001165) \approx 403{,}59$ mln zł.
  4. Przedział 95% ($t_{0{,}975;9} = 2{,}2622$): $2{,}2622 \cdot 0{,}04826 = 0{,}10917$ → $[\exp(5{,}89007);\ \exp(6{,}10841)] = [361{,}43;\ 449{,}62]$ mln zł.
  
  Interpretacja: odległość mediany od dolnej granicy: 41,69 mln zł, od górnej: 46,50 mln zł – przedział jest asymetryczny. Przy małym $v$ różnica średnia–mediana jest niewielka (0,47 mln zł).
- **Kiedy stosować / założenia:** zawsze, gdy model szacowano dla $\ln Y$, a prognoza ma być dla $Y$. Wariancja $v$ musi odpowiadać przyjętemu rozkładowi prognostycznemu (dla nowej obserwacji – $m^*$ z „jedynką”, nie samo $s_u$).

#### 18. Błąd po transformacji – metoda delta

$$
V = g(Y), \quad Y = q(V), \quad q = g^{-1}: \qquad
\big(m^*_Y\big)^2 \approx \frac{\big(m^*_V\big)^2}{\big(g'(y^*)\big)^2} = \big(q'(v^*)\big)^2 \cdot \big(m^*_V\big)^2, \qquad y^* = q(v^*)
$$

$$
\text{dla logarytmów } (g = \ln,\ g'(y) = 1/y): \qquad m^*_Y \approx \frac{m^*_V}{|g'(y^*)|} = \frac{m^*_V}{1/y^*} = y^* m^*_V = e^{v^*} m^*_V
$$

- **Oznaczenia:** $g$ – transformacja (np. $\ln$); $q$ – transformacja odwrotna (np. $\exp$); $V$ – zmienna przekształcona, na której szacujemy model; $m^*_V$ – błąd ex ante w skali $V$; $m^*_Y$ – przybliżony błąd w skali $Y$; $g'$, $q'$ – pochodne.
- **Co mówi ten wzór:** lokalnie (blisko prognozy) krzywą $q$ zastępujemy styczną; błąd w skali $Y$ to błąd w skali $V$ pomnożony przez nachylenie $q$. Dla logarytmów: **błąd w poziomach ≈ prognoza × błąd w logarytmach** (błąd w logarytmach działa jak błąd **względny**).
- **Przykład liczbowy (depozyty):** $m^*_Y \approx 403{,}12 \cdot 0{,}04826 \approx 19{,}45$ mln zł. Przedział „delta”: $403{,}12 \pm 2{,}2622 \cdot 19{,}45 = [359{,}1;\ 447{,}1]$ – bliski dokładnemu $[361{,}43;\ 449{,}62]$, bo niepewność jest mała.
- **Kiedy stosować / założenia:** przy **małej** niepewności. Przy dużej niepewności lepiej **transformować cały przedział** (wzór 17) lub **symulować** (ćwiczenie 4 pokazuje, dlaczego).

> ⚠️ Do sprawdzenia: na slajdzie 43 w pierwszym wzorze przy $(m^*_Y)^2$ i $(m^*_V)^2$ pojawia się indeks $t$, a w drugim go nie ma – to ta sama wielkość dla prognozowanego okresu; w notatkach indeks pominięto.

#### 19. Funkcje Törnqvista i ich linearyzacje

$$
\text{I: } Y = \frac{aX}{b + X},\ X \ge 0; \qquad
\text{II: } Y = \frac{a(X - c)}{b + X},\ X > c; \qquad
\text{III: } Y = \frac{aX(X - c)}{b + X},\ X > c
$$

**Pomocnicze modele liniowe (slajd 45):**

| Typ | Zmienne pomocnicze | Parametry pomocnicze | Model liniowy |
|---|---|---|---|
| I | $V = 1/Y$, $Z = 1/X$ | $b_0 = 1/a$, $b_1 = b/a$ | $V = b_0 + b_1 Z$ |
| II | $Z_1 = 1/X$, $Z_2 = Y/X$ | $b_0 = a$, $b_1 = -ac$, $b_2 = -b$ | $Y = b_0 + b_1 Z_1 + b_2 Z_2$ |
| III | $Z_1 = Y/X$, $Z_2 = X$ | $b_0 = -ac$, $b_1 = -b$, $b_2 = a$ | $Y = b_0 + b_1 Z_1 + b_2 Z_2$ |

- **Oznaczenia:** $Y$ – popyt (wydatki) na dane dobro; $X$ – dochód; $a, b, c > 0$ – parametry; $c$ – próg dochodu, poniżej którego popyt jest zerowy (II, III).
- **Co mówi ten wzór:** **przy $a, b, c > 0$ modele II i III przyjmują zerowy popyt dla $X \le c$**. Interpretacja ekonomiczna *(uzupełnienie spoza wykładu)*: I – **dobra podstawowe** (popyt rośnie od zera i nasyca się na poziomie $a$); II – **dobra wyższego rzędu** (pojawiają się od dochodu $c$, nasycenie na poziomie $a$); III – **dobra luksusowe** (pojawiają się od $c$ i rosną bez ograniczeń).
- **Wyprowadzenie linearyzacji (krok po kroku):**
  - **I:** odwracamy obie strony: $\frac{1}{Y} = \frac{b + X}{aX} = \frac{1}{a} + \frac{b}{a}\cdot\frac{1}{X}$ → $V = b_0 + b_1 Z$.
  - **II:** mnożymy przez $(b + X)$: $Yb + YX = aX - ac$; dzielimy przez $X$: $b\frac{Y}{X} + Y = a - ac\frac{1}{X}$; przenosimy: $Y = a - ac\cdot\frac{1}{X} - b\cdot\frac{Y}{X}$.
  - **III:** mnożymy przez $(b + X)$: $Yb + YX = aX^2 - acX$; dzielimy przez $X$: $b\frac{Y}{X} + Y = aX - ac$; przenosimy: $Y = -ac - b\cdot\frac{Y}{X} + aX$.
  
  *(wyprowadzenie – uzupełnienie spoza wykładu; na slajdzie podano wynik)*
- **Przykład liczbowy (własny, typ I):** $a = 500$ zł, $b = 2000$ zł. Dochód 2000 zł → $Y = 500 \cdot 2000/4000 = 250$ zł; dochód 6000 zł → $Y = 500 \cdot 6000/8000 = 375$ zł; przy bardzo dużym dochodzie $Y \to 500$ zł (nasycenie). W drugą stronę: jeśli z modelu pomocniczego $V = b_0 + b_1 Z$ wyszło $b_0 = 0{,}002$, $b_1 = 4$, to odzyskujemy $a = 1/b_0 = 500$ i $b = b_1 \cdot a = 2000$.
- **Kiedy stosować / założenia:** analiza popytu konsumpcyjnego w zależności od dochodu. Uwaga: w II i III zmienna $Y$ pojawia się po prawej stronie (w $Z = Y/X$) → **endogeniczność** (wzór 20).

#### 20. Nieliniowa MNK (NMNK)

$$
Y = m(X; \boldsymbol\theta) + \varepsilon, \qquad \hat{\boldsymbol\theta} = \arg\min_{\boldsymbol\theta} \sum_i \big[y_i - m(x_i; \boldsymbol\theta)\big]^2
$$

- **Oznaczenia:** $m(X; \boldsymbol\theta)$ – nieliniowa funkcja regresji (np. Törnqvista); $\boldsymbol\theta$ – parametry (np. $a, b, c$); $\arg\min$ – „ta wartość, dla której wyrażenie jest najmniejsze”.
- **Co mówi ten wzór:** ta sama idea co MNK (minimalizacja sumy kwadratów reszt), ale bezpośrednio na oryginalnej, nieliniowej funkcji. Nie ma wzoru zamkniętego – rozwiązanie szuka się numerycznie (np. Solver w Excelu) *(uzupełnienie spoza wykładu)*.
- **Dlaczego nie zawsze linearyzacja:** przekształcenia z $Y/X$ po prawej stronie mogą powodować **endogeniczność** (zmienna objaśniająca skorelowana ze składnikiem losowym → obciążone oszacowania). Linearyzacja minimalizuje też błędy w **innej skali** (np. $1/Y$), a nie w skali $Y$.
- **Kiedy stosować:** modele nieliniowe w parametrach. **Jakość prognoz porównujemy na tej samej skali $Y$ i poza próbą** – niezależnie od tego, w jakiej skali model był szacowany.

#### 21. Miary trafności ex post (tabela ze slajdu)

$$
ME = \frac{1}{P}\sum e_t, \qquad MAE = \frac{1}{P}\sum |e_t|, \qquad MSE = \frac{1}{P}\sum e_t^2, \qquad RMSE = \sqrt{MSE}
$$

| Miara | Wzór | Interpretacja |
|---|---|---|
| ME (*mean error*) | średnia($e_t$) | **kierunek** przeciętnego błędu (obciążenie) |
| MAE | średnia($\lvert e_t\rvert$) | przeciętny błąd bezwzględny |
| MSE | średnia($e_t^2$) | strata kwadratowa |
| RMSE | $\sqrt{MSE}$ | błąd w jednostkach $Y$ |

- **Oznaczenia:** $e_t = y_t - \hat y_t$ – błędy prognoz poza próbą; $P$ – liczba ocenianych prognoz.
- **Co mówi ten wzór:** MAE, MSE, RMSE – jak w [W1](#wyklad-01-wzory). **Nowa jest ME:** błędy dodatnie i ujemne się znoszą, więc ME nie mierzy dokładności, tylko **systematyczne** przesunięcie: $ME > 0$ – prognozy przeciętnie za niskie, $ME < 0$ – za wysokie.
- **Przykład liczbowy:** błędy $2;\ -1;\ 3;\ -2$: $ME = 2/4 = 0{,}5$ (lekko za niskie prognozy), $MAE = 8/4 = 2$, $MSE = 18/4 = 4{,}5$, $RMSE \approx 2{,}12$.
- **Kiedy stosować:** ME – do wykrywania obciążenia (por. $I_1^2$ w dekompozycji Theila, [W1](#wyklad-01-wzory)); pozostałe – do porównywania dokładności.

#### 22. Test Clarka–Westa – skorygowana różnica strat i statystyka

$$
e_{0t} = y_t - \hat y_{0t}, \qquad e_{1t} = y_t - \hat y_{1t}
$$

$$
d_t = e_{0t}^2 - e_{1t}^2 + (\hat y_{0t} - \hat y_{1t})^2
$$

$$
H_0: \text{dodatkowe parametry nie wnoszą informacji prognostycznej}, \qquad H_1: \text{model rozszerzony wnosi informację}
$$

$$
CW = \frac{\bar d}{SE(\bar d)}, \qquad \text{odrzucamy } H_0 \text{ gdy } CW > 1{,}645 \ (\alpha = 5\%), \qquad p \approx 1 - \Phi(CW)
$$

- **Oznaczenia:**

| Symbol | Znaczenie |
|---|---|
| indeks 0 | model **bazowy** (mniejszy) – zawsze indeks 0 |
| indeks 1 | model **rozszerzony** (większy) |
| $e_{0t}^2 - e_{1t}^2$ | **surowa** różnica strat kwadratowych (dodatnia → $M_1$ lepszy w okresie $t$) |
| $(\hat y_{0t} - \hat y_{1t})^2$ | **korekta CW** – kwadrat różnicy prognoz obu modeli (zawsze $\ge 0$) |
| $\bar d$ | średnia skorygowana różnica strat |
| $\Phi$ | dystrybuanta $N(0,1)$ |

- **Co mówi ten wzór:** **dodatnia średnia $\bar d$ przemawia na rzecz modelu rozszerzonego**. Korekta zawsze podnosi $d_t$, kompensując „karę za szum” z estymacji zbędnego parametru. Test jest **prawostronny** (jednostronny), bo pytamy tylko, czy $M_1$ jest **lepszy**.
- **Skąd korekta *(uzupełnienie spoza wykładu)*:** $e_{1t} = e_{0t} - (\hat y_{1t} - \hat y_{0t})$. Podnosząc do kwadratu: $e_{0t}^2 - e_{1t}^2 = 2e_{0t}(\hat y_{1t} - \hat y_{0t}) - (\hat y_{1t} - \hat y_{0t})^2$. Przy $H_0$ ($\gamma = 0$) błąd modelu bazowego jest nieprzewidywalny, więc pierwszy składnik ma średnią 0, a drugi jest **zawsze ujemny** – stąd surowa różnica MSE ma przy $H_0$ średnią **ujemną** (faworyzuje $M_0$). Dodanie $(\hat y_{0t} - \hat y_{1t})^2$ daje $d_t = 2e_{0t}(\hat y_{1t} - \hat y_{0t})$ o średniej 0 przy $H_0$.
- **Przykład liczbowy (ćwiczenie 5):** $y = 104$, $\hat y_0 = 100$, $\hat y_1 = 103$.
  1. Błędy: $e_0 = 104 - 100 = 4$, $e_1 = 104 - 103 = 1$.
  2. Surowa różnica strat: $4^2 - 1^2 = 16 - 1 = 15$.
  3. Korekta: $(100 - 103)^2 = 9$.
  4. Skorygowana różnica: $d = 15 + 9 = 24$ (kontrola: $2 \cdot 4 \cdot (103 - 100) = 24$ ✓).
  5. Czy z jednej obserwacji można wykonać test? **Nie** – z jednej obserwacji nie oszacujemy $SE(\bar d)$ (potrzebny rozrzut $d_t$); test wymaga wielu ($P$) prognoz poza próbą. Dla jednej prognozy właściwe jest podanie przedziału predykcji (tabela „Dobór testu”).
- **Kiedy stosować / założenia:** modele **zagnieżdżone**, strata **kwadratowa**, prognozy poza próbą. Dla modeli niezagnieżdżonych – test DM.

#### 23. Błąd standardowy w teście CW: zwykły i HAC (Newey–West)

$$
\text{bez autokorelacji: } SE(\bar d) \approx \frac{s_d}{\sqrt P}
$$

$$
v_t = d_t - \bar d, \qquad \hat\gamma_j = \frac{1}{P}\sum_{t=j+1}^{P} v_t v_{t-j}, \qquad
\hat\Omega = \hat\gamma_0 + 2\sum_{j=1}^{L}\left[1 - \frac{j}{L+1}\right]\hat\gamma_j, \qquad
SE_{HAC}(\bar d) = \sqrt{\hat\Omega / P}
$$

- **Oznaczenia:** $P$ – liczba prognoz ocenianych poza próbą; $s_d$ – odchylenie standardowe $d_t$; $v_t$ – odchylenia od średniej; $\hat\gamma_j$ – autokowariancja rzędu $j$; $L$ – maksymalne opóźnienie (w przykładzie ze slajdu $L = 3$); $1 - j/(L+1)$ – wagi Bartletta.
- **Co mówi ten wzór:** gdy $d_t$ są autokorelowane, zwykły SE jest za mały (test „widzi” istotność tam, gdzie jej nie ma). HAC uwzględnia **heteroskedastyczność i autokorelację**. Dla $h > 1$ **nakładanie się horyzontów** jest ważnym źródłem zależności. To ten sam estymator co w teście DM ([W1, wzór 12](#wyklad-01-wzory)) – tylko $q$ nazywa się tu $L$.
- **Przykład liczbowy:** dla $L = 3$ wagi wynoszą $0{,}75;\ 0{,}5;\ 0{,}25$ (obliczenie $\hat\Omega$ – patrz przykład w [W1](#wyklad-01-wzory)).
- **Kiedy stosować / założenia:** **dobór $L$ wpływa na wynik** – warto sprawdzić odporność wniosku na kilka wartości $L$.

**Przykład ze slajdów – eksperyment prognostyczny CW:**
- Dane symulowane: $y_{t+1} = 0{,}5 + 0{,}55y_t + 0{,}45x_t + \varepsilon_{t+1}$, gdzie $x_t$ i $\varepsilon_{t+1}$ generowane niezależnie z $N(0,1)$ – czyli $x_t$ **naprawdę** pomaga ($\gamma = 0{,}45 \ne 0$).
- Początkowo 120 obserwacji, następnie 60 prognoz $h = 1$; przed każdą prognozą $M_0$ i $M_1$ są ponownie szacowane na **rozszerzanej** próbie (schemat rozszerzający).
- Wyniki:

| Wielkość | Wartość |
|---|---|
| MSE modelu bazowego | 1,0598 |
| MSE modelu rozszerzonego | 0,6035 |
| średnia skorygowana $\bar d$ | 0,7902 |
| $SE_{HAC}(\bar d)$, $L = 3$ | 0,1771 |
| CW / p jednostronne | 4,4611 / 0,0000041 |

- Odczytanie krok po kroku:
  1. Surowa różnica MSE: $1{,}0598 - 0{,}6035 = 0{,}4563$; średnia korekta: $0{,}7902 - 0{,}4563 = 0{,}3339$.
  2. $CW = 0{,}7902 / 0{,}1771 \approx 4{,}46$ (różnica w 4. miejscu wynika z zaokrągleń w tabeli).
  3. $4{,}46 > 1{,}645$, $p = 1 - \Phi(4{,}46) \approx 0{,}000004 < 0{,}05$ → **odrzucamy $H_0$** na poziomie 5%.
- **Interpretacja (ze slajdu):** w symulacji $x_t$ wnosi informację prognostyczną ponad $y_t$. Niższe MSE pokazuje **wielkość** poprawy w badanym okresie, a CW – jej **istotność**. Wniosek dotyczy danej próby, horyzontu i schematu estymacji.

### Przykłady praktyczne <a id="wyklad-04-przyklady"></a>

**Zadanie A – od danych do przedziału predykcji (MNK macierzowo)** *(przykład własny)*
Wydatki na reklamę $x$ (tys. zł) i sprzedaż $y$ (tys. szt.) w 5 miesiącach:

| $i$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $x_i$ | 1 | 2 | 3 | 4 | 5 |
| $y_i$ | 3 | 5 | 6 | 8 | 8 |

Wyznacz model, prognozę dla planowanego budżetu $x^* = 7$ i 95% przedział predykcji.

1. **Sumy:** $n = 5$, $\sum x = 15$, $\sum x^2 = 55$, $\sum y = 30$, $\sum xy = 3 + 10 + 18 + 32 + 40 = 103$.
2. **Macierze:** $\mathbf{X}'\mathbf{X} = \begin{pmatrix} 5 & 15 \\ 15 & 55 \end{pmatrix}$, $\mathbf{X}'\mathbf{y} = \begin{pmatrix} 30 \\ 103 \end{pmatrix}$.
3. **Odwrotność:** wyznacznik $5 \cdot 55 - 15 \cdot 15 = 50$ → $(\mathbf{X}'\mathbf{X})^{-1} = \frac{1}{50}\begin{pmatrix} 55 & -15 \\ -15 & 5 \end{pmatrix}$.
4. **Parametry:** $\mathbf{b} = \frac{1}{50}\begin{pmatrix} 55 \cdot 30 - 15 \cdot 103 \\ -15 \cdot 30 + 5 \cdot 103 \end{pmatrix} = \frac{1}{50}\begin{pmatrix} 105 \\ 65 \end{pmatrix} = \begin{pmatrix} 2{,}1 \\ 1{,}3 \end{pmatrix}$ → $\hat y = 2{,}1 + 1{,}3x$.
5. **Reszty:** wartości dopasowane $3{,}4;\ 4{,}7;\ 6{,}0;\ 7{,}3;\ 8{,}6$; reszty $-0{,}4;\ 0{,}3;\ 0;\ 0{,}7;\ -0{,}6$; $SSE = 0{,}16 + 0{,}09 + 0 + 0{,}49 + 0{,}36 = 1{,}10$.
6. **Błąd standardowy regresji:** $s = \sqrt{1{,}10/(5-2)} = \sqrt{0{,}3667} \approx 0{,}6055$; $R^2 = 1 - 1{,}10/18 \approx 0{,}939$.
7. **Prognoza:** $y^* = 2{,}1 + 1{,}3 \cdot 7 = 11{,}2$ tys. szt.
8. **Forma kwadratowa:** $\mathbf{x}^{*\prime}(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^* = \frac{1}{50}(55 - 2 \cdot 15 \cdot 7 + 5 \cdot 49) = \frac{90}{50} = 1{,}8$ (kontrola wzorem 7: $\frac15 + \frac{(7-3)^2}{10} = 0{,}2 + 1{,}6 = 1{,}8$ ✓).
9. **Błąd ex ante:** $m^* = 0{,}6055\sqrt{1 + 1{,}8} = 0{,}6055 \cdot 1{,}6733 \approx 1{,}013$; błąd prognozy średniej: $0{,}6055\sqrt{1{,}8} \approx 0{,}812$.
10. **Przedział 95%:** $df = 3$, $t_{0{,}975;3} = 3{,}182$ → $11{,}2 \pm 3{,}182 \cdot 1{,}013 = 11{,}2 \pm 3{,}22$ → $[7{,}98;\ 14{,}42]$ tys. szt.
11. **Dopuszczalność:** $V_p = 100 \cdot 1{,}013/11{,}2 \approx 9{,}0\%$ – dopuszczalna jako prognoza badawcza (< 10%), ale nie jako krótkoterminowa (< 5%).

Wniosek: $x^* = 7$ leży poza zakresem danych (1–5) – przedział jest szeroki głównie przez ekstrapolację i małą liczbę stopni swobody. Dla $x^* = 3$ (średnia) byłoby $m^* = 0{,}6055\sqrt{1{,}2} \approx 0{,}663$.

**Zadanie B – ćwiczenie 1 ze slajdów: prognoza a scenariusze**
Model sprzedaży $\hat y = 20 + 0{,}8X$.
1. Dla $X = 50$: $\hat y = 20 + 40 = 60$.
2. Scenariusze: $X = 45$ → $56$; $X = 55$ → $64$. Rozstęp scenariuszy: od 56 do 64.
3. **Czy to jest 95% przedział predykcji? Nie.** Rozstęp pokazuje tylko wrażliwość prognozy na **założenie o $X$** (to symulacja – „co jeśli”). Przedział predykcji uwzględnia składnik losowy i niepewność parametrów (wzory 5, 8) przy **danym** $X$ – każdy z trzech scenariuszy ma swój własny przedział.

**Zadanie C – ćwiczenie 4 ze slajdów: transformacja przedziału**
Prognoza $\ln Y = 4$, błąd ex ante w logarytmach $0{,}2$, normalne przybliżenie, kwantyl 1,96.
1. Mediana: $e^4 \approx 54{,}60$.
2. Średnia: $e^{4 + 0{,}2^2/2} = e^{4{,}02} \approx 55{,}70$.
3. Przedział: $1{,}96 \cdot 0{,}2 = 0{,}392$ → $[e^{3{,}608};\ e^{4{,}392}] \approx [36{,}89;\ 80{,}80]$.
4. Odległości od mediany: do dolnej granicy $54{,}60 - 36{,}89 = 17{,}71$, do górnej $80{,}80 - 54{,}60 = 26{,}20$ – **przedział jest wyraźnie asymetryczny** (rozkład $Y$ prawoskośny).
5. Dla porównania metoda delta: $m^*_Y \approx 54{,}60 \cdot 0{,}2 = 10{,}92$ → symetryczny przedział $[33{,}20;\ 76{,}00]$ – przy tak dużej niepewności wyraźnie gorszy (zaniża górną granicę). Dlatego przy dużej niepewności transformujemy cały przedział.

**Zadanie D – CW kontra DM na małej próbie** *(przykład własny)*
Cztery prognozy poza próbą modelu bazowego $M_0$ i rozszerzonego $M_1$:

| $t$ | $y_t$ | $\hat y_{0t}$ | $\hat y_{1t}$ | $e_0$ | $e_1$ | $e_0^2 - e_1^2$ | korekta | $d_t$ (CW) |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 9 | 9,5 | 1 | 0,5 | 0,75 | 0,25 | 1,0 |
| 2 | 12 | 10 | 11 | 2 | 1 | 3,00 | 1,00 | 4,0 |
| 3 | 11 | 11 | 12 | 0 | −1 | −1,00 | 1,00 | 0,0 |
| 4 | 9 | 10 | 9,5 | −1 | −0,5 | 0,75 | 0,25 | 1,0 |

1. **CW:** $\bar d = 6/4 = 1{,}5$; odchylenia $-0{,}5;\ 2{,}5;\ -1{,}5;\ -0{,}5$, suma kwadratów $= 9$, $s_d = \sqrt{9/3} \approx 1{,}732$; $SE = 1{,}732/\sqrt4 = 0{,}866$; $CW = 1{,}5/0{,}866 \approx 1{,}73 > 1{,}645$ → odrzucamy $H_0$ (p ≈ 0,042).
2. **DM na surowych stratach** (dwustronny, [W1](#wyklad-01-wzory)): $\bar d = 3{,}5/4 = 0{,}875$; $s_d \approx 1{,}639$; $SE \approx 0{,}820$; $DM \approx 1{,}07 < 1{,}96$ → brak istotności.

Wniosek: ta sama przewaga $M_1$ jest istotna w CW, a nieistotna w DM – CW ma większą moc dla modeli zagnieżdżonych (korekta + test jednostronny). Uwaga: przy $P = 4$ przybliżenie normalne jest bardzo słabe; przykład ma tylko pokazać mechanikę.

### Powiązania

- **[W1](#wyklad-01):** błąd ex post, prognozy wygasłe i progi dopuszczalności ($\eta$) → w W4 ich ex-antowy odpowiednik ($m^*_\tau$, $V_p$) i ocena poza próbą; test Diebolda–Mariano → w W4 test Clarka–Westa dla modeli zagnieżdżonych; ten sam estymator HAC Neweya–Westa.
- **[W2](#wyklad-02) i [W3](#wyklad-03):** metody naiwne, średnie i wygładzanie wykładnicze to naturalne **benchmarki** dla modeli regresji („dobry model trzeba porównać z prostym punktem odniesienia”). Model trendu liniowego $\hat y = b_0 + b_1 t$ to „ekonometryczna” wersja przedłużania przeciętnego przyrostu z W2, a model wykładniczy dla $\ln Y$ – przeciętnego tempa zmian z W2.
- **[Wprowadzenie](#wstep):** wartość oczekiwana warunkowa, rozkład t, testy jednostronne, logarytmy, elastyczność, macierze.
- **Ekonomia:** hiperbola kosztów jednostkowych (korzyści skali), funkcje Törnqvista (krzywe Engla), model potęgowy (elastyczności, funkcja Cobba–Douglasa).

### Pytania kontrolne

1. Dlaczego przedział predykcji dla nowej obserwacji jest szerszy niż przedział dla średniej? Który składnik wzoru za to odpowiada i czy znika przy $n \to \infty$?
2. Model trendu oszacowano na $t = 1, \dots, 20$. Dla której prognozy błąd ex ante będzie mniejszy: na $t = 21$ czy na $t = 25$? Dlaczego?
3. Oszacowano $\ln Y = 2 + 0{,}03t$. O ile procent rośnie $Y$ z okresu na okres (dokładnie i w przybliżeniu)?
4. Dlaczego $\exp(\text{prognoza } \ln Y)$ nie jest prognozą średniej $Y$? Którą miarę położenia daje?
5. W modelu potęgowym $\beta_1 = -0{,}5$ przy cenie. Jak to zinterpretować?
6. Model rozszerzony ma wyższe surowe MSE niż bazowy, ale test CW odrzuca $H_0$. Czy to sprzeczność?
7. Masz dwa modele: jeden z temperaturą, drugi z ceną. Którym testem porównasz ich trafność?

<details><summary>Odpowiedzi</summary>

1. Bo oprócz niepewności oszacowanych parametrów uwzględnia losowość samej przyszłej obserwacji – składnik „1” pod pierwiastkiem we wzorze na $m^*_\tau$. Ten składnik **nie znika** przy $n \to \infty$ (znika tylko część związana z parametrami).
2. Na $t = 21$, bo leży bliżej średniej $\bar t = 10{,}5$: składnik $(t^* - \bar t)^2/S_t$ jest mniejszy. Im dalej ekstrapolujemy, tym większa niepewność parametrów (zwłaszcza nachylenia).
3. Dokładnie: $(e^{0{,}03} - 1) \cdot 100\% \approx 3{,}05\%$; w przybliżeniu: $0{,}03 \cdot 100\% = 3\%$.
4. Bo funkcja wykładnicza jest nieliniowa i rozkład $Y$ jest prawoskośny. $\exp(\hat\mu)$ daje **medianę**; średnia to $\exp(\hat\mu + v/2)$, gdzie $v$ to wariancja prognostyczna w logarytmach.
5. $-0{,}5$ to elastyczność cenowa: wzrost ceny o 1% obniża (systematyczną część) $Y$ o ok. 0,5%, ceteris paribus – popyt nieelastyczny.
6. Nie. Surowe MSE modelu rozszerzonego jest „obciążone” szumem z estymacji dodatkowego parametru; korekta CW to kompensuje. Istotny CW może wystąpić także bez niższego surowego MSE modelu $M_1$.
7. To modele **niezagnieżdżone** (żaden nie jest szczególnym przypadkiem drugiego) → test Diebolda–Mariano z odpowiednią wariancją, nie CW.

</details>

---

## Wykład 5 – Szacowanie zjawisk sezonowych: wskaźniki sezonowości, zmienne zero-jedynkowe, harmoniki <a id="wyklad-05"></a>

**Źródło:** `W05_sezonowosc.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje – modelowanie sezonowości (szeregi czasowe, ekonometria) – dr Przemysław Garsztka, UEP · **Data dodania:** 2026-12-05

### W skrócie

Wiele zjawisk gospodarczych powtarza się w stałym rytmie: sprzedaż lodów rośnie latem, sprzedaż w handlu w grudniu, zużycie gazu zimą. Wykład pokazuje, jak taki **wzorzec sezonowy** opisać liczbowo i wykorzystać w prognozie. Najpierw rozróżnia się sezonowość **addytywną** (odchylenia od trendu w jednostkach zmiennej) i **multiplikatywną** (odchylenia procentowe). Potem omówione są trzy sposoby pomiaru: (1) **statystyczne wskaźniki sezonowości** (surowe i oczyszczone), (2) **model regresji ze zmiennymi zero-jedynkowymi** dla sezonów, (3) **model harmoniczny** – sinusoida lub suma sinusoid i cosinusoid (analiza harmoniczna, transformacja Fouriera). Każda z metod daje prognozę „trend + efekt sezonu”.

> To rozwinięcie wątku z [W3](#wyklad-03) (model Wintersa – sezonowość w wygładzaniu wykładniczym) i [W4](#wyklad-04) (regresja, MNK, prognoza z modelu).

### Kluczowe pojęcia <a id="wyklad-05-pojecia"></a>

#### Oznaczenia używane na wykładzie
- $j$ – numer sezonu (przy danych miesięcznych $j = 1, 2, \dots, 12$; kwartalnych $j = 1, \dots, 4$),
- $N$ – liczba sezonów w cyklu, czyli **długość okresu sezonowości** (np. $N = 12$ dla miesięcy),
- $t$ – moment czasu; każdemu $t$ odpowiada pewien sezon w pewnym cyklu (np. $t = 14$ przy danych miesięcznych to luty drugiego roku),
- $Y(t)$ – modelowane zjawisko,
- $S(t)$ – **składnik systematyczny** (najczęściej trend),
- $C(t)$ – **składnik sezonowy (cykliczny)** – cykliczna funkcja czasu.

> ⚠️ Do sprawdzenia: na tym wykładzie $S$ oznacza trend, a $C$ – sezonowość. W [W3](#wyklad-03) (model Wintersa) litera $S$ oznaczała przyrost trendu. Nie mylić oznaczeń między wykładami. Na slajdzie 13 dodatkowo w wersji sekwencyjnej model składnika sezonowego oznaczono literą $S$ – to niekonsekwencja na slajdzie.

#### Sezonowość addytywna (additive seasonality)
- **Definicja (formalnie):** $Y(t) = S(t) + C(t)$, czyli $C(t) = Y(t) - S(t)$ – **bezwzględne** odchylenie od trendu. Brak efektu sezonowego oznacza $C(t) = 0$. Sezonowość jest addytywna, gdy w danym sezonie odchylenia od składnika systematycznego są we wszystkich cyklach mniej więcej **takie same (w jednostkach)**.
- **Po ludzku:** „latem sprzedajemy o 200 sztuk więcej niż wynikałoby z trendu” – i to 200 sztuk jest podobne co roku, niezależnie od tego, czy firma jest mała, czy już urosła.
- **Wykres (slajd 5):** szereg waha się wokół łagodnie rosnącej linii trendu, a **amplituda wahań jest stała** – piki i dołki mają podobną wysokość na początku i na końcu próby.
- **Przykład z życia:** liczba sprzedanych biletów do aquaparku – w lipcu zawsze ok. 3000 więcej niż przeciętnie, choć ogólna frekwencja rośnie powoli.

#### Sezonowość multiplikatywna (multiplicative seasonality)
- **Definicja (formalnie):** $Y(t) = S(t) \cdot C(t)$, $C > 0$, czyli $C(t) = Y(t)/S(t)$ – **względne** odchylenie od trendu. Brak efektu sezonowego oznacza $C(t) = 1$. Sezonowość jest multiplikatywna, gdy w danym sezonie **względne** odchylenia od trendu są we wszystkich cyklach mniej więcej równe.
- **Po ludzku:** „w grudniu sprzedajemy o 30% więcej niż wynikałoby z trendu” – gdy firma rośnie, rosną też wahania w sztukach.
- **Wykres (slajd 5):** szereg rośnie wyraźnie, a **wahania rozszerzają się wraz z poziomem** (efekt „lejka”).
- **Przykład z życia:** obroty sklepu internetowego w listopadzie (Black Friday) – zawsze ok. 1,4 × poziomu trendu; przy 10× większej firmie różnica w złotówkach jest też ok. 10× większa.
- **Uwaga / typowy błąd:** wyboru typu nie robi się „na oko po wartościach $C$”, tylko patrząc, czy **stałe są różnice**, czy **stałe są ilorazy**. Przy szeregu bez trendu oba modele dają prawie to samo.

#### Składnik systematyczny
- **Definicja:** część zjawiska niezwiązana z sezonem. Najczęściej jest to **trend** (funkcja czasu), ale może to być też **model symptomatyczny** lub **przyczynowo-skutkowy** – np. sprzedaż jako funkcja dochodu ludności (patrz przykład ze zmiennymi zero-jedynkowymi).
- **Po ludzku:** to „linia bazowa”, od której mierzymy, czy sezon jest „lepszy” czy „gorszy”.

#### Statystyczne wskaźniki sezonowości – surowe i oczyszczone
- **Definicja (formalnie):** po wyznaczeniu trendu (metodą analityczną, np. KMNK, lub średnią ruchomą) liczy się rozbieżności: **reszty** $E = Y - S$ (addytywnie) lub **ilorazy** $W = Y/S$ (multiplikatywnie). **Surowy wskaźnik sezonowości** dla sezonu $j$ to średnia rozbieżności ze wszystkich momentów należących do tego sezonu. **Oczyszczony wskaźnik** (końcowy) to surowy po korekcie tak, by spełniony był postulat normalizacji.
- **Postulat normalizacji:** w modelu addytywnym **suma efektów sezonowych w cyklu = 0**; w multiplikatywnym **suma wskaźników w cyklu = $N$** (czyli ich średnia = 1).
- **Po ludzku:** efekty sezonowe mają tylko „przesuwać” wartości między sezonami, a nie zmieniać średniego poziomu w roku – ten należy do trendu. Jeśli surowe wskaźniki się „nie bilansują”, odejmujemy (dzielimy przez) ich średnią.
- **Przykład z życia:** sklep ma surowe efekty kwartalne $-8{,}3; +12{,}3; -5{,}7; -1{,}3$ (suma $-3$). Gdyby ich nie oczyścić, prognoza na cały rok byłaby systematycznie zaniżona o 3 jednostki.

#### Model ze zmiennymi zero-jedynkowymi (dummy variables)
- **Definicja (formalnie):** każdemu sezonowi $j$ przypisuje się zmienną $Z_j$, równą 1 w momentach należących do sezonu $j$ i 0 w pozostałych. Model składnika sezonowego jest funkcją tych zmiennych, a **efekt sezonowy mierzy parametr** przy $Z_j$.
- **Po ludzku:** zamiast liczyć średnie ręcznie, „pytamy regresję”, o ile w danym kwartale wartość jest wyższa/niższa – każdy kwartał dostaje swój „przełącznik”.
- **Przykład z życia:** sprzedaż kwartalna sklepu modelowana jako funkcja dochodu ludności + przełącznik „I kwartał”, „II kwartał” itd.
- **Uwaga / typowy błąd – pułapka zmiennych zero-jedynkowych (dummy variable trap):** nie można jednocześnie wstawić **wszystkich** $Z_1, \dots, Z_N$ i **wyrazu wolnego**, bo $Z_1 + Z_2 + \dots + Z_N = 1$ = kolumna wyrazu wolnego → doskonała współliniowość, $(\mathbf X'\mathbf X)^{-1}$ nie istnieje ([W4](#wyklad-04-wzory)). Trzeba usunąć **jedną** z tych wielkości: albo wyraz wolny, albo jedną zmienną $Z_j$. Nazwa „dummy variable trap” – *(uzupełnienie spoza wykładu)*.
- **Uwaga 2:** parametr danego sezonu szacowany jest głównie z obserwacji **tego** sezonu – potrzeba więc odpowiednio dużo pełnych cykli. Wszystkie parametry (sezonowe i systematyczne) powinny być istotne.

#### Estymacja integralna a sekwencyjna
- **Integralna:** jedna regresja KMNK – zmienne objaśniające $X$ i $Z_1, \dots, Z_N$ razem.
- **Sekwencyjna:** (1) wyznacz trend $f(t)$, (2) policz reszty $E = Y - f(t)$, (3) do reszt dopasuj model sezonowy $b_1 Z_1 + \dots + b_N Z_N$.
- **Po ludzku:** integralnie „wszystko naraz”, sekwencyjnie „najpierw trend, potem sezon z tego, co zostało”. Przy sekwencyjnej parametry $b_j$ to po prostu średnie reszt w sezonach, czyli dokładnie surowe wskaźniki addytywne *(uzupełnienie spoza wykładu – wynika z MNK dla regresji na samych zmiennych 0-1)*.

#### Harmonika (harmonic)
- **Definicja (formalnie):** sinusoidalna funkcja czasu $H(t) = A(t)\sin\left(\frac{2\pi t}{N} + \beta\right)$, gdzie $A(t)$ – amplituda, $\beta$ – przesunięcie fazowe (w radianach), $N$ – długość cyklu.
- **Po ludzku:** sezonowość opisana „falą”: jedna fala na cykl, wysoka na $A$ w górę i w dół, przesunięta tak, żeby szczyt wypadał w odpowiednim miesiącu.
- **Przykład z życia:** temperatura w ciągu roku lub zapotrzebowanie na ogrzewanie – płynnie rośnie i maleje, szczyt w styczniu, dołek w lipcu.
- **Zaleta:** zamiast $N - 1$ parametrów sezonowych (np. 11 przy miesiącach) wystarczą **2** ($A$ i $\beta$, czyli $p$ i $q$). Wada: wymusza symetryczny, „gładki” kształt – jeśli sezonowość ma ostry pik (np. grudzień w handlu), jedna harmonika nie wystarczy.

#### Złożenie wielu harmonik, transformacja Fouriera
- **Definicja:** dowolny szereg czasowy można przedstawić jako sumę sinusoid i/lub cosinusoid o różnych okresach, amplitudach i przesunięciach – **transformacja sinusowa, cosinusowa lub Fouriera** (dyskretna).
- **Po ludzku:** skomplikowany kształt sezonowości to „akord” złożony z kilku prostych fal: jedna fala roczna, druga półroczna, trzecia kwartalna itd. Każda wnosi część zmienności.
- **Przykład z życia:** ruch na stronie internetowej: fala tygodniowa (weekend), na nią nałożona fala dobowa.

### Wzory <a id="wyklad-05-wzory"></a>

#### 1. Dekompozycja addytywna i multiplikatywna

$$
\text{addytywnie: } Y(t) = S(t) + C(t), \qquad C(t) = Y(t) - S(t)
$$

$$
\text{multiplikatywnie: } Y(t) = S(t) \cdot C(t), \qquad C(t) = \frac{Y(t)}{S(t)}, \quad C > 0
$$

- **Oznaczenia:** $Y(t)$ – wartość zjawiska; $S(t)$ – składnik systematyczny (trend); $C(t)$ – składnik sezonowy (w jednostkach $Y$ albo bezwymiarowy iloraz).
- **Co mówi ten wzór:** w wersji addytywnej sezon dodaje stałą liczbę jednostek, w multiplikatywnej mnoży trend przez stały czynnik.
- **Przykład liczbowy:** trend w lipcu $S = 500$ szt., $Y = 620$. Addytywnie $C = 120$ szt.; multiplikatywnie $C = 620/500 = 1{,}24$ (lipiec 24% powyżej trendu). Jeśli za rok trend = 600: prognoza addytywna $600 + 120 = 720$, multiplikatywna $600 \cdot 1{,}24 = 744$.
- **Kiedy stosować:** addytywny – stała amplituda wahań; multiplikatywny – amplituda proporcjonalna do poziomu. *(Uzupełnienie spoza wykładu: model multiplikatywny po zlogarytmowaniu staje się addytywnym: $\ln Y = \ln S + \ln C$.)*

#### 2. Rozbieżności od trendu i surowe wskaźniki sezonowości

$$
E_t = Y_t - S_t \ \ \text{(reszty, addytywnie)}, \qquad W_t = \frac{Y_t}{S_t} \ \ \text{(ilorazy, multiplikatywnie)}
$$

$$
\bar E_j = \frac{1}{k_j}\sum_{t \in j} E_t, \qquad \bar W_j = \frac{1}{k_j}\sum_{t \in j} W_t
$$

- **Oznaczenia:** $\sum_{t\in j}$ – suma po wszystkich momentach należących do sezonu $j$; $k_j$ – liczba takich momentów (liczba cykli, w których występuje sezon $j$); $\bar E_j$, $\bar W_j$ – surowe wskaźniki sezonowości. Zapis $\bar E_j$, $k_j$ – *uzupełnienie notacji; na slajdzie opisane słownie*.
- **Co mówi ten wzór:** efekt sezonu to przeciętne odchylenie od trendu w tym sezonie; uśrednianie po cyklach zmniejsza wpływ przypadkowych wahań.
- **Przykład liczbowy:** pełne obliczenie w [Zadaniu A](#wyklad-05-przyklady).
- **Kiedy stosować / założenia:** trend trzeba wyznaczyć wcześniej (KMNK albo średnia ruchoma). Przy średniej ruchomej o długości $N$ wahania sezonowe się „wygładzają”, ale tracimy obserwacje na początku i końcu szeregu.

#### 3. Wskaźniki oczyszczone (normalizacja)

**Model addytywny** – postulat: $\sum_{j=1}^{N} C_j = 0$.

$$
WK = \frac{1}{N}\sum_{j=1}^{N} \bar E_j, \qquad C_j = \bar E_j - WK
$$

**Model multiplikatywny** – postulat: $\sum_{j=1}^{N} C_j = N$.

$$
WK = \frac{1}{N}\sum_{j=1}^{N} \bar W_j, \qquad C_j = \frac{\bar W_j}{WK}
$$

- **Oznaczenia:** $WK$ – współczynnik korygujący (średnia surowych wskaźników); $C_j$ – wskaźnik oczyszczony (końcowy); $N$ – liczba sezonów.
- **Co mówi ten wzór:** jeśli surowe efekty nie sumują się do 0 (lub do $N$), przesuwamy (skalujemy) je wszystkie o tę samą wielkość, aby średni efekt w cyklu był neutralny. Jeśli suma już jest właściwa, $WK = 0$ (lub $1$) i wskaźnik oczyszczony = surowy.
- **Przykład liczbowy:** surowe addytywne $-8{,}33;\ 12{,}33;\ -5{,}67;\ -1{,}33$, suma $= -3$, $WK = -3/4 = -0{,}75$. Oczyszczone: $-8{,}33 + 0{,}75 = -7{,}58$; $13{,}08$; $-4{,}92$; $-0{,}58$ – suma $= 0$ ✓.
- **Kiedy stosować:** zawsze przed użyciem wskaźników do prognozy, inaczej prognoza roczna będzie obciążona.

#### 4. Prognoza z trendu i wskaźników sezonowości *(uzupełnienie spoza wykładu – wynika bezpośrednio z dekompozycji)*

$$
y^*_T = S^*_T + C_{j(T)} \quad \text{(addyt.)}, \qquad y^*_T = S^*_T \cdot C_{j(T)} \quad \text{(multipl.)}
$$

- **Oznaczenia:** $S^*_T$ – wartość trendu ekstrapolowana na okres $T$; $j(T)$ – sezon, do którego należy okres $T$.
- **Co mówi ten wzór:** przedłużamy trend i „doklejamy” do niego efekt odpowiedniego sezonu.
- **Przykład liczbowy:** [Zadanie A](#wyklad-05-przyklady).

#### 5. Model ze zmiennymi zero-jedynkowymi – wersja addytywna

$$
Y = f(X) + (b_1 Z_1 + b_2 Z_2 + \dots + b_N Z_N), \qquad
Z_{jt} = \begin{cases} 1, & \text{w momentach odpowiadających sezonowi } j,\\ 0, & \text{w momentach odpowiadających innym sezonom.} \end{cases}
$$

- **Oznaczenia:** $f(X)$ – model składnika systematycznego (np. $a_1 X + a_0$ lub trend $f(t)$); $Z_j$ – zmienna zero-jedynkowa sezonu $j$; $b_j$ – efekt sezonowy sezonu $j$ (w jednostkach $Y$).
- **Co mówi ten wzór:** w każdym momencie „włączona” jest dokładnie jedna zmienna $Z_j$, więc do części systematycznej dodaje się dokładnie jeden parametr $b_j$ – efekt bieżącego sezonu.
- **Przykład liczbowy:** pełny przykład z wykładu (sprzedaż a dochód) – [Zadanie B](#wyklad-05-przyklady).
- **Kiedy stosować / założenia:**
  - przy estymacji **integralnej** (KMNK na $X$ i wszystkich $Z_j$ naraz) **nie wolno** mieć jednocześnie wszystkich $Z_j$ i wyrazu wolnego – usuwamy jedno z nich;
  - gdy usuniemy jedną $Z_j$ i zostawimy wyraz wolny, parametry pozostałych $Z$ mierzą efekt **względem usuniętego sezonu** (sezon bazowy);
  - potrzeba dostatecznie wielu obserwacji z każdego sezonu; wszystkie parametry powinny być istotne.

#### 6. Model ze zmiennymi zero-jedynkowymi – wersja multiplikatywna

$$
Y = f(X) \cdot M(b_1 Z_1 + b_2 Z_2 + \dots + b_N Z_N)
$$

Przykład z wykładu – składnik systematyczny i sezonowy wykładnicze:

$$
Y = A \exp\Big(\sum_i a_i X_i\Big) \cdot \exp\Big(\sum_j b_j Z_j\Big), \qquad \frac{Y}{f(X)}\Big|_{\text{sezon } j} = e^{b_j}
$$

- **Oznaczenia:** $M(\cdot)$ – przekształcenie takie, że przy braku efektu sezonowego $M(\cdot) = 1$, a przy efekcie $M(\cdot) \neq 1$ i $M > 0$; $A$, $a_i$ – parametry części systematycznej; $e^{b_j}$ – **relatywny efekt sezonowy** sezonu $j$.
- **Co mówi ten wzór:** po zlogarytmowaniu $\ln Y = \ln A + \sum a_i X_i + \sum b_j Z_j$ – model liniowy, który szacujemy KMNK jak w [W4](#wyklad-04-wzory) (model wykładniczy). Efekt sezonu jest mnożnikiem $e^{b_j}$.
- **Przykład liczbowy:** $b_4 = 0{,}18$ → $e^{0{,}18} \approx 1{,}197$: w IV kwartale $Y$ jest ok. 19,7% wyżej niż wynikałoby z części systematycznej. $b_1 = -0{,}10$ → $e^{-0{,}1} \approx 0{,}905$: ok. 9,5% niżej.
- **Kiedy stosować:** sezonowość multiplikatywna i dane dodatnie. Przy powrocie z logarytmów pamiętaj o korekcie średniej z [W4](#wyklad-04-wzory) (mediana $e^{\mu}$ vs średnia $e^{\mu + v/2}$).

#### 7. Harmonika (jedna fala sezonowa)

$$
H(t) = A(t)\,\sin\left(\frac{2\pi t}{N} + \beta\right)
$$

Przy stałej amplitudzie i sezonowości addytywnej:

$$
Y = f(X) + A \sin\left(\frac{2\pi t}{N} + \beta\right)
$$

- **Oznaczenia:** $A$ – amplituda (o ile maksymalnie sezon podnosi/obniża $Y$, w jednostkach $Y$); $\beta$ – przesunięcie fazowe w radianach (gdzie w cyklu wypada szczyt); $N$ – długość cyklu; $t$ – czas.
- **Co mówi ten wzór:** sinus przyjmuje wartości od $-1$ do $1$, więc efekt sezonu waha się między $-A$ a $+A$ i powtarza co $N$ okresów (bo $\sin$ ma okres $2\pi$, a $2\pi t/N$ rośnie o $2\pi$ po $N$ krokach).
- **Przykład liczbowy:** $A = 10$, $N = 12$, $\beta = 0$. Dla $t = 3$: $\sin(2\pi \cdot 3/12) = \sin(\pi/2) = 1$ → efekt $+10$ (szczyt w marcu). Dla $t = 9$: $\sin(3\pi/2) = -1$ → efekt $-10$ (dołek we wrześniu). Dla $t = 6$: $\sin(\pi) = 0$ → brak efektu.
- **Kiedy stosować:** gładka, w przybliżeniu symetryczna sezonowość. Nie da się jej oszacować bezpośrednio KMNK, bo $\beta$ siedzi w środku sinusa – stąd linearyzacja (wzór 8).

#### 8. Linearyzacja harmoniki i powrót do postaci oryginalnej

$$
H(t) = p\, ZS + q\, ZC, \qquad ZS = \sin\left(\frac{2\pi t}{N}\right), \quad ZC = \cos\left(\frac{2\pi t}{N}\right)
$$

$$
p = A\cos\beta, \qquad q = A\sin\beta
$$

Powrót do parametrów oryginalnych:

$$
\beta = \operatorname{arctg}\frac{q}{p}, \qquad A = \sqrt{p^2 + q^2}
$$

- **Oznaczenia:** $ZS$, $ZC$ – nowe zmienne objaśniające (znane dla każdego $t$); $p$, $q$ – parametry formy zlinearyzowanej, szacowane KMNK.
- **Wyprowadzenie (krok po kroku):**
  1. Ze wzoru na sinus sumy: $\sin(x + \beta) = \sin x \cos\beta + \cos x \sin\beta$.
  2. Podstawiamy $x = 2\pi t/N$ i mnożymy przez $A$: $A\sin(x + \beta) = (A\cos\beta)\sin x + (A\sin\beta)\cos x = p\,ZS + q\,ZC$. Model jest teraz **liniowy względem $p$ i $q$**.
  3. Odwrotnie: $q/p = A\sin\beta / (A\cos\beta) = \operatorname{tg}\beta$ → $\beta = \operatorname{arctg}(q/p)$.
  4. $p^2 + q^2 = A^2\cos^2\beta + A^2\sin^2\beta = A^2(\cos^2\beta + \sin^2\beta) = A^2$ → $A = \sqrt{p^2 + q^2}$.
- **Co mówi ten wzór:** zamiast szukać amplitudy i fazy bezpośrednio, wstawiamy do regresji dwie zmienne $\sin$ i $\cos$; ich współczynniki niosą tę samą informację.
- **Przykład liczbowy:** z przykładu wykładowego $p = 22{,}59$, $q = 23{,}02$: $\beta = \operatorname{arctg}(23{,}02/22{,}59) = \operatorname{arctg}(1{,}019) \approx 0{,}79$ rad; $A = \sqrt{22{,}59^2 + 23{,}02^2} = \sqrt{510{,}3 + 529{,}9} \approx 32{,}2$.
- **Kiedy stosować / pułapka:** $\operatorname{arctg}$ zwraca kąt z przedziału $(-\pi/2, \pi/2)$; jeśli $p < 0$, właściwe $\beta$ trzeba przesunąć o $\pi$ *(uzupełnienie spoza wykładu – w przykładzie $p, q > 0$, więc problem nie występuje)*.

#### 9. Złożenie wielu harmonik (transformacja cosinusowa) – stały poziom

$$
y_t = \alpha_0 + \sum_{i=1}^{n/2} A_i \cos\left(\frac{2\pi}{n}\, i t - \varepsilon_i\right)
$$

Po rozpisaniu każdej harmoniki jak we wzorze 8:

$$
y_t = \alpha_0 + \sum_{i=1}^{n/2}\left[\alpha_i \sin\left(\frac{2\pi}{n}\, i t\right) + \beta_i \cos\left(\frac{2\pi}{n}\, i t\right)\right]
$$

- **Oznaczenia:** $n$ – liczba obserwacji; $i$ – numer harmoniki ($i$-ta harmonika wykonuje $i$ pełnych cykli w całej próbie, czyli ma okres $n/i$); $A_i$ – amplituda $i$-tej harmoniki; $\varepsilon_i$ – przesunięcie fazowe $i$-tej harmoniki; $\alpha_0, \alpha_i, \beta_i$ – parametry szacowane KMNK.
- **Co mówi ten wzór:** szereg (o stałym poziomie) to średnia $\alpha_0$ plus nałożone fale o coraz krótszych okresach: $n$, $n/2$, $n/3$, …, $2$.
- **Kiedy stosować:** gdy sezonowość ma złożony kształt; zwykle zostawia się tylko te harmoniki, które wyjaśniają istotną część wariancji (wzór 11).

#### 10. Oszacowania parametrów transformacji (wzory jawne)

Parametrów jest tyle co obserwacji (lub jeden więcej), więc zamiast KMNK można rozwiązać układ równań:

$$
a_0 = \frac{1}{n}\sum_{t=1}^{n} y_t
$$

$$
a_i = \frac{2}{n}\sum_{t=1}^{n} y_t \sin\left(\frac{2\pi}{n}\, i t\right), \qquad
b_i = \frac{2}{n}\sum_{t=1}^{n} y_t \cos\left(\frac{2\pi}{n}\, i t\right), \qquad i = 1, \dots, \frac{n}{2} - 1
$$

$$
a_{n/2} = 0, \qquad b_{n/2} = \frac{1}{n}\sum_{t=1}^{n} y_t \cos(\pi t)
$$

- **Oznaczenia:** $a_0, a_i, b_i$ – oszacowania $\alpha_0, \alpha_i, \beta_i$.
- **Co mówi ten wzór:** $a_i$ ($b_i$) mierzy, jak bardzo szereg „współgra” z sinusoidą (cosinusoidą) o częstotliwości $i$ – to unormowana kowariancja szeregu z falą. Dla ostatniej harmoniki ($i = n/2$, okres 2) $\sin(\pi t) = 0$ dla całkowitych $t$, dlatego $a_{n/2} = 0$, a $\cos(\pi t) = (-1)^t$ – naprzemiennie $-1, +1$.
- **Przykład liczbowy** *(własny)*: $n = 4$, $y = (10, 14, 10, 6)$. $a_0 = 40/4 = 10$. Harmonika $i = 1$ (okres 4): $\sin(\pi t/2) = (1, 0, -1, 0)$, $\cos(\pi t/2) = (0, -1, 0, 1)$. $a_1 = \frac{2}{4}(10 - 10) = 0$; $b_1 = \frac{2}{4}(-14 + 6) = -4$. Ostatnia $i = 2$: $\cos(\pi t) = (-1, 1, -1, 1)$, $b_2 = \frac14(-10 + 14 - 10 + 6) = 0$. Zatem $y_t = 10 - 4\cos(\pi t/2)$; sprawdzenie $t = 2$: $10 - 4\cdot(-1) = 14$ ✓.
- **Kiedy stosować:** wzory wynikają z ortogonalności funkcji $\sin$/$\cos$ na pełnej siatce $t = 1, \dots, n$ (przy parzystym $n$).

#### 11. Amplituda, udział w wariancji i przesunięcie fazowe $i$-tej harmoniki

$$
A_i = \sqrt{a_i^2 + b_i^2}
$$

$$
\omega_i = \frac{A_i^2}{2 s^2} \ \ \text{dla } i = 1, \dots, \frac{n}{2} - 1, \qquad \omega_{n/2} = \frac{A_{n/2}^2}{s^2}
$$

$$
\varepsilon_i = \operatorname{arctg}\frac{a_i}{b_i}
$$

- **Oznaczenia:** $\omega_i$ – część wariancji $Y$ wyjaśniona przez $i$-tą harmonikę; $s^2$ – wariancja $Y$ (z dzielnikiem $n$ – *do sprawdzenia, slajd nie precyzuje*); $\varepsilon_i$ – przesunięcie fazowe.
- **Co mówi ten wzór:** wariancja sinusoidy o amplitudzie $A$ to $A^2/2$, więc $\omega_i$ to udział danej fali w całej zmienności szeregu. Suma wszystkich $\omega_i$ = 1. Wybieramy harmoniki o największym $\omega_i$.
- **Przykład liczbowy (cd.):** $y = (10, 14, 10, 6)$: $s^2 = \frac14(0 + 16 + 0 + 16) = 8$; $A_1 = 4$; $\omega_1 = 16/(2\cdot 8) = 1$ – pierwsza harmonika wyjaśnia 100% wariancji. $\varepsilon_1 = \operatorname{arctg}(0/(-4))$ → $0$ (z uwzględnieniem znaku $b_1 < 0$ faktycznie $\pi$ – znów pułapka ćwiartki).
- **Kiedy stosować:** do wyboru, które harmoniki zostawić w modelu prognostycznym.

> ⚠️ Do sprawdzenia: slajd 34 zapisuje $\varepsilon_i = \text{ar ctg}(a_i/b_i)$ (prawdopodobnie „arctg” rozbite na dwie części). Wynika to z $\cos(x - \varepsilon) = \cos x\cos\varepsilon + \sin x\sin\varepsilon$, więc $b_i = A_i\cos\varepsilon_i$, $a_i = A_i\sin\varepsilon_i$ i $\operatorname{tg}\varepsilon_i = a_i/b_i$ – zgodne.

#### 12. Harmoniki przy trendzie (tendencja rozwojowa z wahaniami sezonowymi)

$$
y'_t = y_t - \hat y_t, \qquad \hat y_t = f(t)
$$

- **Oznaczenia:** $f(t)$ – trend oszacowany zamiast stałej $\alpha_0$; $y'_t$ – szereg po usunięciu trendu (reszty z trendu).
- **Co mówi ten wzór:** wzory 9–11 zakładają stały poziom, więc najpierw usuwamy trend, a analizę harmoniczną robimy na resztach. Prognoza = trend + suma wybranych harmonik.
- **Kiedy stosować:** zawsze, gdy szereg ma wyraźną tendencję rozwojową.

### Przykłady praktyczne <a id="wyklad-05-przyklady"></a>

#### Zadanie A – wskaźniki sezonowości (dane własne)

Sprzedaż kwartalna (tys. szt.) przez 3 lata, trend z KMNK: $S_t = 50 + 2t$.

| $t$ | kw. | $Y_t$ | $S_t$ | $E_t = Y - S$ | $W_t = Y/S$ |
|---|---|---|---|---|---|
| 1 | I | 44 | 52 | −8 | 0,846 |
| 2 | II | 66 | 54 | 12 | 1,222 |
| 3 | III | 51 | 56 | −5 | 0,911 |
| 4 | IV | 58 | 58 | 0 | 1,000 |
| 5 | I | 51 | 60 | −9 | 0,850 |
| 6 | II | 75 | 62 | 13 | 1,210 |
| 7 | III | 58 | 64 | −6 | 0,906 |
| 8 | IV | 64 | 66 | −2 | 0,970 |
| 9 | I | 60 | 68 | −8 | 0,882 |
| 10 | II | 82 | 70 | 12 | 1,171 |
| 11 | III | 66 | 72 | −6 | 0,917 |
| 12 | IV | 72 | 74 | −2 | 0,973 |

**Krok 1 – surowe wskaźniki** (średnie w kwartałach):
- addytywne: I: $(-8 - 9 - 8)/3 = -8{,}33$; II: $12{,}33$; III: $-5{,}67$; IV: $-1{,}33$. Suma $= -3 \ne 0$.
- multiplikatywne: I: $0{,}860$; II: $1{,}201$; III: $0{,}911$; IV: $0{,}981$. Suma $= 3{,}953 \ne 4$.

**Krok 2 – oczyszczanie:**
- addytywnie: $WK = -3/4 = -0{,}75$ → $C = (-7{,}58;\ 13{,}08;\ -4{,}92;\ -0{,}58)$, suma 0 ✓.
- multiplikatywnie: $WK = 3{,}953/4 = 0{,}988$ → $C = (0{,}870;\ 1{,}216;\ 0{,}922;\ 0{,}993)$, suma 4 ✓.

**Krok 3 – prognoza na rok 4** ($t = 13, \dots, 16$, trend $76, 78, 80, 82$):

| $t$ | kw. | trend | addytywnie $S + C$ | multiplikatywnie $S \cdot C$ |
|---|---|---|---|---|
| 13 | I | 76 | 68,4 | 66,1 |
| 14 | II | 78 | 91,1 | 94,8 |
| 15 | III | 80 | 75,1 | 73,8 |
| 16 | IV | 82 | 81,4 | 81,4 |

**Interpretacja:** II kwartał to sezon szczytu (ok. 13 tys. szt. lub ok. 22% ponad trend). Prognozy multiplikatywne mają większą rozpiętość, bo efekty rosną razem z trendem. Który model wybrać? Odchylenia w II kwartale w sztukach są stałe (12, 13, 12), a ilorazy maleją (1,22 → 1,17) – dane sugerują raczej sezonowość **addytywną**.

#### Zadanie B – sprzedaż a dochód ze zmiennymi zero-jedynkowymi (przykład z wykładu)

Dane: kwartalna sprzedaż $SP$ (zł) i średni dochód ludności $DO$ (zł), 1990–1995 (24 kwartały). Wykresy (slajd 15): sprzedaż w funkcji dochodu tworzy „piłę” – przy podobnym dochodzie sprzedaż silnie zależy od kwartału; w czasie widać rosnący trend z regularnym pikiem co 4 kwartały.

**Krok 1 – model z wszystkimi zmiennymi 0-1, bez wyrazu wolnego:**

$$
SP = 0{,}034\,DO - 22{,}34 Z_1 + 37{,}31 Z_2 - 16{,}37 Z_3 + 2{,}76 Z_4
$$

statystyki $t$: $(7{,}3)\ (3{,}0)\ (5{,}0)\ (2{,}2)\ (0{,}4)$; $R^2 = 0{,}973$; $s = 4{,}602$; $t_{0{,}05;\,19} = 2{,}093$.

Wyrazu wolnego nie ma, bo wszystkie 4 zmienne $Z_j$ są w modelu. Zmienna $Z_4$ jest **nieistotna** ($|0{,}4| < 2{,}093$).

**Krok 2 – usuwamy $Z_4$, dodajemy wyraz wolny** (teraz wolno, bo nie ma kompletu $Z_j$):

$$
SP = (0{,}034\,DO + 2{,}767) + (-25{,}111 Z_1 + 34{,}539 Z_2 - 19{,}141 Z_3)
$$

statystyki $t$: $(7{,}4)\ (0{,}4)\ (9{,}4)\ (12{,}9)\ (7{,}2)$; $R^2 = 0{,}973$; $s = 4{,}602$.

**Interpretacja:** IV kwartał jest teraz sezonem bazowym (efekt 0). W I kwartale sprzedaż jest o 25,1 zł niższa niż w IV, w II – o 34,5 zł wyższa, w III – o 19,1 zł niższa, przy tym samym dochodzie. Wzrost dochodu o 100 zł zwiększa sprzedaż o 3,4 zł.

> ⚠️ Do sprawdzenia: drugi model to tylko **reparametryzacja** pierwszego (te same $R^2$ i $s$): $-22{,}34 - 2{,}76 = -25{,}10$, $37{,}31 - 2{,}76 = 34{,}55$, $-16{,}37 - 2{,}76 = -19{,}13$, a wyraz wolny $2{,}767 \approx b_4$. Dlatego wyraz wolny ma teraz $t = 0{,}4$ – też jest nieistotny. Merytorycznie oznacza to, że efekt IV kwartału nie różni się istotnie od samej zależności od dochodu (bez stałej). Na slajdzie tego nie skomentowano.

**Krok 3 – prognozy na 1996 r.** (prognoza dochodu podana z zewnątrz):

| | I kw. 96 | II kw. 96 | III kw. 96 | IV kw. 96 |
|---|---|---|---|---|
| prognoza dochodu $DO^*$ (zł) | 2010 | 2040 | 2100 | 2130 |
| część dochodowa $0{,}034\,DO^* + 2{,}767$ | 71,107 | 72,127 | 74,167 | 75,187 |
| efekt sezonowy | −25,111 | 34,539 | −19,141 | 0 |
| **prognoza sprzedaży (zł)** | **46,0** | **106,7** | **55,0** | **75,2** |

Np. I kw.: $0{,}034 \cdot 2010 + 2{,}767 = 68{,}34 + 2{,}767 = 71{,}107$; $71{,}107 - 25{,}111 = 45{,}996 \approx 46{,}0$.

> ⚠️ Do sprawdzenia: na slajdzie 18 dla II kw. 96 podano „prognozę względem dochodu” 75,127 i prognozę sprzedaży 109,7. Z podanego wzoru wychodzi $0{,}034 \cdot 2040 + 2{,}767 = 72{,}127$ i $72{,}127 + 34{,}539 = 106{,}7$. Prawdopodobnie literówka na slajdzie (75 zamiast 72) przeniesiona do wyniku.

#### Zadanie C – produkcja miesięczna z harmoniką (przykład z wykładu)

Dane: produkcja $PR$ (mln zł), miesiące 1993–1995 ($t = 1$ dla 01.1993, $n = 36$, $N = 12$). Wykres (slajd 25): wartości 40–140, rosnący trend z wyraźną, regularną, „falującą” sezonowością roczną.

**Krok 1 – model:** $PR = (a t + b) + A\sin\left(\frac{2\pi t}{12} + \beta\right)$, po linearyzacji $PR = (a t + b) + (p\,ZS + q\,ZC)$.

**Krok 2 – KMNK:**

$$
PR = (0{,}302\,t + 80{,}0) + (22{,}59\,ZS + 23{,}02\,ZC)
$$

statystyki $t$: $(3{,}9)\ (20{,}0)\ (21{,}1)$; $R^2 = 0{,}964$; $s = 4{,}621$.

**Krok 3 – postać oryginalna:** $\beta = \operatorname{arctg}(23{,}02/22{,}59) = 0{,}79$; $A = \sqrt{22{,}59^2 + 23{,}02^2} = 32{,}2$:

$$
PR = (0{,}302\,t + 80{,}0) + 32{,}2\sin\left(\frac{2\pi t}{12} + 0{,}79\right)
$$

**Interpretacja:** trend: produkcja rośnie średnio o 0,302 mln zł miesięcznie; sezonowość podnosi/obniża produkcję maksymalnie o 32,2 mln zł. Szczyt, gdy $\frac{2\pi t}{12} + 0{,}79 = \frac{\pi}{2}$ → $t = (1{,}571 - 0{,}79)\cdot 12/(2\pi) \approx 1{,}5$ – na przełomie stycznia i lutego; dołek pół roku później (lipiec/sierpień).

**Krok 4 – prognozy na I półrocze 1996** ($t = 37, \dots, 42$):

| | 01.96 | 02.96 | 03.96 | 04.96 | 05.96 | 06.96 |
|---|---|---|---|---|---|---|
| $t$ | 37 | 38 | 39 | 40 | 41 | 42 |
| $ZS$ | 0,500 | 0,866 | 1,000 | 0,866 | 0,500 | 0,000 |
| $ZC$ | 0,866 | 0,500 | 0,000 | −0,500 | −0,866 | −1,000 |
| prognoza | 122,5 | 122,6 | 114,4 | 100,2 | 83,8 | 69,7 |

Np. styczeń: $0{,}302 \cdot 37 + 80 = 91{,}17$; $22{,}59 \cdot 0{,}5 + 23{,}02 \cdot 0{,}866 = 11{,}30 + 19{,}94 = 31{,}24$; razem $\approx 122{,}4$ (slajd: 122,5 – różnica z zaokrągleń). Czerwiec: $92{,}68 - 23{,}02 = 69{,}7$ ✓. Uwaga: $ZS$ dla $t = 37$ to $\sin(2\pi \cdot 37/12) = \sin(2\pi \cdot 1/12) = 0{,}5$ – funkcje są okresowe, więc styczeń 1996 ma te same $ZS, ZC$ co styczeń 1993.

### Powiązania

- **[W3](#wyklad-03):** model Wintersa to adaptacyjna wersja tej samej idei (addytywny lub multiplikatywny wskaźnik sezonowy $C$), z tą różnicą, że wskaźniki są aktualizowane w czasie, a tu są stałe.
- **[W4](#wyklad-04):** modele ze zmiennymi 0-1 i harmoniką to zwykła regresja liniowa szacowana KMNK; prognoza i jej błąd ex ante liczone są tymi samymi wzorami (wektor $\mathbf x^*$ zawiera wtedy np. $Z_j$ lub $ZS$, $ZC$ dla przyszłego okresu). Multiplikatywny model z $e^{b_j}$ to model wykładniczy z W4.
- **[W2](#wyklad-02):** średnia ruchoma jako metoda wyrównania trendu przed liczeniem wskaźników.
- **[Wprowadzenie](#wstep-matematyka):** funkcje trygonometryczne, logarytmy; [testy istotności](#wstep-testy) przy usuwaniu zmiennych $Z_j$.

### Pytania kontrolne

1. Po czym poznać na wykresie, czy sezonowość jest addytywna, czy multiplikatywna?
2. Surowe multiplikatywne wskaźniki kwartalne wynoszą 0,9; 1,3; 1,0; 0,9. Oblicz wskaźniki oczyszczone.
3. Dlaczego w modelu z wyrazem wolnym nie można umieścić wszystkich zmiennych $Z_1, \dots, Z_N$?
4. W modelu z wyrazem wolnym i zmiennymi $Z_1, Z_2, Z_3$ (bez $Z_4$) parametr przy $Z_2$ wynosi 34,5. Co oznacza?
5. Ile parametrów sezonowych potrzebuje model ze zmiennymi 0-1, a ile model z jedną harmoniką, przy danych miesięcznych?
6. Z regresji otrzymano $p = 6$, $q = 8$. Oblicz amplitudę i przesunięcie fazowe.

<details><summary>Odpowiedzi</summary>

1. Addytywna – amplituda wahań wokół trendu jest stała; multiplikatywna – wahania rosną (lub maleją) razem z poziomem trendu.
2. Suma = 4,1, $WK = 1{,}025$; oczyszczone: $0{,}878;\ 1{,}268;\ 0{,}976;\ 0{,}878$ (suma 4).
3. Bo $Z_1 + \dots + Z_N = 1$ w każdym okresie, czyli suma tych kolumn jest identyczna z kolumną wyrazu wolnego – doskonała współliniowość, macierz $\mathbf X'\mathbf X$ jest nieodwracalna.
4. W II kwartale $Y$ jest średnio o 34,5 jednostki wyższe niż w kwartale bazowym (IV), przy tych samych wartościach pozostałych zmiennych.
5. Zero-jedynkowy: 11 (12 zmiennych bez wyrazu wolnego lub 11 + wyraz wolny); harmonika: 2 ($p$ i $q$, czyli $A$ i $\beta$).
6. $A = \sqrt{36 + 64} = 10$; $\beta = \operatorname{arctg}(8/6) \approx 0{,}927$ rad (ok. 53°).

</details>

---

## Wykład 6 – Modele wyboru dyskretnego: liniowy model prawdopodobieństwa, probit i logit <a id="wyklad-06"></a>

**Źródło:** `W06_logit.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje – ekonometria zmiennych jakościowych – dr Przemysław Garsztka, UEP · **Data dodania:** 2026-12-05

### W skrócie

Dotąd prognozowaliśmy zmienne liczbowe (sprzedaż, produkcję). Często jednak chcemy przewidzieć **zdarzenie**: czy klient spłaci kredyt, czy firma upadnie, czy osoba podejmie pracę. Zmienna objaśniana przyjmuje wtedy wartości 0/1, a model ma zwracać **prawdopodobieństwo** zdarzenia. Wykład pokazuje, dlaczego zwykła regresja liniowa (liniowy model prawdopodobieństwa) jest tu kłopotliwa i jak ją poprawić, przepuszczając kombinację liniową przez dystrybuantę: rozkładu normalnego (**probit**) lub logistycznego (**logit**). Omówiono linearyzację, interpretację „skłonnościową” (zmienna ukryta), estymację **UMNK** dla danych pogrupowanych (z pełnym przykładem bankowym), interpretację przez **szanse** i **efekty krańcowe** oraz ocenę modelu (pseudo-$R^2$ McFaddena, test LR, tablica trafności i współczynnik $\phi$ Yule'a).

### Kluczowe pojęcia <a id="wyklad-06-pojecia"></a>

#### Model wyboru dyskretnego (discrete choice model)
- **Definicja (ze slajdu):** model, który metodami statystycznymi określa **prawdopodobieństwo wyboru danej kategorii**, gdy znane są ważne charakterystyki decydenta i/lub charakterystyki danej kategorii wyboru.
- **Po ludzku:** zamiast „ile?” pytamy „czy?” albo „które?” – i odpowiadamy prawdopodobieństwem.
- **Przykład z życia:** bank na podstawie dochodu, wieku i stażu pracy szacuje, że klient z prawdopodobieństwem 4% nie spłaci kredytu.

#### Jakościowa zmienna objaśniana – rodzaje
- **Dwumianowa (binarna):** dwie kategorie – osoba pracuje / nie pracuje; firma upadła / nie upadła.
- **Wielomianowa:**
  - **nominalna** (kategorie nieuporządkowane) – np. główna bariera działalności firmy w teście koniunktury: niedostateczny popyt krajowy, brak siły roboczej, niedobory surowców, braki energii, niejasne prawo gospodarcze;
  - **rangowa / porządkowa** (kategorie uporządkowane) – np. ocena sytuacji gospodarczej: dobra, zadowalająca, zła.
- **Licznikowa (count):** liczba samochodów w rodzinie, liczba niespłaconych rat.
- **Ograniczona:** np. dywidenda wypłacona przez spółkę – ograniczona z dołu przez 0, gdy spółka nie wypłaca dywidendy (→ [model tobitowy, W6b](#wyklad-06b)).
- **Uwaga / typowy błąd:** zmienna rangowa zakodowana 1, 2, 3 **nie jest** zmienną ilościową – różnica „dobra − zadowalająca” nie musi być taka sama jak „zadowalająca − zła”.

#### Kodowanie zmiennej
- W modelach dwumianowych: $Y_t = 1$, gdy dane zdarzenie zachodzi, $Y_t = 0$, gdy nie zachodzi.
- W modelach wielomianowych kategoriom zwykle nadaje się kolejne numery 1, 2, 3, …, a każda kategoria dostaje swoją zmienną 0/1 (występuje / nie występuje).

#### Liniowy model prawdopodobieństwa (LPM, linear probability model)
- **Definicja:** zwykła regresja $Y = \mathbf x\boldsymbol\beta + \xi$, w której $Y \in \{0, 1\}$. Jej wartość oczekiwana jest warunkowym prawdopodobieństwem zdarzenia.
- **Po ludzku:** prosta linia przez chmurę zer i jedynek; wartość na linii czytamy jako prawdopodobieństwo.
- **Wada:** model **nie gwarantuje**, że wartości teoretyczne będą w $[0; 1]$ – dla bardzo bogatego klienta może wyjść „prawdopodobieństwo” $-0{,}05$, a dla bardzo biednego $1{,}2$. Dodatkowo wariancja składnika losowego zależy od $P$ (heteroskedastyczność, wzór 7).
- **Model ucięty:** LPM można traktować jako szczególny przypadek $P_1 = F(\mathbf x\boldsymbol\beta)$ z $F$ „uciętym” do 0 poniżej zera i do 1 powyżej jedynki (wzór 3).

#### Transformacja prawdopodobieństwa
- **Definicja:** przedział $(0; 1)$ przekształca się na $(-\infty; +\infty)$ za pomocą **dystrybuanty** rozkładu składnika losowego. Najpopularniejsze są przekształcenia **probitowe** i **logitowe**.
- **Po ludzku:** prawdopodobieństwo jest „ściśnięte” między 0 a 1, a kombinacja liniowa $\mathbf x\boldsymbol\beta$ może być dowolna. Dystrybuanta $F$ to „tłumacz”: zamienia dowolną liczbę na liczbę z $(0;1)$, a funkcja odwrotna $F^{-1}$ – odwrotnie.
- **Wykres (slajd 10):** $F^{-1}(P_1)$ w funkcji $P_1$ – krzywa w kształcie „S położonego na boku”: przecina oś w $P_1 = 0{,}5$, dąży do $-\infty$ przy $P_1 \to 0$ i do $+\infty$ przy $P_1 \to 1$ (asymptota pionowa w 1).

#### Model probitowy (probit)
- **Definicja:** $P_1$ to dystrybuanta standardowego rozkładu normalnego $N(0,1)$ w punkcie $\mathbf x\boldsymbol\beta$.
- **Normit i probit:** $\Phi^{-1}(P_1)$ to **normit**; żeby uniknąć wartości ujemnych, dodaje się 5 – wynik to **probit**: $\Phi^{-1}(P_1) + 5$ (tradycja z czasów tablic statystycznych).
- **Przykład:** jeśli $\mathbf x\boldsymbol\beta = 1$, to $P_1 = \Phi(1) = 0{,}841$.

#### Model logitowy (logit)
- **Definicja:** $P_1$ to dystrybuanta **rozkładu logistycznego** $L(0, \pi^2/3)$ – wzór zamknięty $P_1 = 1/(1 + e^{-\mathbf x\boldsymbol\beta})$.
- **Logit:** $\ln\frac{P}{1-P}$ – logarytm **szansy** (log-odds).
- **Po ludzku:** logit i probit dają niemal identyczne prawdopodobieństwa; różnią się głównie skalą parametrów (rozkład logistyczny ma większą wariancję $\pi^2/3 \approx 3{,}29$) i nieco grubszymi ogonami. Zapamiętaj: $\beta_{logit} \approx 1{,}6\,\beta_{probit}$.
- **Przykład:** $\mathbf x\boldsymbol\beta = 1$ → $P_1 = 1/(1 + e^{-1}) = 0{,}731$.

#### Szansa (odds)
- **Definicja:** stosunek prawdopodobieństwa sukcesu do prawdopodobieństwa porażki: $\frac{P_1}{1 - P_1}$.
- **Po ludzku:** jak u bukmachera – szansa 1:4 oznacza $P = 0{,}2$ (raz na pięć).
- **Przykład z wykładu:** szansa niespłacenia kredytu przy dochodzie 300 zł: $e^{-2{,}081} = 0{,}124$ – na 1000 spłaconych kredytów przypada ok. 124 niespłacone.
- **Uwaga / typowy błąd:** szansa ≠ prawdopodobieństwo. $P = 0{,}5$ to szansa 1; $P = 0{,}9$ to szansa 9.

#### Interpretacja skłonnościowa (zmienna ukryta, latent variable)
- **Definicja (formalnie):** modelujemy nieobserwowalną zmienną $Y^*$ – **skłonność** jednostki do wyboru kategorii 1: $Y^* = \mathbf x\boldsymbol\beta + \xi$, gdzie $\xi$ ma symetryczną dystrybuantę, $E(\xi) = 0$, $\text{Var}(\xi) = 1$. Obserwujemy tylko $Y = 1$, gdy $Y^* > 0$, i $Y = 0$, gdy $Y^* \le 0$.
- **Po ludzku:** każdy ma w głowie „licznik chęci” zakupu (lub ryzyka niespłacenia). Nie widzimy wartości licznika, widzimy tylko decyzję – czy przekroczył zero. Z decyzji wielu osób odtwarzamy, od czego zależy licznik.
- **Przykład z życia:** decyzja o zakupie samochodu – skłonność rośnie z dochodem, maleje z ceną; kupuje się, gdy skłonność przekroczy próg.
- **Wniosek:** $\Pr(Y = 1) = F(\mathbf x\boldsymbol\beta)$ – wybór zależy tylko od charakterystyk decydenta i wybieranej kategorii.
- **Uwaga:** w tej interpretacji wariancję $\xi$ normalizujemy (do 1 w probicie; w logicie do $\pi^2/3$) – parametry $\boldsymbol\beta$ są wyznaczone tylko „z dokładnością do skali”, stąd nie interpretujemy ich wielkości wprost *(uzupełnienie spoza wykładu – uzasadnienie zasady ze slajdu 24)*.

#### Efekt krańcowy (marginal effect) / tempo zmiany prawdopodobieństwa
- **Definicja:** pochodna prawdopodobieństwa po zmiennej objaśniającej, $PW_1 = \partial P_1/\partial x_1$.
- **Po ludzku:** o ile (w punktach procentowych, po przemnożeniu przez 100) zmieni się prawdopodobieństwo, gdy $x_1$ wzrośnie o jednostkę, ceteris paribus. W logicie **zależy od poziomu $P$** – największy przy $P = 0{,}5$, maleje przy $P$ bliskim 0 lub 1.
- **Uwaga:** samych współczynników nie interpretujemy, ale **znak** tak – mówi, czy wzrost zmiennej zwiększa, czy zmniejsza prawdopodobieństwo.

#### Pseudo-$R^2$ McFaddena, test LR, współczynnik $\phi$ Yule'a
- **Pseudo-$R^2$:** odpowiednik $R^2$ dla modeli szacowanych MNW – porównuje logarytm wiarygodności pełnego modelu z modelem zawierającym tylko wyraz wolny.
- **Test LR (likelihood ratio):** sprawdza łączną istotność zmiennych.
- **Tablica trafności:** porównanie zaobserwowanych 0/1 z prognozowanymi (prognoza $= 1$, gdy $P_1 > 0{,}5$ – próg arbitralny); **współczynnik asocjacji $\phi$ Yule'a** mierzy zgodność.

### Wzory <a id="wyklad-06-wzory"></a>

#### 1. Liniowy model prawdopodobieństwa i jego wartość oczekiwana

$$
Y = \mathbf x\boldsymbol\beta + \xi
$$

$$
E(Y \mid \mathbf x\boldsymbol\beta) = 1 \cdot \Pr(Y = 1 \mid \mathbf x\boldsymbol\beta) + 0 \cdot \Pr(Y = 0 \mid \mathbf x\boldsymbol\beta) = \Pr(Y = 1 \mid \mathbf x\boldsymbol\beta)
$$

- **Oznaczenia:** $Y \in \{0, 1\}$; $\mathbf x$ – wiersz zmiennych objaśniających (z jedynką dla wyrazu wolnego); $\boldsymbol\beta$ – wektor parametrów; $\xi$ – składnik losowy.
- **Co mówi ten wzór:** średnia zmiennej 0/1 to odsetek jedynek, czyli prawdopodobieństwo. Dlatego wartość teoretyczna regresji to prawdopodobieństwo zdarzenia.
- **Przykład liczbowy:** $\hat P = 0{,}20 - 0{,}0001 \cdot \text{dochód}$. Dla 1000 zł: $0{,}10$; dla 2500 zł: $-0{,}05$ – **niemożliwe** prawdopodobieństwo, wada LPM.
- **Kiedy stosować:** szybkie przybliżenie, gdy prawdopodobieństwa w próbie są daleko od 0 i 1.

#### 2. Transformacja przez dystrybuantę

$$
E\big(F(Y \mid \mathbf x\boldsymbol\beta)\big) = F(\mathbf x\boldsymbol\beta) = P_1
$$

$$
P_1 = F(\mathbf x\boldsymbol\beta) = \int_{-\infty}^{\mathbf x\boldsymbol\beta} f(\xi)\,d\xi, \qquad
P_2 = 1 - F(\mathbf x\boldsymbol\beta) = \int_{\mathbf x\boldsymbol\beta}^{\infty} f(\xi)\,d\xi
$$

- **Oznaczenia:** $F$ – dystrybuanta standaryzowanej zmiennej losowej; $f$ – jej gęstość; $P_1$ – prawdopodobieństwo zdarzenia ($Y = 1$); $P_2$ – prawdopodobieństwo zdarzenia przeciwnego.
- **Co mówi ten wzór:** prawdopodobieństwo zdarzenia to pole pod krzywą gęstości na lewo od $\mathbf x\boldsymbol\beta$. Im większe $\mathbf x\boldsymbol\beta$, tym większe $P_1$, ale nigdy nie przekroczy 1.
- **Kiedy stosować:** ogólna postać – probit i logit to wybory konkretnego $F$.

#### 3. Model ucięty (LPM jako szczególny przypadek)

$$
P_1 = F(\mathbf x\boldsymbol\beta) = \begin{cases} 0, & \mathbf x\boldsymbol\beta \le 0,\\ \mathbf x\boldsymbol\beta, & 0 < \mathbf x\boldsymbol\beta < 1,\\ 1, & \mathbf x\boldsymbol\beta \ge 1. \end{cases}
$$

- **Co mówi ten wzór:** LPM z „przycięciem” do $[0; 1]$ – to też pewna (nieciągła w pochodnej) dystrybuanta – rozkładu jednostajnego na $[0;1]$ *(uzupełnienie spoza wykładu)*.
- **Przykład liczbowy:** $\mathbf x\boldsymbol\beta = -0{,}05$ → $P_1 = 0$; $0{,}3$ → $0{,}3$; $1{,}2$ → $1$.

#### 4. Model probitowy i jego linearyzacja

$$
P_1 = \Phi(\mathbf x\boldsymbol\beta) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\mathbf x\boldsymbol\beta} e^{-\xi^2/2}\,d\xi
$$

$$
\Phi^{-1}(P_1) = \mathbf x\boldsymbol\beta + \frac{\varepsilon}{\varphi(P)}, \qquad \text{probit} = \Phi^{-1}(P_1) + 5
$$

- **Oznaczenia:** $\Phi$ – dystrybuanta $N(0,1)$; $\Phi^{-1}$ – funkcja odwrotna (kwantyl), jej wartość to **normit**; $\varphi(P)$ – gęstość $N(0,1)$ w punkcie $\Phi^{-1}(P)$.
- **Co mówi ten wzór:** po przekształceniu empirycznych częstości przez $\Phi^{-1}$ dostajemy zmienną liniowo zależną od $\mathbf x$ – można szacować regresję.
- **Przykład liczbowy:** częstość $P = 0{,}12$ → normit $\Phi^{-1}(0{,}12) = -1{,}175$ → probit $3{,}825$. Częstość $0{,}5$ → normit 0 → probit 5.
- **Kiedy stosować:** dane pogrupowane (częstości w klasach). Składnik $\varepsilon/\varphi(P)$ ma wariancję zależną od $P$ (wzór 7).

> ⚠️ Do sprawdzenia: na slajdzie 14 w zapisie $P_1 = F(\beta_0 + \beta_1 X_1 + \dots + \beta_1 X_1 + \varepsilon)$ ostatni składnik powinien być $\beta_k X_k$ – literówka. Zapis $\varphi(P)$ oznacza gęstość w kwantylu odpowiadającym $P$, a nie w samym $P$.

#### 5. Model logitowy

$$
P_1 = F(\mathbf x\boldsymbol\beta) = \int_{-\infty}^{\mathbf x\boldsymbol\beta}\frac{e^{-\xi}}{(1 + e^{-\xi})^2}\,d\xi = \frac{1}{1 + e^{-\mathbf x\boldsymbol\beta}}, \qquad \xi \sim L(0, \pi^2/3)
$$

$$
\beta_{logit} \approx 1{,}6\,\beta_{probit}
$$

- **Oznaczenia:** $L(0, \pi^2/3)$ – standardowy rozkład logistyczny (średnia 0, wariancja $\pi^2/3$).
- **Co mówi ten wzór:** krzywa „S”: dla $\mathbf x\boldsymbol\beta = 0$ daje $P = 0{,}5$, dla dużych dodatnich → 1, dla dużych ujemnych → 0. Równoważnie $P_1 = e^{\mathbf x\boldsymbol\beta}/(1 + e^{\mathbf x\boldsymbol\beta})$.
- **Przykład liczbowy:**

| $\mathbf x\boldsymbol\beta$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|
| logit $P_1$ | 0,047 | 0,119 | 0,269 | 0,5 | 0,731 | 0,881 | 0,953 |
| probit $\Phi$ | 0,001 | 0,023 | 0,159 | 0,5 | 0,841 | 0,977 | 0,999 |

  Logit zbliża się do 0 i 1 wolniej (grubsze ogony). Gdy w probicie podzielimy argument przez 1,6, krzywe prawie się pokrywają – stąd reguła 1,6.
- **Kiedy stosować:** najczęściej wybierany model binarny – ma zamkniętą postać i interpretację przez szanse.

#### 6. Linearyzacja logitu (wyprowadzenie ze slajdu)

$$
P_1 = \frac{1}{1 + e^{-\mathbf x\boldsymbol\beta}}
\ \Rightarrow\ 1 + e^{-\mathbf x\boldsymbol\beta} = \frac{1}{P_1}
\ \Rightarrow\ e^{-\mathbf x\boldsymbol\beta} = \frac{1 - P_1}{P_1}
$$

$$
\ln e^{-\mathbf x\boldsymbol\beta} = \ln\frac{1 - P_1}{P_1}
\ \Rightarrow\ -\mathbf x\boldsymbol\beta = \ln(1 - P_1) - \ln P_1
\ \Rightarrow\ \mathbf x\boldsymbol\beta = \ln\frac{P_1}{1 - P_1}
$$

W wersji z danymi empirycznymi (częstości $\mathcal P_i$ w grupach):

$$
\ln\frac{\mathcal P_i}{1 - \mathcal P_i} = \mathbf x_i\boldsymbol\beta + \frac{\xi_i}{P_i(1 - P_i)}
$$

- **Komentarz do kroków:** (1) odwracamy obie strony; (2) odejmujemy 1 i sprowadzamy do wspólnego mianownika; (3) logarytmujemy ($\ln e^a = a$); (4) mnożymy przez $-1$, co odwraca ułamek w logarytmie.
- **Oznaczenia:** $\mathcal P_i$ – empiryczna częstość w grupie $i$; $P_i$ – prawdziwe prawdopodobieństwo; $\xi_i$ – błąd częstości.
- **Co mówi ten wzór:** **logit (log-szansa) jest liniową funkcją zmiennych**. Przekształcając częstości w logity, dostajemy zwykłą regresję liniową.
- **Przykład liczbowy:** $\mathcal P = 0{,}12$ → $\ln(0{,}12/0{,}88) = \ln 0{,}1364 = -1{,}992$.
- **Kiedy stosować:** dane pogrupowane; częstość nie może być równa 0 ani 1 (logit byłby $\mp\infty$).

#### 7. Szacowane równania regresji i wariancje składników losowych (dane pogrupowane, $i = 1, \dots, M$)

| Model | Równanie | Wariancja składnika losowego |
|---|---|---|
| liniowy | $\mathcal P_i = \mathbf x_i\boldsymbol\beta + \xi_i$ | $\text{War}(\xi_i) = \dfrac{1}{n_i}P_i(1 - P_i)$ |
| probitowy | $F^{-1}(\mathcal P_i) = \mathbf x_i\boldsymbol\beta + \dfrac{\xi_i}{\varphi(P_i)}$ | $\text{War}(\eta_i) = P_i(1 - P_i)\,[n_i\varphi(P_i)^2]^{-1}$ |
| logitowy | $\ln\dfrac{\mathcal P_i}{1 - \mathcal P_i} = \mathbf x_i\boldsymbol\beta + \dfrac{\xi_i}{P_i(1 - P_i)}$ | $\text{War}(\eta_i) = \dfrac{1}{n_i P_i(1 - P_i)}$ |

- **Oznaczenia:** $M$ – liczba grup (klas, stanów wektora $\mathbf x$); $n_i$ – liczebność grupy $i$; $\eta_i$ – przekształcony składnik losowy; $\varphi(P_i)$ – gęstość $N(0,1)$ w punkcie $\Phi^{-1}(P_i)$.
- **Co mówi ten wzór:** częstość z grupy liczącej $n_i$ elementów ma wariancję jak proporcja z próby: $P(1-P)/n$. Po przekształceniu (probit, logit) wariancja zmienia się zgodnie z metodą delta ([W4](#wyklad-04-wzory)): dzielimy przez kwadrat pochodnej przekształcenia. Wariancje **różnią się między grupami** → heteroskedastyczność → trzeba ważyć (UMNK).
- **Przykład liczbowy:** grupa 1 z przykładu: $n = 500$, $P = 0{,}12$. Logit: $\text{War} = 1/(500 \cdot 0{,}12 \cdot 0{,}88) = 1/52{,}8 = 0{,}0189$. LPM: $0{,}12 \cdot 0{,}88/500 = 0{,}000211$.
- **Kiedy stosować:** w praktyce $P_i$ zastępuje się częstością empiryczną (lub wartością teoretyczną z wstępnego KMNK).

#### 8. Estymacja UMNK (uogólniona MNK) dla danych pogrupowanych

$$
\mathbf b = (\mathbf X'\mathbf W^{-1}\mathbf X)^{-1}\mathbf X'\mathbf W^{-1}\mathbf v
$$

- **Oznaczenia:** $\mathbf v$ – wektor $[M \times 1]$ probitów, logitów lub prawdopodobieństw (z KMNK); $\mathbf W$ – diagonalna macierz $[M \times M]$ – ocena macierzy kowariancji składników losowych (na przekątnej wariancje z wzoru 7); $\mathbf X$ – macierz zmiennych objaśniających $[M \times K]$.
- **Co mówi ten wzór:** to MNK z wagami: grupy o mniejszej wariancji (dużo obserwacji, $P$ bliżej 0,5 w logicie) dostają większą wagę $1/w_i$. Gdy $\mathbf W = \mathbf I$, wzór sprowadza się do zwykłej MNK z [W4](#wyklad-04-wzory).
- **Przykład liczbowy:** pełne obliczenie – [Zadanie A](#wyklad-06-przyklady).
- **Kiedy stosować:** dane w postaci szeregów rozdzielczych (grupy z częstościami). Dla danych indywidualnych 0/1 stosuje się metodę największej wiarygodności (MNW) *(uzupełnienie spoza wykładu – na slajdach wiarygodność pojawia się tylko przy pseudo-$R^2$ i teście LR)*.

#### 9. Interpretacja skłonnościowa

$$
Y^* = \mathbf x\boldsymbol\beta + \xi, \qquad Y = 1 \text{ gdy } Y^* > 0, \quad Y = 0 \text{ gdy } Y^* \le 0
$$

$$
\Pr(Y = 1) = \Pr(Y^* > 0) = \Pr(\mathbf x\boldsymbol\beta + \xi > 0) = \Pr(-\mathbf x\boldsymbol\beta < \xi) \overset{\text{symetria}}{=} \Pr(\xi < \mathbf x\boldsymbol\beta) = F(\mathbf x\boldsymbol\beta)
$$

- **Komentarz:** ostatnia równość korzysta z symetrii rozkładu $\xi$: prawdopodobieństwo, że $\xi$ jest większe od $-a$, równa się prawdopodobieństwu, że jest mniejsze od $a$.
- **Co mówi ten wzór:** model logit/probit da się wyprowadzić z „ukrytej regresji liniowej” skłonności, której obserwujemy tylko znak.
- **Przykład liczbowy:** probit, $\mathbf x\boldsymbol\beta = 0{,}5$: $\Pr(Y = 1) = \Phi(0{,}5) = 0{,}691$.

#### 10. Szansa i powrót z logitu do prawdopodobieństwa

$$
\ln\frac{P_1}{1 - P_1} = \mathbf x\boldsymbol\beta \quad\Longleftrightarrow\quad \frac{P_1}{1 - P_1} = e^{\mathbf x\boldsymbol\beta}
\quad\Longleftrightarrow\quad \hat p = \frac{e^{\hat L}}{1 + e^{\hat L}}
$$

- **Oznaczenia:** $\hat L$ – teoretyczny (oszacowany) logit; $\hat p$ – prawdopodobieństwo teoretyczne.
- **Co mówi ten wzór:** model liniowy jest dla **log-szansy**; prawdopodobieństwo odzyskujemy funkcją logistyczną.
- **Przykład liczbowy (z wykładu):** dochód 300 zł, $\hat L = -2{,}081$: szansa $e^{-2{,}081} = 0{,}124$; $\hat p = e^{-2{,}08}/(1 + e^{-2{,}08}) = 0{,}11$.
- **Iloraz szans** *(uzupełnienie spoza wykładu)*: wzrost $x_k$ o jednostkę mnoży szansę przez $e^{\beta_k}$. W przykładzie $e^{-0{,}001806 \cdot 100} = 0{,}835$ – każde dodatkowe 100 zł dochodu zmniejsza szansę niespłacenia o ok. 16,5%.

#### 11. Tempo zmiany prawdopodobieństwa (efekt krańcowy) w logicie

$$
PW_1 = \frac{\partial P_1}{\partial x_1} = P_1\,\beta_1\,(1 - P_1), \qquad \frac{PW_1}{PW_2} = \frac{\beta_1}{\beta_2}
$$

- **Oznaczenia:** $PW_k$ – efekt krańcowy zmiennej $x_k$; $\beta_k$ – parametr przy $x_k$.
- **Skąd się bierze** *(uzupełnienie spoza wykładu)*: pochodna funkcji logistycznej $\Lambda(z) = 1/(1 + e^{-z})$ to $\Lambda(z)(1 - \Lambda(z))$; z reguły łańcuchowej $\partial P/\partial x_1 = \Lambda(1-\Lambda)\cdot\beta_1$.
- **Co mówi ten wzór:** efekt zależy od punktu: przy $P = 0{,}5$ jest największy ($\beta_1/4$), przy $P$ bliskim 0 lub 1 – bliski zera. Stosunek efektów dwóch zmiennych jest stały i równy stosunkowi parametrów.
- **Przykład liczbowy (z wykładu):** $P_1 = 0{,}34$, $b_1 = 1{,}8$: $PW_1 = 0{,}34 \cdot 1{,}8 \cdot 0{,}66 = 0{,}404 \approx 0{,}4$ – wzrost $x_1$ o jednostkę podnosi prawdopodobieństwo o ok. 0,4 (40 pkt proc.) – *uwaga: to przybliżenie liniowe, przy tak dużym efekcie rzeczywista zmiana dla skoku o całą jednostkę będzie mniejsza*.
- **Maksymalna zmiana prawdopodobieństwa** *(uzupełnienie – odpowiedź na pkt c) przykładu)*: $\max PW_1 = \beta_1/4$, osiągane przy $P_1 = 0{,}5$.

#### 12. Pseudo-$R^2$ McFaddena i test ilorazu wiarygodności

$$
\text{pseudo } R^2 = 1 - \frac{L(F)}{L(R)}
$$

$$
LR = -2\{L(R) - L(F)\}, \qquad \text{odrzucamy } H_0, \text{ gdy } LR > \chi^2(r)
$$

- **Oznaczenia:** $L(F)$ – logarytm funkcji wiarygodności pełnego modelu; $L(R)$ – logarytm wiarygodności modelu tylko z wyrazem wolnym; $r$ – liczba restrykcji (zmiennych pominiętych w modelu $R$); $\chi^2(r)$ – wartość krytyczna rozkładu chi-kwadrat o $r$ stopniach swobody.
- **Co mówi ten wzór:** oba logarytmy są ujemne; im lepszy model, tym $L(F)$ bliższe 0, iloraz mniejszy, pseudo-$R^2$ większe. Test LR: $H_0$ – wszystkie zmienne (poza stałą) są nieistotne.
- **Przykład liczbowy** *(własny)*: $L(F) = -120$, $L(R) = -150$, $r = 2$. Pseudo-$R^2 = 1 - 120/150 = 0{,}20$. $LR = -2(-150 + 120) = 60 > \chi^2_{0{,}05}(2) = 5{,}99$ → zmienne łącznie istotne.
- **Kiedy stosować / uwaga:** pseudo-$R^2$ jest zwykle znacznie niższe niż klasyczne $R^2$ – wartości 0,2–0,4 uważa się często za dobre dopasowanie *(uzupełnienie spoza wykładu)*. Istotność pojedynczych parametrów – statystyka $t$ (asymptotycznie $z$).

#### 13. Tablica trafności i współczynnik $\phi$ Yule'a

| | zaobs. 0 | zaobs. 1 | razem |
|---|---|---|---|
| **progn. 0** | $n_{00}$ | $n_{01}$ | $n_{00} + n_{01}$ |
| **progn. 1** | $n_{10}$ | $n_{11}$ | $n_{10} + n_{11}$ |
| **razem** | $n_{00} + n_{10}$ | $n_{01} + n_{11}$ | |

Prognoza $\hat y = 1$, gdy $P_1 > 0{,}5$ (próg arbitralny).

$$
\phi = \frac{n_{00}n_{11} - n_{01}n_{10}}{\sqrt{(n_{00} + n_{01})(n_{00} + n_{10})(n_{01} + n_{11})(n_{10} + n_{11})}}
$$

- **Oznaczenia:** $n_{ab}$ – liczba obserwacji z prognozą $a$ i rzeczywistą wartością $b$.
- **Co mówi ten wzór:** to korelacja między prognozą 0/1 a rzeczywistością 0/1; $\phi = 1$ – doskonała zgodność, $0$ – brak związku, ujemne – model „myli się systematycznie”.
- **Przykład liczbowy** *(własny)*: $n_{00} = 50$, $n_{01} = 10$, $n_{10} = 5$, $n_{11} = 35$. Licznik: $50 \cdot 35 - 10 \cdot 5 = 1700$. Mianownik: $\sqrt{60 \cdot 55 \cdot 45 \cdot 40} = \sqrt{5\,940\,000} = 2437{,}2$. $\phi = 0{,}70$ – silna zgodność; trafnie zaklasyfikowano $85/100 = 85\%$.
- **Kiedy stosować / pułapka:** przy rzadkich zdarzeniach (np. 3% niespłaconych kredytów) prawie wszystkie $P_1 < 0{,}5$, więc model „przewiduje same zera” i ma 97% trafności, a jest bezużyteczny. Wtedy lepiej obniżyć próg (np. do udziału jedynek w próbie) *(uzupełnienie spoza wykładu)*.

### Przykłady praktyczne <a id="wyklad-06-przyklady"></a>

#### Zadanie A – niespłacane kredyty a dochód (przykład z wykładu, „ze skryptu”)

W banku zaobserwowano, że częstość niespłacania kredytów konsumpcyjnych zależy od dochodu na członka rodziny. Dane w 5 grupach dochodowych:

| Lp. | Dochód na osobę (zł) | Liczba kredytów $n_i$ | Częstość niespłacania $\mathcal P_i$ |
|---|---|---|---|
| 1 | 300 | 500 | 0,12 |
| 2 | 600 | 1000 | 0,07 |
| 3 | 800 | 1200 | 0,04 |
| 4 | 1000 | 800 | 0,03 |
| 5 | 1500 | 700 | 0,02 |

Polecenia: a) dopasuj liniowy, probitowy i logitowy model prawdopodobieństwa; b) zbadaj dopasowanie i wskaż preferowany model; c) zbadaj maksymalną zmianę prawdopodobieństwa w modelu logitowym. Na slajdach rozwiązano wariant **logitowy**.

**Krok 1 – logity empiryczne** $v_i = \ln\frac{\mathcal P_i}{1 - \mathcal P_i}$:

| grupa | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $v_i$ | $\ln\frac{0{,}12}{0{,}88} = -1{,}992$ | $-2{,}587$ | $-3{,}178$ | $-3{,}476$ | $-3{,}892$ |

**Krok 2 – macierz $\mathbf W$** (wariancje logitów $w_i = 1/(n_i\mathcal P_i(1 - \mathcal P_i))$) i jej odwrotność:

| grupa | $n_i\mathcal P_i(1-\mathcal P_i)$ = element $\mathbf W^{-1}$ | $w_i$ |
|---|---|---|
| 1 | $500 \cdot 0{,}12 \cdot 0{,}88 = 52{,}8$ | 0,0189 |
| 2 | $1000 \cdot 0{,}07 \cdot 0{,}93 = 65{,}1$ | 0,0154 |
| 3 | $1200 \cdot 0{,}04 \cdot 0{,}96 = 46{,}08$ | 0,0217 |
| 4 | $800 \cdot 0{,}03 \cdot 0{,}97 = 23{,}28$ | 0,0430 |
| 5 | $700 \cdot 0{,}02 \cdot 0{,}98 = 13{,}72$ | 0,0729 |

Grupa 2 (dużo kredytów) ma największą wagę, grupa 5 (mało kredytów, rzadkie zdarzenie) – najmniejszą.

**Krok 3 – UMNK.** Macierz $\mathbf X$ ma kolumny (dochód, 1). Obliczamy:

$$
\mathbf X'\mathbf W^{-1}\mathbf X = \begin{bmatrix} \sum w_i^{-1}x_i^2 & \sum w_i^{-1}x_i \\ \sum w_i^{-1}x_i & \sum w_i^{-1} \end{bmatrix} = \begin{bmatrix} 111\,829\,200 & 135\,624 \\ 135\,624 & 200{,}98 \end{bmatrix}
$$

$$
\mathbf X'\mathbf W^{-1}\mathbf v = \begin{bmatrix} \sum w_i^{-1}x_i v_i \\ \sum w_i^{-1}v_i \end{bmatrix} = \begin{bmatrix} -410\,769 \\ -554{,}36 \end{bmatrix}
$$

Np. $\sum w_i^{-1} = 52{,}8 + 65{,}1 + 46{,}08 + 23{,}28 + 13{,}72 = 200{,}98$. Po odwróceniu macierzy $2 \times 2$ i przemnożeniu:

$$
\mathbf b = \begin{bmatrix} b_1 \\ b_0 \end{bmatrix} = \begin{bmatrix} -0{,}001806 \\ -1{,}5394 \end{bmatrix}
\qquad\Rightarrow\qquad \hat L = -1{,}5394 - 0{,}001806 \cdot \text{dochód}
$$

**Krok 4 – wartości teoretyczne i dopasowanie:**

| dochód | logit teoret. $\hat L$ | $\hat p$ | częstość emp. | reszta$^2$ |
|---|---|---|---|---|
| 300 | −2,081 | 0,1109 | 0,12 | 0,0000823 |
| 600 | −2,623 | 0,0677 | 0,07 | 0,0000055 |
| 800 | −2,984 | 0,0481 | 0,04 | 0,0000662 |
| 1000 | −3,346 | 0,0340 | 0,03 | 0,0000163 |
| 1500 | −4,249 | 0,0141 | 0,02 | 0,0000350 |

Np. dochód 300: $\hat L = -1{,}5394 - 0{,}5418 = -2{,}081$; $\hat p = e^{-2{,}08}/(1 + e^{-2{,}08}) = 0{,}11$.

$OSK$ (ogólna suma kwadratów odchyleń częstości od średniej) $= 0{,}00652$; $SKR$ (suma kwadratów reszt) $= 0{,}000205$; $R^2 = 1 - 0{,}000205/0{,}00652 = 0{,}9685$ – model bardzo dobrze odtwarza częstości.

**Krok 5 – interpretacja:**
- znak $b_1 < 0$: wyższy dochód → niższe prawdopodobieństwo niespłacenia;
- szansa niespłacenia przy dochodzie 300 zł: $e^{-2{,}081} = 0{,}124$;
- efekty krańcowe $PW_1 = \hat p(1 - \hat p)b_1$ (slajd 26):

| dochód | 300 | 600 | 800 | 1000 | 1500 |
|---|---|---|---|---|---|
| $\hat p$ | 0,1109 | 0,0677 | 0,0481 | 0,0340 | 0,0141 |
| $PW_1$ | −0,000178 | −0,000114 | −0,0000828 | −0,0000594 | −0,0000251 |

  Przy dochodzie 300 zł wzrost dochodu o 1 zł obniża prawdopodobieństwo niespłacenia o 0,000178, czyli o 100 zł – o ok. 1,8 pkt proc. Przy 1500 zł ten sam wzrost daje już tylko ok. 0,25 pkt proc. – efekt słabnie.
- **c) maksymalna zmiana** *(uzupełnienie – brak rozwiązania na slajdach)*: $|PW_1|_{\max} = |b_1|/4 = 0{,}000452$ na 1 zł (ok. 4,5 pkt proc. na 100 zł), osiągane przy $\hat p = 0{,}5$, tj. $\hat L = 0$ → dochód $= -1{,}5394/0{,}001806 \approx -852$ zł – poza zakresem danych. W realnym zakresie dochodów największy efekt jest przy najniższym dochodzie (300 zł).

**Krok 6 – prognoza** *(własna)*: dla dochodu 1200 zł: $\hat L = -1{,}5394 - 2{,}167 = -3{,}707$; $\hat p = 1/(1 + e^{3{,}707}) = 0{,}024$ – ok. 2,4% kredytów nie zostanie spłaconych.

> ⚠️ Do sprawdzenia: slajdy zawierają rozwiązanie tylko dla wariantu logitowego. Warianty liniowy i probitowy (pkt a) oraz porównanie modeli (pkt b) prawdopodobnie były na ćwiczeniach lub w skrypcie – procedura jest identyczna, zmienia się tylko $\mathbf v$ (częstości lub probity) i $\mathbf W$ (wzór 7).

### Powiązania

- **[W4](#wyklad-04):** MNK w zapisie macierzowym, metoda delta (wariancja po przekształceniu), model wykładniczy/logarytmiczny – logit to „regresja dla log-szansy”.
- **[W6b – model tobitowy](#wyklad-06b):** to samo podejście ze zmienną ukrytą, ale dla zmiennej ciągłej ocenzurowanej (np. dywidenda ≥ 0).
- **[W5](#wyklad-05):** zmienne zero-jedynkowe jako zmienne **objaśniające**; tu zmienna 0/1 jest zmienną **objaśnianą**.
- **[Wprowadzenie](#wstep-rozklady):** rozkład normalny, dystrybuanta, kwantyle; [testy](#wstep-testy); logarytmy i funkcja wykładnicza w [matematyce pomocniczej](#wstep-matematyka).
- **Ekonomia/finanse:** scoring kredytowy, prognozowanie upadłości, wybór konsumenta (mikroekonomia).

### Pytania kontrolne

1. Jakie są dwie główne wady liniowego modelu prawdopodobieństwa?
2. W modelu logitowym $\mathbf x\boldsymbol\beta = 0{,}4$. Oblicz prawdopodobieństwo i szansę.
3. Dlaczego nie interpretuje się wprost wielkości współczynników logitu/probitu, a znak – tak?
4. W logicie $\beta_1 = 0{,}8$, $\hat P = 0{,}9$. Oblicz efekt krańcowy. Ile wynosiłby przy $\hat P = 0{,}5$?
5. W probicie oszacowano $\beta = 0{,}5$. Jakiego mniej więcej współczynnika spodziewasz się w logicie?
6. Dlaczego w przykładzie bankowym grupa 5 dostaje najmniejszą wagę w UMNK?

<details><summary>Odpowiedzi</summary>

1. Prawdopodobieństwa teoretyczne mogą wyjść poza $[0;1]$; składnik losowy jest heteroskedastyczny (wariancja $P(1-P)/n$ zależy od $P$). Dodatkowo efekt krańcowy jest stały, co dla prawdopodobieństw jest nierealistyczne.
2. $P = 1/(1 + e^{-0{,}4}) = 1/(1 + 0{,}670) = 0{,}599$; szansa $= e^{0{,}4} = 1{,}49$.
3. Bo skala parametrów zależy od przyjętej (umownej) wariancji składnika losowego i od wybranej dystrybuanty (logit ≈ 1,6 × probit), a wpływ na $P$ zależy od punktu. Znak nie zależy od skali i mówi o kierunku wpływu, bo $F$ jest rosnąca.
4. $0{,}9 \cdot 0{,}8 \cdot 0{,}1 = 0{,}072$; przy $P = 0{,}5$: $0{,}8/4 = 0{,}2$ (maksimum).
5. Około $1{,}6 \cdot 0{,}5 = 0{,}8$.
6. Bo wariancja logitu $1/(nP(1-P))$ jest tam największa: mało kredytów ($n = 700$) i bardzo rzadkie zdarzenie ($P = 0{,}02$), więc $nP(1-P) = 13{,}72$ jest małe – częstość jest najmniej wiarygodna.

</details>

---

## Wykład 6b – Model tobitowy: zmienne ocenzurowane <a id="wyklad-06b"></a>

**Źródło:** `W06.b_tobit.pdf` · **Przedmiot/dziedzina:** Prognozowanie i symulacje – ekonometria zmiennych ograniczonych – dr Przemysław Garsztka, UEP · **Data dodania:** 2026-12-05

### W skrócie

Uzupełnienie [W6](#wyklad-06). Zmienna objaśniana jest tu ciągła, ale **widzimy ją tylko w pewnym przedziale** – poza nim obserwujemy jedynie wartość brzegową (np. 0 zamiast wartości ujemnych). Typowe przykłady: wydatki na dany produkt (wielu ludzi wydaje dokładnie 0), wielkość przydziału akcji (ograniczona limitem emitenta), czas oglądania TV w przedziale 0–10 h. Klasyczna MNK na takich danych daje **obciążone** oszacowania – „spłaszcza” zależność. **Model tobitowy** (Tobin, 1958) łączy regresję liniową dla zmiennej ukrytej z prawdopodobieństwem ocenzurowania i szacuje się go **metodą największej wiarygodności**. Wykład kończy się interpretacją przez trzy rodzaje efektów cząstkowych i poleceniami pakietu STATA.

### Kluczowe pojęcia <a id="wyklad-06b-pojecia"></a>

#### Zmienna ocenzurowana (censored variable)
- **Definicja (ze slajdu):** zmienną nazywamy ocenzurowaną, gdy obserwujemy jej wartości jedynie w pewnym przedziale $[a, b]$; dla wartości poza nim widzimy tylko wartości brzegowe $a$ lub $b$. Zakładamy istnienie ciągłej zmiennej $\Upsilon$ (ukrytej), której w pełni nie obserwujemy.
- **Po ludzku:** termometr, który pokazuje tylko do 50°C – przy 60°C też pokaże 50. Wiemy, że „było co najmniej 50”, ale nie wiemy ile.
- **Przykład z wykładu:** zakup akcji na rynku pierwotnym – przy nadmiernym popycie wielkość pakietu wynika z limitu narzuconego przez emitenta, a nie z tego, ile inwestor chciał kupić.
- **Kiedy się pojawia:**
  - dane **celowo** zbierane w postaci ocenzurowanej – mniejszy błąd pomiaru niż przy pytaniu otwartym, mniej bezpośrednie pytanie o drażliwe sprawy (np. dochód w ankiecie: „proszę wskazać przedział”, a najwyższy przedział jest otwarty: „powyżej 20 000 zł”);
  - **rozwiązania brzegowe** (corner solutions) – formalnie nie są to zmienne ocenzurowane, ale używa się tych samych modeli, np. **wydatki na leki** (wiele osób wydaje 0, bo nie choruje – zero to prawdziwa decyzja, a nie „ukryta wartość ujemna”);
  - **zmienne ograniczone** – naturalny przykład (dywidenda ≥ 0, z [W6](#wyklad-06-pojecia)).

#### Cenzurowanie a obcięcie próby (truncation)
- **Cenzurowanie:** obserwacja **jest** w próbie, znamy jej $x$, ale zamiast prawdziwego $y$ widzimy wartość brzegową.
- **Obcięcie próby:** dla pewnych wartości zmiennej objaśnianej **nie mamy w ogóle obserwacji** – po prostu ich nie ma.
- **Przykład z życia:** badanie dochodów: jeśli osoby zarabiające powyżej 20 tys. zł zaznaczają „20 000+”, dane są ocenzurowane; jeśli ankietę rozesłano tylko do osób z dochodem poniżej 20 tys., próba jest obcięta.
- **Uwaga / typowy błąd:** to różne problemy i wymagają innych modeli (model tobitowy dotyczy cenzurowania; dla obcięcia stosuje się regresję uciętą – *uzupełnienie spoza wykładu*).

#### Dlaczego KMNK nie działa (wykresy ze slajdów 4–5)
- **Cenzurowanie górne/prawostronne (slajd 4):** dane wygenerowano z $y^* = 2x + 4 + u$, ale obserwowane $y$ obcięto na poziomie 15. Na osi poziomej $x$ (0–8), na pionowej $Y$ i $Y^*$. Dla $x > 5{,}5$ obserwowane punkty leżą na poziomej linii $y = 15$, a zmienna ukryta rośnie dalej (do ok. 22). Prosta KMNK dla $y$: $\hat y = 1{,}5674x + 4{,}9851$ ($R^2 = 0{,}88$) – **nachylenie zaniżone** (1,57 zamiast 2), stała zawyżona.
- **Cenzurowanie dolne/lewostronne (slajd 5):** $y^* = 2x - 5 + u$, obserwowane $y = \max(0, y^*)$. Dla $x < 2{,}5$ obserwujemy same zera, a zmienna ukryta schodzi do −6. KMNK: $\hat y = 1{,}4979x - 2{,}2438$ ($R^2 = 0{,}89$) – znów **nachylenie zaniżone** (1,50 zamiast 2).
- **Po ludzku:** ocenzurowane punkty „przyciągają” linię do poziomu granicy, więc spłaszczają zależność. Wysokie $R^2$ nie ratuje sytuacji – model dobrze dopasowuje się do zniekształconych danych, ale źle opisuje prawdziwy mechanizm.

#### Model tobitowy (Tobit model)
- **Definicja:** podstawowy model dla zmiennych ocenzurowanych, uogólnienie regresji liniowej: zmienna ukryta $y^* = \mathbf x'\boldsymbol\beta + u$, $u \sim N(0, \sigma^2)$, a obserwujemy $y = \max(a, y^*)$.
- **Po ludzku:** „połówka probitu + połówka regresji”: dla obserwacji na granicy model pyta „jakie było prawdopodobieństwo, że ukryta wartość była poniżej granicy?” (jak probit), a dla pozostałych – „jak dobrze regresja tłumaczy tę wartość?” (jak zwykła regresja z rozkładem normalnym).
- **Interpretacja parametrów:**
  - przy **prawdziwym cenzurowaniu** (zmienna ukryta istnieje, np. chęć zakupu akcji) parametry $\boldsymbol\beta$ mają standardową interpretację – wpływ na $y^*$;
  - przy **rozwiązaniu brzegowym** (wydatki na leki) zmienna ukryta nie ma interpretacji ekonomicznej – „ujemne wydatki” nic nie znaczą;
  - dlatego ciekawsze są **efekty cząstkowe** (poniżej).

#### Trzy typy efektów cząstkowych (marginal effects)
1. wpływ zmiennej objaśniającej na **prawdopodobieństwo nieocenzurowania** zmiennej zależnej ($P(y > a \mid x)$);
2. wpływ na **warunkową wartość oczekiwaną** – dla obserwacji powyżej progu ($E(y \mid y > a; x)$);
3. wpływ na **bezwarunkową wartość oczekiwaną** zmiennej zależnej ($E(y \mid x)$).
- **Przykład z życia (wydatki na leki, $a = 0$):** wzrost wieku o rok (1) zwiększa szansę, że ktoś w ogóle kupi leki; (2) zwiększa wydatki tych, którzy już kupują; (3) łączny efekt na przeciętne wydatki w populacji – suma obu kanałów.

#### Kiedy stosować model tobitowy (uwagi końcowe)
- Różnica między MNK a MNW-Tobit **zależy od prawdopodobieństwa ocenzurowania**; gdy jest ono bliskie 0, oszacowania praktycznie się nie różnią.
- Literatura sugeruje stosowanie modelu Tobit, gdy ocenzurowaniu podlega **25–75% obserwacji**.

### Wzory <a id="wyklad-06b-wzory"></a>

#### 1. Zmienna ocenzurowana w przedziale $[a, b]$

$$
Y = \begin{cases} \Upsilon, & \Upsilon \in (a, b),\\ a, & \Upsilon \le a,\\ b, & \Upsilon \ge b. \end{cases}
$$

- **Oznaczenia:** $\Upsilon$ – zmienna ukryta (ciągła, nieobserwowana w pełni); $Y$ – zmienna obserwowana; $a$, $b$ – granice cenzurowania.
- **Co mówi ten wzór:** wewnątrz przedziału widzimy prawdę, poza nim – tylko granicę. Zapis jak przy funkcji wskaźnikowej w modelach binarnych ([W6](#wyklad-06-wzory)).
- **Przykład liczbowy:** $[a, b] = [0, 10]$ (godziny TV dziennie). $\Upsilon = 3{,}5$ → $Y = 3{,}5$; $\Upsilon = -1$ → $Y = 0$; $\Upsilon = 12$ → $Y = 10$.

> ⚠️ Do sprawdzenia: na slajdzie 2 pierwszy warunek zapisano $\Upsilon \in [a, b]$, a kolejne $\Upsilon \le a$, $\Upsilon \ge b$ – przedziały się nakładają w punktach brzegowych. Dla zmiennej ciągłej nie ma to znaczenia (prawdopodobieństwo trafienia dokładnie w $a$ wynosi 0).

#### 2. Ogólna notacja modelu tobitowego (cenzurowanie dolne w $a$)

$$
y_i = \begin{cases} y_i^*, & y_i^* > a,\\ a, & y_i^* \le a \end{cases} \qquad\Longleftrightarrow\qquad y_i = \max(a, y_i^*)
$$

$$
y_i^* = \mathbf x_i'\boldsymbol\beta + u_i, \qquad u_i \mid \mathbf x \sim N(0, \sigma^2)
$$

- **Oznaczenia:** $y_i^*$ – zmienna ukryta; $\mathbf x_i$ – wektor zmiennych objaśniających; $\sigma$ – odchylenie standardowe składnika losowego (szacowane razem z $\boldsymbol\beta$).
- **Co mówi ten wzór:** $y$ przyjmuje albo wartość $a$ (z pewnym prawdopodobieństwem – rozkład ma „masę” w punkcie $a$), albo wartość $y^*$ (wtedy jej rozkład opisuje gęstość normalna). Rozkład $y$ jest więc mieszany: dyskretno-ciągły.

#### 3. Prawdopodobieństwa i gęstość dla cenzurowania w zerze, $[0, \infty)$

$$
\Pr(y_i = 0 \mid X) = \Pr(\Upsilon \le 0) = \Pr(\varepsilon_i < -X_i\beta) = 1 - \Phi\left(\frac{X_i\beta}{\sigma}\right) \qquad \text{dla } y_i = 0
$$

$$
\text{gęstość: } \ \frac{1}{\sigma}\,\phi\left(\frac{y_i - X_i\beta}{\sigma}\right) \qquad \text{dla } y_i > 0
$$

- **Oznaczenia:** $\Phi$ – dystrybuanta, $\phi$ – gęstość standardowego rozkładu normalnego.
- **Wyprowadzenie (slajd 10):** $P(y = 0 \mid x) = P(y^* \le 0 \mid x) = P(x\beta + u \le 0 \mid x) = P(u \le -x\beta \mid x) = P\left(\frac{u}{\sigma} \le \frac{-x\beta}{\sigma}\right) = \Phi\left(-\frac{x\beta}{\sigma}\right) = 1 - \Phi\left(\frac{x\beta}{\sigma}\right)$. Kroki: definicja $y^*$ → przeniesienie $x\beta$ → standaryzacja ($u/\sigma \sim N(0,1)$) → symetria rozkładu normalnego.
- **Co mówi ten wzór:** im większe $x\beta$ w stosunku do $\sigma$, tym mniejsze prawdopodobieństwo, że obserwacja „utknie” na zerze.
- **Przykład liczbowy:** $x\beta = 2$, $\sigma = 4$: $P(y = 0) = 1 - \Phi(0{,}5) = 1 - 0{,}691 = 0{,}309$ – co trzecia obserwacja o takich cechach to zero. Gęstość dla zaobserwowanego $y = 5$: $\frac14\phi\left(\frac{5 - 2}{4}\right) = \frac14\phi(0{,}75) = \frac14 \cdot 0{,}301 = 0{,}075$.

> ⚠️ Do sprawdzenia: slajd 6 zapisuje drugą część jako „$\Pr(y_i > 0 \mid X) = \Pr(y_i \mid X) = \frac1\sigma\phi(\cdot)$”. To skrót myślowy – dla $y_i > 0$ chodzi o **gęstość** rozkładu w punkcie $y_i$, a nie o prawdopodobieństwo, że $y_i > 0$ (to wynosi $\Phi(X_i\beta/\sigma)$).

#### 4. Funkcja wiarygodności

Dla cenzurowania $[0, \infty)$:

$$
L(\beta, \sigma) = \prod_{i=1}^{N}\left[\frac{1}{\sigma}\phi\left(\frac{y_i - X_i\beta}{\sigma}\right)\right]^{I_{y_i}}\left[1 - \Phi\left(\frac{X_i\beta}{\sigma}\right)\right]^{1 - I_{y_i}}, \qquad I_{y_i} = \begin{cases} 1, & y_i > 0,\\ 0, & y_i \le 0. \end{cases}
$$

Dla cenzurowania $[a, \infty)$:

$$
L(\beta, \sigma) = \prod_{i=1}^{N}\left[\frac{1}{\sigma}\phi\left(\frac{y_i - X_i\beta}{\sigma}\right)\right]^{I_{y_i}}\left[1 - \Phi\left(\frac{X_i\beta - a}{\sigma}\right)\right]^{1 - I_{y_i}}, \qquad I_{y_i} = \begin{cases} 1, & y_i > a,\\ 0, & y_i \le a. \end{cases}
$$

- **Oznaczenia:** $N$ – liczba obserwacji; $I_{y_i}$ – wskaźnik obserwacji nieocenzurowanej.
- **Co mówi ten wzór:** iloczyn „wkładów” wszystkich obserwacji: wykładnik $I$ „wybiera” właściwy czynnik – obserwacja nieocenzurowana wnosi gęstość (jak w regresji), ocenzurowana – prawdopodobieństwo ocenzurowania (jak w probicie). MNW szuka $\beta$, $\sigma$ maksymalizujących $L$ (w praktyce $\ln L$ – iloczyn zamienia się w sumę).
- **Przykład liczbowy** *(własny)*: dwie obserwacje, $X\beta = 2$, $\sigma = 4$: jedna z $y = 0$, druga z $y = 5$. $L = 0{,}309 \cdot 0{,}075 = 0{,}0232$; $\ln L = \ln 0{,}309 + \ln 0{,}075 = -1{,}174 - 2{,}590 = -3{,}764$.
- **Kiedy stosować:** zawsze przy szacowaniu Tobita; brak wzoru jawnego – optymalizacja numeryczna (pakiety statystyczne).

#### 5. Trzy pytania modelu tobitowego i wartość oczekiwana

$$
\text{a) } P(y = a \mid x), \qquad P(y > a \mid x) = 1 - P(y = a \mid x)
$$

$$
\text{b) } E(y \mid y > a;\ x)
$$

$$
\text{c) } E(y \mid x) = P(y = a \mid x)\cdot a + P(y > a \mid x)\cdot E(y \mid y > a;\ x)
$$

Dla $a = 0$:

$$
E(y \mid x) = 0 + P(y > 0 \mid x)\cdot E(y \mid y > 0;\ x)
$$

- **Co mówi ten wzór:** średnia bezwarunkowa to średnia ważona dwóch „światów”: obserwacje na granicy (wartość $a$) i powyżej granicy (ich średnia warunkowa). To wzór na prawdopodobieństwo całkowite dla wartości oczekiwanej.
- **Wzory jawne dla $a = 0$** *(uzupełnienie spoza wykładu – slajdy zatrzymują się na $P(y = 0 \mid x)$)*:

$$
P(y > 0 \mid x) = \Phi\left(\frac{x\beta}{\sigma}\right), \qquad
E(y \mid y > 0;\ x) = x\beta + \sigma\,\lambda\left(\frac{x\beta}{\sigma}\right), \qquad \lambda(z) = \frac{\phi(z)}{\Phi(z)}
$$

$$
E(y \mid x) = \Phi\left(\frac{x\beta}{\sigma}\right)x\beta + \sigma\,\phi\left(\frac{x\beta}{\sigma}\right)
$$

  $\lambda(z)$ to tzw. **odwrotny iloraz Millsa** (inverse Mills ratio) – „premia” za to, że patrzymy tylko na obserwacje, które przekroczyły próg.
- **Przykład liczbowy:** $x\beta = 2$, $\sigma = 4$, $z = 0{,}5$: $\Phi(0{,}5) = 0{,}691$, $\phi(0{,}5) = 0{,}352$, $\lambda = 0{,}509$.
  - a) $P(y = 0) = 0{,}309$, $P(y > 0) = 0{,}691$;
  - b) $E(y \mid y > 0) = 2 + 4 \cdot 0{,}509 = 4{,}04$ – osoby z dodatnimi wartościami mają średnio 4,04 (więcej niż $x\beta = 2$, bo „odcięliśmy” dolną część rozkładu);
  - c) $E(y) = 0{,}309 \cdot 0 + 0{,}691 \cdot 4{,}04 = 2{,}79$ (sprawdzenie drugim wzorem: $0{,}691 \cdot 2 + 4 \cdot 0{,}352 = 1{,}383 + 1{,}408 = 2{,}79$ ✓).
  
  Uwaga: $E(y) = 2{,}79 > x\beta = 2$, bo ujemne wartości ukryte zamieniono na zero.
- **Efekty cząstkowe dla $a = 0$** *(uzupełnienie spoza wykładu)*: $\frac{\partial E(y \mid x)}{\partial x_k} = \Phi\left(\frac{x\beta}{\sigma}\right)\beta_k$ – efekt na średnią bezwarunkową to parametr przemnożony przez prawdopodobieństwo nieocenzurowania. W przykładzie: $0{,}691\,\beta_k$ – efekt jest o ok. 31% mniejszy niż $\beta_k$ (wpływ na zmienną ukrytą).

#### 6. Model tobitowy w STATA (slajd 12)

Oszacowanie modelu – czas oglądania TV (h, ocenzurowany w przedziale [0, 10]) w zależności od wieku, wieku², płci, wykształcenia i zatrudnienia:

```stata
tobit tv_time age age_sqr male primary_educ below_medium_educ medium_educ high_educ is_working, ll(0) ul(10)
```

`ll(0)` – dolna granica cenzurowania (lower limit), `ul(10)` – górna (upper limit).

Efekty cząstkowe po oszacowaniu:

| Polecenie | Przewidywana miara | Uwzględnienie cenzurowania | Interpretacja efektu |
|---|---|---|---|
| `margins, dydx(*)` | zmienna zależna $y$ po cenzurowaniu | uwzględnia cenzurowanie (dla pełnego zakresu) | efekt na zaobserwowaną wartość $y$ |
| `margins, dydx(*) predict(e(0,10))` | $y$ po cenzurowaniu, ograniczona do $[0, 10]$ | uwzględnia cenzurowanie w podanym zakresie | efekt na wartość $y$ w przedziale $[0, 10]$ |
| `margins, dydx(*) predict(ystar(0,10))` | ukryta zmienna zależna $y^*$, ograniczona do $[0, 10]$ | nie uwzględnia cenzurowania, ale ogranicza zakres | efekt na teoretyczną wartość $y^*$ |
| `margins, dydx(*) predict(p(0,10))` | prawdopodobieństwo, że $y$ mieści się w $[0, 10]$ | uwzględnia cenzurowanie w podanym zakresie | wpływ na prawdopodobieństwo, że $y$ mieści się w zakresie |

> ⚠️ Do sprawdzenia: opisy w tabeli przepisano ze slajdu. W dokumentacji STATA `margins, dydx(*)` bez opcji `predict` domyślnie liczy efekt na liniową predykcję $x\beta$ (czyli na zmienną ukrytą), a `e(a,b)` – na wartość oczekiwaną warunkową $E(y \mid a < y < b)$, `ystar(a,b)` – na wartość oczekiwaną zmiennej ocenzurowanej $E(y^*_{[a,b]})$. Opisy na slajdzie mogą się różnić od dokumentacji – warto sprawdzić na ćwiczeniach.

### Przykłady praktyczne

#### Zadanie A – wydatki gospodarstw na leki *(przykład własny)*

Oszacowano model Tobit dla miesięcznych wydatków na leki (zł, cenzurowanie w 0): $y^* = -40 + 2\cdot\text{wiek} + u$, $\sigma = 50$. Rozważmy 45-latka.

1. $x\beta = -40 + 90 = 50$; $z = x\beta/\sigma = 1$.
2. $P(y = 0) = 1 - \Phi(1) = 1 - 0{,}841 = 0{,}159$ – ok. 16% 45-latków nie wydaje nic na leki.
3. $\lambda(1) = \phi(1)/\Phi(1) = 0{,}242/0{,}841 = 0{,}288$; $E(y \mid y > 0) = 50 + 50 \cdot 0{,}288 = 64{,}4$ zł – tyle przeciętnie wydają ci, którzy kupują.
4. $E(y) = 0{,}841 \cdot 64{,}4 = 54{,}2$ zł – przeciętne wydatki wszystkich 45-latków (prognoza).
5. Efekt wieku na średnią: $\Phi(1)\cdot 2 = 1{,}68$ zł na rok – mniej niż parametr 2, bo część osób i tak pozostaje na zerze.

Gdyby oszacować zwykłą MNK na tych danych, nachylenie byłoby zaniżone (jak na wykresie ze slajdu 5).

### Powiązania

- **[W6](#wyklad-06):** interpretacja skłonnościowa (zmienna ukryta $Y^*$) – w probicie widzimy tylko znak $Y^*$, w Tobicie widzimy wartość $Y^*$, o ile przekracza próg. Prawdopodobieństwo ocenzurowania to dokładnie część „probitowa” modelu; pseudo-$R^2$ i test LR stosuje się również tutaj.
- **[W4](#wyklad-04):** regresja liniowa i MNK – Tobit to jej uogólnienie; wykresy pokazują, kiedy MNK zawodzi (obciążenie).
- **[Wprowadzenie](#wstep-rozklady):** rozkład normalny, standaryzacja, dystrybuanta i gęstość; [wartość oczekiwana](#wstep-losowe).

### Pytania kontrolne

1. Czym różni się cenzurowanie od obcięcia próby? Podaj przykład każdego.
2. Dlaczego KMNK na danych ocenzurowanych zaniża nachylenie?
3. W jakim przypadku parametry $\beta$ Tobita mają bezpośrednią interpretację ekonomiczną, a w jakim nie?
4. $x\beta = 0$, $\sigma = 3$, cenzurowanie w zerze. Jakie jest $P(y = 0)$?
5. Kiedy literatura zaleca stosowanie modelu Tobit?

<details><summary>Odpowiedzi</summary>

1. Cenzurowanie – obserwacja jest w próbie, ale zamiast prawdziwej wartości widzimy granicę (np. dochód „powyżej 20 tys.”). Obcięcie – obserwacji spoza zakresu w ogóle nie ma w próbie (np. ankieta tylko wśród osób z dochodem poniżej 20 tys.).
2. Bo wartości, które w rzeczywistości byłyby bardziej skrajne (dalej od granicy), zastąpiono wartością graniczną – na krańcu zakresu $x$ obserwacje „leżą płasko”, co przyciąga prostą i spłaszcza ją.
3. Przy prawdziwym cenzurowaniu (zmienna ukryta istnieje, np. pożądana wielkość pakietu akcji) – $\beta$ to wpływ na tę zmienną. Przy rozwiązaniu brzegowym (np. wydatki na leki) zmienna ukryta nie ma sensu ekonomicznego, więc interpretujemy efekty cząstkowe.
4. $1 - \Phi(0) = 0{,}5$.
5. Gdy ocenzurowaniu podlega ok. 25–75% obserwacji; przy znikomym odsetku cenzurowania MNK i Tobit dają praktycznie to samo.

</details>

---

## Słowniczek pojęć <a id="slowniczek"></a>

- **Amplituda harmoniki** – maksymalne odchylenie fali sezonowej od poziomu; $A = \sqrt{p^2 + q^2}$. → [W5](#wyklad-05-wzory)
- **Autokorelacja** – korelacja zmiennej (np. błędów prognoz lub reszt) z jej własnymi wartościami z przeszłości. → [Wstęp](#wstep-szeregi)
- **Benchmark (punkt odniesienia)** – prosta metoda (np. naiwna), z którą porównuje się trafność bardziej złożonego modelu. → [W4](#wyklad-04-pojecia)
- **Błąd ex ante** – oczekiwana skala błędu prognozy, szacowana przed poznaniem realizacji (w regresji: $m^*_\tau$). → [W4](#wyklad-04-wzory)
- **Błąd I i II rodzaju** – odrzucenie prawdziwej hipotezy zerowej / nieodrzucenie fałszywej. → [Wstęp](#wstep-testy)
- **Błąd prognozy** – różnica między rzeczywistą wartością zmiennej a prognozą ($q = y - y^*$). → [W1](#wyklad-01)
- **Błąd prognozy ex post** – błąd liczony po fakcie, gdy rzeczywista wartość jest już znana (na prognozach wygasłych). → [W1](#wyklad-01)
- **Błąd standardowy (SE)** – odchylenie standardowe estymatora; dla średniej $s/\sqrt n$. → [Wstęp](#wstep-estymacja)
- **Cenzurowanie (zmienna ocenzurowana)** – obserwujemy wartość zmiennej tylko w przedziale $[a, b]$, poza nim widzimy tylko wartość brzegową. → [W6b](#wyklad-06b-pojecia)
- **Ceteris paribus** – „przy pozostałych warunkach niezmienionych”; tak interpretuje się parametry regresji. → [Wstęp](#wstep-ekonomia)
- **Dekompozycja Theila** – rozkład współczynnika Theila na obciążoność, niedostateczną elastyczność i niezgodność kierunku zmian. → [W1](#wyklad-01-wzory)
- **Dopuszczalność prognozy** – prognoza jest dopuszczalna, gdy względny błąd ($\eta$ ex post lub $V_p$ ex ante) nie przekracza ustalonego progu (ogólnie 10%). → [W1](#wyklad-01-pojecia), [W4](#wyklad-04-wzory)
- **Efekt cząstkowy w modelu tobitowym** – wpływ zmiennej na prawdopodobieństwo nieocenzurowania, na $E(y \mid y > a)$ lub na $E(y)$. → [W6b](#wyklad-06b-pojecia)
- **Efekt krańcowy** – o ile zmienia się średnie $Y$ przy wzroście $X$ o jednostkę (pochodna funkcji regresji). → [W4](#wyklad-04-wzory), [W6 – logit](#wyklad-06-wzory)
- **Ekstrapolacja** – wnioskowanie o nieznanych wartościach z przyszłości (poza zakresem danych). → [W1](#wyklad-01-pojecia)
- **Elastyczność** – o ile procent zmienia się $Y$ przy wzroście $X$ o 1%; w modelu potęgowym równa parametrowi $\beta$. → [Wstęp](#wstep-ekonomia), [W4](#wyklad-04-wzory)
- **Endogeniczność** – skorelowanie zmiennej objaśniającej ze składnikiem losowym, prowadzące do obciążonych oszacowań. → [W4](#wyklad-04-wzory)
- **Estymacja integralna / sekwencyjna (sezonowość)** – szacowanie trendu i efektów sezonowych w jednej regresji albo najpierw trendu, potem sezonowości z jego reszt. → [W5](#wyklad-05-pojecia)
- **Funkcja regresji** – średnia warunkowa $E(Y \mid X = x)$, którą przybliża model. → [W4](#wyklad-04-pojecia)
- **Funkcja straty (loss function)** – funkcja przypisująca błędowi prognozy „koszt”, np. $e^2$ lub $|e|$. → [W1](#wyklad-01-wzory)
- **Funkcje Törnqvista** – trzy nieliniowe funkcje popytu względem dochodu (dobra podstawowe, wyższego rzędu, luksusowe). → [W4](#wyklad-04-wzory)
- **HAC / estymator Neweya–Westa** – estymator wariancji odporny na heteroskedastyczność i autokorelację, z wagami Bartletta. → [W1](#wyklad-01-wzory), [W4](#wyklad-04-wzory)
- **Harmonika** – sinusoidalna funkcja czasu $A\sin(2\pi t/N + \beta)$ opisująca gładką sezonowość. → [W5](#wyklad-05-pojecia)
- **Heteroskedastyczność** – niestała wariancja składnika losowego (np. rosnąca z poziomem zmiennej). → [Wstęp](#wstep-szeregi)
- **Hipoteza zerowa / alternatywna** – $H_0$: „brak efektu/różnicy”; $H_1$: to, co chcemy wykazać. → [Wstęp](#wstep-testy)
- **Iloraz szans (odds ratio)** – czynnik $e^{\beta_k}$, przez który mnoży się szansa przy wzroście $x_k$ o jednostkę w logicie. → [W6](#wyklad-06-wzory)
- **Interpolacja** – szacowanie nieznanych wartości z przeszłości (wewnątrz zakresu danych). → [W1](#wyklad-01-pojecia)
- **Interpretacja skłonnościowa (zmienna ukryta, latent variable)** – $Y = 1$, gdy nieobserwowana skłonność $Y^* = \mathbf x\boldsymbol\beta + \xi$ przekracza 0. → [W6](#wyklad-06-pojecia)
- **Korelacja (Pearsona)** – miara siły zależności liniowej dwóch zmiennych, od −1 do 1. → [Wstęp](#wstep-zaleznosc)
- **Kowariancja** – średni iloczyn odchyleń dwóch zmiennych od ich średnich; znak pokazuje kierunek zależności. → [Wstęp](#wstep-zaleznosc)
- **Kwantyl** – wartość, poniżej której zmienna leży z zadanym prawdopodobieństwem (np. 1,96 dla rzędu 0,975 w $N(0,1)$). → [Wstęp](#wstep-rozklady)
- **Liniowy model prawdopodobieństwa (LPM)** – regresja liniowa zmiennej 0/1; prosty, ale może dawać prawdopodobieństwa spoza $[0;1]$. → [W6](#wyklad-06-pojecia)
- **Logit** – logarytm szansy $\ln[P/(1-P)]$; w modelu logitowym jest liniową funkcją zmiennych. → [W6](#wyklad-06-wzory)
- **MAE (mean absolute error)** – średni błąd bezwzględny prognozy, w jednostkach zmiennej. → [W1](#wyklad-01-wzory)
- **MAPE (mean absolute percentage error)** – średni względny błąd prognozy w procentach. → [W1](#wyklad-01-wzory)
- **ME (mean error)** – średni błąd prognozy; mierzy kierunek (obciążenie), a nie dokładność. → [W4](#wyklad-04-wzory)
- **Metoda adaptacyjna** – metoda prognozowania, która dostosowuje się do zmian w szeregu, korygując prognozę o bieżące błędy. → [W3](#wyklad-03-pojecia)
- **Metoda delta** – przybliżenie błędu prognozy po transformacji (np. z logarytmów) za pomocą pochodnej. → [W4](#wyklad-04-wzory)
- **Metoda naiwna (naive forecast)** – prognoza równa ostatniej znanej wartości ($Y_t^* = Y_{t-1}$) lub wartości z tego samego sezonu cykl wcześniej. → [W2](#wyklad-02-pojecia)
- **MNK – metoda najmniejszych kwadratów (OLS)** – estymacja parametrów przez minimalizację sumy kwadratów reszt; $\mathbf{b} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}$. → [W4](#wyklad-04-wzory)
- **MNW – metoda największej wiarygodności (ML)** – estymacja parametrów przez maksymalizację prawdopodobieństwa (gęstości) zaobserwowanych danych; stosowana m.in. w logicie i Tobicie. → [W6b](#wyklad-06b-wzory)
- **Model Browna** – prosty model wygładzania wykładniczego, modelujący tylko poziom szeregu. → [W3](#wyklad-03-wzory)
- **Model ekonometryczny** – równanie łączące zmienną objaśnianą z częścią systematyczną (zmienne objaśniające, parametry) i składnikiem losowym. → [W4](#wyklad-04-pojecia)
- **Model hiperboliczny** – $Y = \beta_0 + \beta_1/X$; zależność z asymptotą $\beta_0$ (np. koszty jednostkowe). → [W4](#wyklad-04-wzory)
- **Model Holta** – liniowy model wygładzania wykładniczego z poziomem i trendem. → [W3](#wyklad-03-wzory)
- **Model kwadratowy** – $Y = \beta_0 + \beta_1 X + \beta_2 X^2$; zależność z punktem zwrotnym. → [W4](#wyklad-04-wzory)
- **Model liniowy w parametrach** – model, w którym parametry tylko mnożą (dowolnie przekształcone) zmienne; szacowany zwykłą MNK. → [W4](#wyklad-04-pojecia)
- **Model logarytmiczny** – $Y = \beta_0 + \beta_1 \ln X$; wzrost $X$ o 1% zmienia $Y$ o ok. $\beta_1/100$ jednostki. → [W4](#wyklad-04-wzory)
- **Model logitowy** – $P_1 = 1/(1 + e^{-\mathbf x\boldsymbol\beta})$; dystrybuanta rozkładu logistycznego. → [W6](#wyklad-06-pojecia)
- **Model potęgowy** – $Y = A X_1^{\beta_1} X_2^{\beta_2} e^u$; parametry są elastycznościami. → [W4](#wyklad-04-wzory)
- **Model probitowy** – $P_1 = \Phi(\mathbf x\boldsymbol\beta)$; dystrybuanta standardowego rozkładu normalnego. → [W6](#wyklad-06-pojecia)
- **Model tobitowy (Tobit)** – regresja dla zmiennej ocenzurowanej: $y = \max(a, \mathbf x'\boldsymbol\beta + u)$, szacowana MNW. → [W6b](#wyklad-06b-pojecia)
- **Model Wintersa** – model wygładzania wykładniczego z poziomem, trendem i sezonowością (addytywną lub multiplikatywną). → [W3](#wyklad-03-wzory)
- **Model wyboru dyskretnego** – model określający prawdopodobieństwo wyboru danej kategorii na podstawie cech decydenta i kategorii. → [W6](#wyklad-06-pojecia)
- **Model wykładniczy** – $\ln Y = \alpha + \beta X + u$; stałe tempo zmian $[\exp(\beta) - 1] \cdot 100\%$. → [W4](#wyklad-04-wzory)
- **Modele zagnieżdżone (nested)** – modele, z których mniejszy powstaje z większego przez ograniczenie parametrów (np. $\gamma = 0$). → [W4](#wyklad-04-pojecia)
- **MSE (mean squared error)** – średnia kwadratów błędów prognozy. → [W1](#wyklad-01-wzory)
- **Nieliniowa MNK** – minimalizacja sumy kwadratów reszt bezpośrednio dla funkcji nieliniowej w parametrach (rozwiązanie numeryczne). → [W4](#wyklad-04-wzory)
- **Normit / probit** – $\Phi^{-1}(P)$ (normit); probit = normit + 5. → [W6](#wyklad-06-wzory)
- **Obcięcie próby (truncation)** – brak w próbie obserwacji dla pewnych wartości zmiennej objaśnianej (w odróżnieniu od cenzurowania). → [W6b](#wyklad-06b-pojecia)
- **Ocena prognoz poza próbą (out-of-sample)** – ocena trafności na danych nieużytych do estymacji, przy użyciu tylko informacji dostępnej w danej dacie. → [W4](#wyklad-04-pojecia)
- **Odwrotny iloraz Millsa** – $\lambda(z) = \phi(z)/\Phi(z)$; poprawka w $E(y \mid y > 0) = x\beta + \sigma\lambda$. → [W6b](#wyklad-06b-wzory)
- **Postarzanie informacji** – postulat, by nowsze obserwacje miały większy wpływ na prognozę niż starsze. → [W3](#wyklad-03-pojecia)
- **Poziom istotności ($\alpha$)** – akceptowane prawdopodobieństwo błędu I rodzaju (zwykle 5%). → [Wstęp](#wstep-testy)
- **Preprognoza** – rozsądna symulacja traktowana jako prognoza wstępna (robocza). → [W1](#wyklad-01-pojecia)
- **Procedury proste** – metody prognozowania bez szacowania modelu ekonometrycznego (naiwne, średnie, przyrosty). → [W2](#wyklad-02)
- **Prognoza** – niepewny, bezwarunkowy sąd o stanie zjawiska w określonym momencie w przyszłości. → [W1](#wyklad-01-pojecia)
- **Prognoza badawcza** – prognoza rozpoznająca wiele możliwych wersji przyszłości, niekoniecznie bardzo wiarygodna. → [W1](#wyklad-01-pojecia)
- **Prognoza przedziałowa** – prognoza w postaci przedziału liczbowego. → [W1](#wyklad-01-pojecia)
- **Prognoza punktowa** – prognoza w postaci jednej liczby; w regresji $\hat y_{t+h|t} = \mathbf{x}'_{t+h}\mathbf{b}_t$. → [W1](#wyklad-01-pojecia), [W4](#wyklad-04-wzory)
- **Prognoza realistyczna (ostateczna)** – prognoza badawcza o bardzo wysokiej wiarygodności. → [W1](#wyklad-01-pojecia)
- **Prognoza wygasła** – prognoza na moment, dla którego znamy już rzeczywistą wartość zmiennej. → [W1](#wyklad-01-pojecia)
- **Prognozowanie (predykcja)** – przewidywanie przyszłych zdarzeń w celu wsparcia decyzji i zmniejszenia ryzyka. → [W1](#wyklad-01-pojecia)
- **Przeciętne tempo względne** – średnia geometryczna tempa zmian: $\sqrt[k-p]{Y_k/Y_p} - 1$. → [W2](#wyklad-02-wzory)
- **Przeciętny przyrost bezwzględny** – średnia zmiana poziomu na okres: $(Y_k - Y_p)/(k-p)$. → [W2](#wyklad-02-wzory)
- **Przedział predykcji** – przedział, w którym z zadanym prawdopodobieństwem znajdzie się pojedyncza przyszła obserwacja: $y^*_\tau \pm t \cdot m^*_\tau$. → [W4](#wyklad-04-wzory)
- **Przedział ufności** – przedział dla parametru lub średniej; węższy niż przedział predykcji i zwężający się przy rosnącej próbie. → [Wstęp](#wstep-przedzialy)
- **Przesunięcie fazowe** – parametr $\beta$ (lub $\varepsilon_i$) harmoniki określający, w którym miejscu cyklu wypada szczyt. → [W5](#wyklad-05-wzory)
- **Przeuczenie (overfitting)** – dopasowanie modelu do przypadkowego szumu w próbie; dobre $R^2$, słabe prognozy. → [W4](#wyklad-04-pojecia)
- **Pseudo-$R^2$ McFaddena** – $1 - L(F)/L(R)$; miara dopasowania modeli szacowanych MNW. → [W6](#wyklad-06-wzory)
- **Pułapka zmiennych zero-jedynkowych (dummy variable trap)** – doskonała współliniowość przy jednoczesnym użyciu wszystkich $Z_j$ i wyrazu wolnego. → [W5](#wyklad-05-pojecia)
- **p-value (wartość p)** – prawdopodobieństwo uzyskania co najmniej tak skrajnego wyniku przy prawdziwej $H_0$; gdy $< \alpha$, odrzucamy $H_0$. → [Wstęp](#wstep-testy)
- **Reszta** – różnica między wartością zaobserwowaną a dopasowaną przez model: $\hat e_t = y_t - \hat y_t$. → [W4](#wyklad-04-wzory)
- **RMSE (root mean squared error)** – pierwiastek z MSE; przeciętne odchylenie prognoz od rzeczywistości. → [W1](#wyklad-01-wzory)
- **Rozkład normalny** – symetryczny rozkład „dzwonowy” $N(\mu, \sigma^2)$; ok. 95% wartości w $\pm 1{,}96\sigma$. → [Wstęp](#wstep-rozklady)
- **Rozkład t-Studenta** – rozkład z „grubszymi ogonami” niż normalny, zależny od stopni swobody; używany, gdy wariancję szacujemy z próby. → [Wstęp](#wstep-rozklady)
- **Rozwiązanie brzegowe (corner solution)** – wartość graniczna (np. 0) będąca rzeczywistą decyzją, a nie ukrytą wartością spoza zakresu. → [W6b](#wyklad-06b-pojecia)
- **Schematy aktualizacji modelu** – stały, rozszerzający (cała historia) i przesuwający (stałe okno) sposób ponownej estymacji przy ocenie poza próbą. → [W4](#wyklad-04-pojecia)
- **Sezonowość addytywna / multiplikatywna** – wahania sezonowe o stałej wielkości w jednostkach / o stałym procencie poziomu. → [W3](#wyklad-03-pojecia), [W5](#wyklad-05-pojecia)
- **Składnik losowy** – część zmiennej objaśnianej niewyjaśniona przez model (czynniki pominięte i przypadkowe). → [W4](#wyklad-04-pojecia)
- **Składnik systematyczny** – część zjawiska niezwiązana z sezonem (najczęściej trend); $S(t)$ na W5. → [W5](#wyklad-05-pojecia)
- **Status quo (zasada)** – prognoza zakładająca, że zjawisko utrzyma ostatni lub przeciętny poziom; dla szeregów bez trendu. → [W2](#wyklad-02-pojecia)
- **Stopnie swobody** – liczba obserwacji minus liczba oszacowanych parametrów ($n - p$). → [Wstęp](#wstep-estymacja)
- **Stożek prognoz** – rozszerzanie się zakresu prognoz z różnych założeń wraz z wydłużaniem horyzontu. → [W2](#wyklad-02-pojecia)
- **Symulacja** – niepewny, warunkowy sąd o zjawisku („co by było, gdyby”). → [W1](#wyklad-01-pojecia)
- **Szacowanie** – wnioskowanie o nieznanych zdarzeniach z przeszłości. → [W1](#wyklad-01-pojecia)
- **Szansa (odds)** – $P/(1-P)$, stosunek prawdopodobieństwa sukcesu do porażki. → [W6](#wyklad-06-pojecia)
- **Średnia ruchoma (moving average)** – prognoza jako średnia (prosta lub ważona) z $k$ ostatnich obserwacji. → [W2](#wyklad-02-wzory)
- **Tendencja rozwojowa (trend)** – systematyczna zmiana poziomu zjawiska w czasie. → [W2](#wyklad-02-pojecia)
- **Test Clarka–Westa** – jednostronny test, czy model rozszerzony (zagnieżdżający) poprawia prognozy względem bazowego; z korektą $(\hat y_0 - \hat y_1)^2$. → [W4](#wyklad-04-wzory)
- **Test Diebolda–Mariano** – test istotności różnicy dokładności dwóch metod prognozowania. → [W1](#wyklad-01-wzory)
- **Test ilorazu wiarygodności (LR)** – $LR = -2[L(R) - L(F)] \sim \chi^2(r)$; łączna istotność zmiennych. → [W6](#wyklad-06-wzory)
- **Transformacja Fouriera (analiza harmoniczna)** – przedstawienie szeregu jako sumy sinusoid i cosinusoid o różnych okresach. → [W5](#wyklad-05-pojecia)
- **UMNK – uogólniona MNK (GLS)** – $\mathbf b = (\mathbf X'\mathbf W^{-1}\mathbf X)^{-1}\mathbf X'\mathbf W^{-1}\mathbf v$; MNK z wagami przy heteroskedastyczności. → [W6](#wyklad-06-wzory)
- **Wagi Bartletta** – malejące wagi $1 - k/(q+1)$ dla autokowariancji w estymatorze Neweya–Westa. → [W1](#wyklad-01-wzory)
- **Wariancja** – średni kwadrat odchylenia od średniej; jej pierwiastek to odchylenie standardowe. → [Wstęp](#wstep-opisowa)
- **Wartość oczekiwana (warunkowa)** – średnia „teoretyczna” zmiennej losowej (obliczona przy danej wartości $X$). → [Wstęp](#wstep-losowe)
- **Wskaźnik sezonowości (surowy / oczyszczony)** – średnie odchylenie od trendu w danym sezonie; oczyszczony po normalizacji do sumy 0 (addyt.) lub $N$ (multipl.). → [W5](#wyklad-05-pojecia)
- **Współczynnik determinacji $R^2$** – część zmienności $Y$ wyjaśniona przez model w próbie; nie mierzy jakości prognoz. → [Wstęp](#wstep-regresja)
- **Współczynnik $\phi$ Yule'a** – miara zgodności prognoz 0/1 z rzeczywistością w tablicy trafności. → [W6](#wyklad-06-wzory)
- **Współczynnik Theila** – suma kwadratów błędów odniesiona do sumy kwadratów wartości rzeczywistych. → [W1](#wyklad-01-wzory)
- **Współczynnik wygładzania ($\alpha$, $\beta$, $\gamma$)** – parametr z przedziału (0, 1) określający, jak silnie metoda reaguje na nowe dane. → [W3](#wyklad-03-pojecia)
- **Wygładzanie wykładnicze (exponential smoothing)** – rodzina metod adaptacyjnych z wykładniczo malejącymi wagami przeszłych obserwacji. → [W3](#wyklad-03)
- **Względny błąd ex ante ($V_p$)** – $100 \cdot m^*/|y^*|$; ex-antowy odpowiednik współczynnika $\eta$. → [W4](#wyklad-04-wzory)
- **Zmienna jakościowa (binarna, wielomianowa, licznikowa, ograniczona)** – zmienna objaśniana opisowa lub o szczególnym charakterze; wymaga specjalnych modeli. → [W6](#wyklad-06-pojecia)
- **Zmienna losowa** – wielkość, której wartość zależy od przypadku; przed obserwacją znamy tylko jej rozkład. → [Wstęp](#wstep-losowe)
- **Zmienna objaśniana / objaśniająca** – to, co prognozujemy ($Y$) / to, czym to wyjaśniamy ($X$). → [Wstęp](#wstep-regresja)
- **Zmienna zero-jedynkowa (dummy)** – zmienna równa 1 dla momentów danego sezonu (kategorii), 0 w pozostałych. → [W5](#wyklad-05-pojecia)

## Zbiór wszystkich wzorów <a id="wzory-zbiorczo"></a>

### Wykład 1 – Błąd prognozy ex post ([pełny opis](#wyklad-01-wzory))

| Nazwa | Wzór |
|---|---|
| Błąd prognozy | $q_i = Y_i - Y_i^*$ |
| Względny błąd prognozy | $\Psi_i = \left\lvert \frac{Y_i - Y_i^*}{Y_i} \right\rvert \cdot 100\%$ |
| RMSE | $S^* = \sqrt{\frac{1}{T-n}\sum_{i=n+1}^{T} q_i^2}$ |
| MSE | $S^{*2} = \frac{1}{T-n}\sum_{i=n+1}^{T} q_i^2$ |
| Współczynnik dopuszczalności | $\eta = \frac{S^*}{Y^*} \cdot 100\%$ |
| MAE | $\mu = \frac{1}{T-n}\sum_{i=n+1}^{T} \lvert q_i\rvert$ |
| MAPE | $\bar\Psi = \frac{1}{T-n}\sum_{i=n+1}^{T} \left\lvert \frac{q_i}{Y_i} \right\rvert \cdot 100\%$ |
| Dostosowany MAPE | $\Theta = \frac{1}{T-n}\sum_{i=n+1}^{T} \left\lvert \frac{Y_i - Y_i^*}{(Y_i + Y_i^*)/2} \right\rvert \cdot 100\%$ |
| Współczynnik Theila | $I^2 = \frac{\sum (Y_i - Y_i^*)^2}{\sum Y_i^2}$ |
| Dekompozycja Theila | $I^2 = I_1^2 + I_2^2 + I_3^2$, gdzie liczniki: $(\bar Y - \bar Y^*)^2$, $(S_r - S_p)^2$, $2S_rS_p(1-r)$; mianownik: $\frac{1}{T-n}\sum Y_i^2$ |
| Różnica strat (DM) | $d_t = L(e_{A,t}) - L(e_{B,t})$ |
| Statystyka DM ($h=1$) | $DM = \frac{\bar d}{s_d / \sqrt{T}}$ |
| Statystyka DM (ogólnie) | $DM = \frac{\bar d}{\sqrt{\hat\Omega / T}}$, $\Omega = \gamma_0 + 2\sum_{k=1}^{\infty}\gamma_k$ |
| Wariant 3A | $\hat\Omega = \hat\gamma_0 + 2\sum_{k=1}^{h-1}\hat\gamma_k$ |
| Newey–West | $\hat\Omega_{NW} = \hat\gamma_0 + 2\sum_{k=1}^{q}\left(1 - \frac{k}{q+1}\right)\hat\gamma_k$ |

### Wykład 2 – Procedury proste ([pełny opis](#wyklad-02-wzory))

| Nazwa | Wzór |
|---|---|
| Metoda naiwna | $Y_t^* = Y_{t-1}$; sezonowa (kwartały): $Y_t^* = Y_{t-4}$ |
| Prosta średnia arytmetyczna | $Y_t^* = \frac{Y_1 + Y_2 + \dots + Y_{t-1}}{t-1}$ |
| Naiwna z ostatnim przyrostem bezwzględnym | $Y_t^* = Y_{t-1} + (Y_{t-1} - Y_{t-2})$ |
| Naiwna z ostatnim przyrostem względnym | $Y_t^* = \frac{Y_{t-1}}{Y_{t-2}} \cdot Y_{t-1}$ |
| Przeciętny przyrost bezwzględny | $Y_t^* = Y_{t-1} + \bar c_{bezwzg}$, $\bar c_{bezwzg} = \frac{Y_k - Y_p}{k-p}$ |
| Przeciętne tempo względne | $Y_t^* = (1 + \bar c_{wzgl}) \cdot Y_{t-1}$, $\bar c_{wzgl} = \sqrt[k-p]{Y_k / Y_p} - 1$ |
| Średnia ruchoma prosta | $Y_t^* = \frac{1}{k}\sum_{i=t-k}^{t-1} Y_i$ |
| Średnia ruchoma ważona | $Y_t^* = \sum_{i=t-k}^{t-1} Y_i \cdot w_{i-(t-k-1)}$, $0 < w_1 < \dots < w_k \le 1$ |
| Sezonowość – wariant 1 | $Y_t^* = Y_{t-N} + (Y_{t-1} - Y_{t-N-1})$ |
| Sezonowość – wariant 2 | $Y_t^* = Y_{t-N} + N \cdot \bar\Delta_{T-N}$ |

### Wykład 3 – Wygładzanie wykładnicze ([pełny opis](#wyklad-03-wzory))

| Nazwa | Wzór |
|---|---|
| Model Browna | $Y_t^* = \alpha Y_{t-1} + (1-\alpha) Y_{t-1}^*$ $\;=\; Y_{t-1}^* + \alpha q_{t-1}$, $q_t = Y_t - Y_t^*$ |
| Rozwinięcie (wszystkie obserwacje) | $Y_t^* = \alpha Y_{t-1} + \alpha(1-\alpha) Y_{t-2} + \alpha(1-\alpha)^2 Y_{t-3} + \dots + (1-\alpha)^{t-1} Y_1^*$ |
| Start modelu Browna | $Y_1^* = Y_1$ lub $Y_1^* = \frac{1}{l}\sum_{i=1}^{l} Y_i$ |
| Holt – poziom | $F_{t-1} = \alpha Y_{t-1} + (1-\alpha)(F_{t-2} + S_{t-2})$ |
| Holt – trend | $S_{t-1} = \beta (F_{t-1} - F_{t-2}) + (1-\beta) S_{t-2}$ |
| Holt – start | $F_1 = Y_1$, $S_1 = Y_2 - Y_1$ |
| Holt – prognoza | $Y_t^* = F_{t-1} + S_{t-1}$; $Y_t^* = F_n + (t-n) S_n$, $t > n$ |
| Winters addytywny – poziom | $F_{t-1} = \alpha (Y_{t-1} - C_{t-1-r}) + (1-\alpha)(F_{t-2} + S_{t-2})$ |
| Winters addytywny – sezonowość | $C_{t-1} = \gamma (Y_{t-1} - F_{t-1}) + (1-\gamma) C_{t-1-r}$ |
| Winters addytywny – prognoza | $Y_t^* = F_n + S_n (t-n) + C_{t-r}$ |
| Winters multiplikatywny – poziom | $F_{t-1} = \alpha \frac{Y_{t-1}}{C_{t-1-r}} + (1-\alpha)(F_{t-2} + S_{t-2})$ |
| Winters multiplikatywny – sezonowość | $C_{t-1} = \gamma \frac{Y_{t-1}}{F_{t-1}} + (1-\gamma) C_{t-1-r}$ |
| Winters multiplikatywny – prognoza | $Y_t^* = [F_n + S_n (t-n)] \cdot C_{t-r}$ |
| Winters – trend (obie wersje) | $S_{t-1} = \beta (F_{t-1} - F_{t-2}) + (1-\beta) S_{t-2}$ |
| Winters – start | $F_{r+1} = Y_{r+1}$; $S_{r+1} = \frac{1}{r}\sum_{i=r+1}^{2r} Y_i - \frac{1}{r}\sum_{i=1}^{r} Y_i$; $C_j = Y_j - \bar Y_{(1)}$ (addyt.) lub $C_j = Y_j / \bar Y_{(1)}$ (multipl.), gdzie $\bar Y_{(1)} = \frac{1}{r}\sum_{i=1}^{r} Y_i$ |

### Wykład 4 – Modele regresji i ocena prognoz ([pełny opis](#wyklad-04-wzory))

| Nazwa | Wzór |
|---|---|
| Model ekonometryczny | $Y_i = f(\boldsymbol\beta, x_{i1}, x_{i2}, \dots) + \varepsilon_i$ |
| Model liniowy w parametrach | $Y_i = \beta_1 x_{i1} + \dots + \beta_K x_{iK} + \varepsilon_i$ |
| MNK | $SSE = \sum \hat e_t^2 \to \min$, $\hat e_t = y_t - \hat y_t$; $\mathbf{b} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}$ |
| Prognoza punktowa | $y^* = \hat y_{t+h \mid t} = \mathbf{x}'_{t+h}\mathbf{b}_t$ |
| RMSE ex ante | $\sqrt{E(e_{t+h}^2 \mid \text{dostępne informacje})}$, $e_{t+h} = y_{t+h} - \hat y_{t+h \mid t}$ |
| Błąd predykcji (ex ante) | $m^*_\tau = s\sqrt{1 + \mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau}$, $s = \sqrt{SSE/(n-p)}$ |
| Błąd prognozy średniej | $\overline{m^*_\tau} = s\sqrt{\mathbf{x}^{*\prime}_\tau(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}^*_\tau}$ |
| Błąd predykcji – jedna zmienna | $m^*_\tau = s\sqrt{1 + \frac{1}{n} + \frac{(x^*_\tau - \bar x)^2}{S_x}}$, $S_x = \sum (x_i - \bar x)^2$ |
| Przedział predykcji | $y^*_\tau \pm t_{1-\alpha/2,\ n-p}\, m^*_\tau$ |
| Nieznane przyszłe X | dodatkowa wariancja $\approx \beta_1^2\, \text{Var}(X_\tau - X^*_\tau)$ |
| Nierówność Czebyszewa | $P(\lvert e\rvert < \sigma_e/\sqrt\alpha) \ge 1 - \alpha$; dla 95%: mnożnik 4,472 |
| Względny błąd ex ante | $V_p = 100 \cdot m^*_\tau / \lvert y^*_\tau\rvert$ |
| Model kwadratowy | $Y = \beta_0 + \beta_1 X + \beta_2 X^2$; efekt krańcowy $\beta_1 + 2\beta_2 X$; $X_z = -\beta_1/(2\beta_2)$ |
| Model logarytmiczny | $Y = \beta_0 + \beta_1 \ln X$; $X$ +1% → $Y$ + ok. $\beta_1/100$ |
| Model hiperboliczny | $Y = \beta_0 + \beta_1 / X$; asymptota $\beta_0$ |
| Model wykładniczy | $\ln Y = \alpha + \beta X + u$; zmiana $[\exp(\beta) - 1] \cdot 100\% \approx \beta \cdot 100\%$ |
| Model potęgowy | $\ln Y = \ln A + \beta_1 \ln X_1 + \beta_2 \ln X_2 + u$; $X_j$ +1% → $100[(1{,}01)^{\beta_j} - 1]\% \approx \beta_j\%$ |
| Powrót z logarytmów | mediana $= \exp(\mu)$; średnia $= \exp(\mu + v/2)$; przedział $\exp(\hat\mu \pm t\, m^*_{\log})$, $v = (m^*_{\log})^2$ |
| Metoda delta | $(m^*_Y)^2 \approx (q'(v^*))^2 (m^*_V)^2$; dla logarytmów $m^*_Y \approx y^* m^*_V$ |
| Törnqvist I | $Y = \frac{aX}{b + X}$; $1/Y = 1/a + (b/a)(1/X)$ |
| Törnqvist II | $Y = \frac{a(X - c)}{b + X}$; $Y = a - ac\,(1/X) - b\,(Y/X)$ |
| Törnqvist III | $Y = \frac{aX(X - c)}{b + X}$; $Y = -ac - b\,(Y/X) + aX$ |
| Nieliniowa MNK | $\min_{\boldsymbol\theta} \sum [y_i - m(x_i; \boldsymbol\theta)]^2$ |
| Miary ex post | $ME = \bar e$, $MAE = \overline{\lvert e\rvert}$, $MSE = \overline{e^2}$, $RMSE = \sqrt{MSE}$ |
| CW – skorygowana różnica strat | $d_t = e_{0t}^2 - e_{1t}^2 + (\hat y_{0t} - \hat y_{1t})^2$ |
| CW – statystyka | $CW = \bar d / SE(\bar d)$; prawostronny, 5%: 1,645; $p \approx 1 - \Phi(CW)$ |
| CW – błąd standardowy | $SE(\bar d) \approx s_d/\sqrt P$; HAC: $\sqrt{\hat\Omega/P}$, $\hat\Omega = \hat\gamma_0 + 2\sum_{j=1}^{L}[1 - j/(L+1)]\hat\gamma_j$ |

### Wykład 5 – Sezonowość ([pełny opis](#wyklad-05-wzory))

| Nazwa | Wzór |
|---|---|
| Dekompozycja addytywna | $Y(t) = S(t) + C(t)$, $C(t) = Y(t) - S(t)$; brak efektu: $C = 0$ |
| Dekompozycja multiplikatywna | $Y(t) = S(t) \cdot C(t)$, $C(t) = Y(t)/S(t)$; brak efektu: $C = 1$ |
| Rozbieżności od trendu | $E_t = Y_t - S_t$ (reszty), $W_t = Y_t / S_t$ (ilorazy); wskaźnik surowy = średnia w sezonie |
| Oczyszczanie – addytywnie | $WK = \frac1N\sum \bar E_j$, $C_j = \bar E_j - WK$ (suma $= 0$) |
| Oczyszczanie – multiplikatywnie | $WK = \frac1N\sum \bar W_j$, $C_j = \bar W_j / WK$ (suma $= N$) |
| Zmienne 0-1 – addytywnie | $Y = f(X) + (b_1 Z_1 + \dots + b_N Z_N)$; nie wszystkie $Z_j$ razem ze stałą |
| Zmienne 0-1 – multiplikatywnie | $Y = A\exp(\sum a_i X_i)\exp(\sum b_j Z_j)$; efekt sezonu $e^{b_j}$ |
| Harmonika | $H(t) = A\sin\left(\frac{2\pi t}{N} + \beta\right)$ |
| Linearyzacja harmoniki | $H = p\,ZS + q\,ZC$, $ZS = \sin\frac{2\pi t}{N}$, $ZC = \cos\frac{2\pi t}{N}$, $p = A\cos\beta$, $q = A\sin\beta$ |
| Powrót do postaci oryginalnej | $\beta = \operatorname{arctg}(q/p)$, $A = \sqrt{p^2 + q^2}$ |
| Wiele harmonik | $y_t = \alpha_0 + \sum_{i=1}^{n/2}\left[\alpha_i\sin\left(\frac{2\pi}{n}it\right) + \beta_i\cos\left(\frac{2\pi}{n}it\right)\right]$ |
| Oszacowania harmonik | $a_0 = \bar y$; $a_i = \frac2n\sum y_t\sin\left(\frac{2\pi}{n}it\right)$, $b_i = \frac2n\sum y_t\cos\left(\frac{2\pi}{n}it\right)$; $a_{n/2} = 0$, $b_{n/2} = \frac1n\sum y_t\cos(\pi t)$ |
| Amplituda, udział, faza | $A_i = \sqrt{a_i^2 + b_i^2}$; $\omega_i = A_i^2/(2s^2)$ (ostatnia: $A^2/s^2$); $\varepsilon_i = \operatorname{arctg}(a_i/b_i)$ |
| Harmoniki przy trendzie | analiza na $y'_t = y_t - \hat y_t$, $\hat y_t = f(t)$ |

### Wykład 6 – Logit i probit ([pełny opis](#wyklad-06-wzory))

| Nazwa | Wzór |
|---|---|
| LPM | $Y = \mathbf x\boldsymbol\beta + \xi$; $E(Y \mid \mathbf x\boldsymbol\beta) = \Pr(Y = 1 \mid \mathbf x\boldsymbol\beta)$ |
| Transformacja | $P_1 = F(\mathbf x\boldsymbol\beta) = \int_{-\infty}^{\mathbf x\boldsymbol\beta} f(\xi)d\xi$, $P_2 = 1 - F(\mathbf x\boldsymbol\beta)$ |
| Model ucięty | $P_1 = 0$ dla $\mathbf x\boldsymbol\beta \le 0$; $\mathbf x\boldsymbol\beta$ dla $0 < \mathbf x\boldsymbol\beta < 1$; $1$ dla $\mathbf x\boldsymbol\beta \ge 1$ |
| Probit | $P_1 = \Phi(\mathbf x\boldsymbol\beta)$; $\Phi^{-1}(P_1) = \mathbf x\boldsymbol\beta + \varepsilon/\varphi(P)$; probit $= \Phi^{-1}(P_1) + 5$ |
| Logit | $P_1 = \frac{1}{1 + e^{-\mathbf x\boldsymbol\beta}}$, $\xi \sim L(0, \pi^2/3)$; $\ln\frac{P_1}{1 - P_1} = \mathbf x\boldsymbol\beta$; $\beta_{logit} \approx 1{,}6\beta_{probit}$ |
| Wariancje (dane pogrupowane) | LPM: $P_i(1-P_i)/n_i$; probit: $P_i(1-P_i)[n_i\varphi(P_i)^2]^{-1}$; logit: $1/[n_iP_i(1-P_i)]$ |
| UMNK | $\mathbf b = (\mathbf X'\mathbf W^{-1}\mathbf X)^{-1}\mathbf X'\mathbf W^{-1}\mathbf v$ |
| Skłonność | $Y^* = \mathbf x\boldsymbol\beta + \xi$; $Y = 1 \iff Y^* > 0$; $\Pr(Y = 1) = F(\mathbf x\boldsymbol\beta)$ |
| Szansa | $\frac{P_1}{1 - P_1} = e^{\mathbf x\boldsymbol\beta}$; $\hat p = e^{\hat L}/(1 + e^{\hat L})$ |
| Efekt krańcowy (logit) | $PW_1 = P_1\beta_1(1 - P_1)$; $PW_1/PW_2 = \beta_1/\beta_2$; max $= \beta_1/4$ |
| Pseudo-$R^2$ McFaddena | $1 - L(F)/L(R)$ |
| Test LR | $LR = -2\{L(R) - L(F)\} > \chi^2(r)$ → odrzucamy $H_0$ |
| $\phi$ Yule'a | $\phi = \frac{n_{00}n_{11} - n_{01}n_{10}}{\sqrt{(n_{00}+n_{01})(n_{00}+n_{10})(n_{01}+n_{11})(n_{10}+n_{11})}}$; $\hat y = 1$ gdy $P_1 > 0{,}5$ |

### Wykład 6b – Model tobitowy ([pełny opis](#wyklad-06b-wzory))

| Nazwa | Wzór |
|---|---|
| Zmienna ocenzurowana | $Y = \Upsilon$ dla $\Upsilon \in (a, b)$; $a$ dla $\Upsilon \le a$; $b$ dla $\Upsilon \ge b$ |
| Model Tobit | $y_i = \max(a, y_i^*)$, $y_i^* = \mathbf x_i'\boldsymbol\beta + u_i$, $u \sim N(0, \sigma^2)$ |
| Prawdopodobieństwo cenzurowania ($a = 0$) | $\Pr(y_i = 0 \mid X) = 1 - \Phi(X_i\beta/\sigma)$; gęstość dla $y_i > 0$: $\frac1\sigma\phi\left(\frac{y_i - X_i\beta}{\sigma}\right)$ |
| Wiarygodność ($a = 0$) | $L = \prod\left[\frac1\sigma\phi\left(\frac{y_i - X_i\beta}{\sigma}\right)\right]^{I_{y_i}}\left[1 - \Phi\left(\frac{X_i\beta}{\sigma}\right)\right]^{1 - I_{y_i}}$ |
| Wiarygodność (próg $a$) | jak wyżej z $1 - \Phi\left(\frac{X_i\beta - a}{\sigma}\right)$, $I_{y_i} = 1$ gdy $y_i > a$ |
| Wartość oczekiwana | $E(y \mid x) = P(y = a \mid x)\,a + P(y > a \mid x)\,E(y \mid y > a; x)$ |
| Wzory jawne ($a = 0$, uzupełnienie) | $E(y \mid y > 0) = x\beta + \sigma\lambda(x\beta/\sigma)$, $\lambda = \phi/\Phi$; $E(y) = \Phi\,x\beta + \sigma\phi$; $\partial E(y)/\partial x_k = \Phi\,\beta_k$ |

### Wprowadzenie – podstawy ([pełny opis](#wstep))

| Nazwa | Wzór |
|---|---|
| Średnia, wariancja z próby | $\bar y = \frac1n \sum y_i$, $s^2 = \frac{1}{n-1}\sum (y_i - \bar y)^2$ |
| Współczynnik zmienności | $V = s/\bar y \cdot 100\%$ |
| Kowariancja, korelacja | $\text{cov} = \frac1n \sum (x_i - \bar x)(y_i - \bar y)$, $r = \text{cov}/(s_x s_y)$ |
| Wartość oczekiwana, wariancja | $E(Y) = \sum y_k P(Y = y_k)$, $\text{Var}(Y) = E[(Y - E(Y))^2]$ |
| Własności wariancji | $\text{Var}(a + bY) = b^2 \text{Var}(Y)$; $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y) - 2\text{cov}(X, Y)$ |
| Standaryzacja | $z = (y - \mu)/\sigma$ |
| Błąd standardowy średniej | $SE(\bar y) = s/\sqrt n$ |
| MNK – jedna zmienna | $b_1 = \sum(x_i - \bar x)(y_i - \bar y) / \sum (x_i - \bar x)^2$, $b_0 = \bar y - b_1 \bar x$ |
| Współczynnik determinacji | $R^2 = 1 - SSE/SST$ |
| Elastyczność | $E_{Y,X} = \frac{\Delta Y / Y}{\Delta X / X} \approx \frac{\partial Y}{\partial X} \cdot \frac{X}{Y}$ |
| Zmiana procentowa a logarytmy | $\ln y_1 - \ln y_0 \approx (y_1 - y_0)/y_0$ |
