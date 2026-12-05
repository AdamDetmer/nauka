## Uzupełnienie A – Trend segmentowy i test Chowa <a id="uzup-segmentowe"></a>

> 🧩 **Uzupełnienie przygotowane na podstawie kolokwiów** (2019/20, 2021/22) – tematu nie było w notatkach z wykładów, a na kolokwium dawał nawet **5 pkt**. Wzory i procedura odtworzone z rozwiązań zadań (zweryfikowane rachunkiem). Oznaczenia jak w [W4](#wyklad-04).

### W skrócie

Trend segmentowy to trend „łamany”: w różnych podokresach (segmentach) zjawisko rozwija się według **innej funkcji liniowej**. Granice segmentów to **punkty zwrotne** – momenty, w których zmieniły się warunki (np. pojawiła się konkurencja, zmiana prawa). Na kolokwium trzeba: (1) policzyć parametry i SKR segmentów z **tabel CROSS**, (2) sprawdzić **testem Chowa**, czy punkt zwrotny jest istotny, (3) policzyć prognozę i **błąd ex ante** z ostatniego segmentu.

### Kluczowe pojęcia <a id="uzup-segmentowe-pojecia"></a>

#### Punkt zwrotny i segment
- **Punkt zwrotny** $t^*$ – pierwszy okres nowego segmentu (np. „punkt zwrotny w 1994 r.” → segment 2 zaczyna się w 1994).
- **Segment** – podokres, w którym szacujemy osobny trend $\hat y_t = a_i t + b_i$. Czas $t$ numerujemy **globalnie** (od 1 dla całej próby), a nie od nowa w każdym segmencie.
- **Po ludzku:** firma rosła, potem przyszła konkurencja i sprzedaż spadała, potem konkurencja zniknęła i znów rośnie – jedna prosta tego nie opisze, trzy proste już tak.

#### Tabela CROSS (macierz iloczynów)
Dla segmentu tworzymy macierz iloczynów skalarnych kolumn $[\,y,\ t,\ 1\,]$:

| CROSS | $y$ | $t$ | $1$ |
|---|---|---|---|
| $y$ | $\sum y^2$ | $\sum t y$ | $\sum y$ |
| $t$ | $\sum t y$ | $\sum t^2$ | $\sum t$ |
| $1$ | $\sum y$ | $\sum t$ | $n$ |

Z niej od razu: $\mathbf X'\mathbf X = \begin{bmatrix}\sum t^2 & \sum t\\ \sum t & n\end{bmatrix}$, $\ \mathbf X'\mathbf y = \begin{bmatrix}\sum ty\\ \sum y\end{bmatrix}$, $\ \mathbf y'\mathbf y = \sum y^2$.

- **Ważne:** tabele CROSS dwóch sąsiednich segmentów można po prostu **zsumować** – dostajemy CROSS dla modelu łącznego (jeden trend dla obu segmentów razem).

### Wzory <a id="uzup-segmentowe-wzory"></a>

#### 1. Parametry i SKR segmentu (z tabeli CROSS)
$$\mathbf b = (\mathbf X'\mathbf X)^{-1}\mathbf X'\mathbf y,\qquad SKR = \mathbf y'\mathbf y - \mathbf b'\mathbf X'\mathbf y$$
Dla trendu liniowego (2×2) można ręcznie: $\det = n\sum t^2 - (\sum t)^2$,
$$a = \frac{n\sum ty - \sum t\sum y}{\det},\qquad b = \frac{\sum t^2\sum y - \sum t\sum ty}{\det}.$$

**Przykład z kolokwium (segment I, $t=1..6$):** $\sum y^2=557{,}69$, $\sum ty = 195$, $\sum y = 57{,}7$, $\sum t^2=91$, $\sum t = 21$, $n=6$. $\det = 6\cdot 91 - 21^2 = 105$; $a = (6\cdot195 - 21\cdot 57{,}7)/105 = -0{,}3971$; $b = (91\cdot57{,}7-21\cdot195)/105 = 11{,}0067$; $SKR = 557{,}69 - (-0{,}3971\cdot195 + 11{,}0067\cdot57{,}7) \approx 0{,}0482$.

#### 2. Test Chowa – czy punkt zwrotny jest istotny?
- $H_0$: w obu segmentach jest **ten sam** trend (punkt zwrotny nieistotny), $H_1$: trendy są różne.
$$F = \frac{(SKR_o - SKR_s)/k}{SKR_s/(n - 2k)},\qquad SKR_s = SKR_1 + SKR_2$$
- $SKR_o$ – SKR modelu **łącznego** (jeden trend na oba segmenty, CROSS zsumowane),
- $SKR_s$ – suma SKR modeli **osobnych** segmentów,
- $k$ – liczba parametrów jednego segmentu (dla trendu liniowego $k=2$), $n$ – liczba obserwacji w **obu** segmentach.
- $F_{kr} = F_{\alpha;\,k;\,n-2k}$ – w Excelu `=ROZKŁAD.F.ODW.PS(0,05; k; n-2k)` (ang. `F.INV.RT`). **Uwaga:** nie `ROZKŁAD.F.ODW` (lewy ogon) – to częsty błąd!
- **Decyzja:** $F > F_{kr}$ → odrzucamy $H_0$ → **jest** punkt zwrotny.

**Przykład z kolokwium (przyrost naturalny 1963–82):** dla punktu zwrotnego 1977 (segmenty $t=7..14$ i $15..20$): $SKR_o = 3{,}7027$, $SKR_s = 0{,}0673 + 0{,}04 = 0{,}1073$, $n = 14$:
$F = \dfrac{(3{,}7027-0{,}1073)/2}{0{,}1073/10} \approx 167{,}6 > F_{0,05;2;10} = 4{,}10$ → punkt zwrotny istotny.

#### 3. Prognoza i błąd ex ante w modelu segmentowym
- Prognozę stawiamy z **ostatniego** segmentu: $y^*_\tau = a_k\tau + b_k$.
- Wariancja resztowa całego modelu segmentowego (łączy reszty wszystkich segmentów):
$$S_e^2 = \frac{\sum_i SKR_i}{T - 2k_s}$$
gdzie $T$ – liczba wszystkich obserwacji, $k_s$ – liczba segmentów (każdy ma 2 parametry).
- Błąd ex ante (jak w [W4](#wyklad-04-wzory), ale macierz z **ostatniego segmentu**):
$$S_p = S_e\sqrt{1 + \mathbf x_\tau'(\mathbf X'\mathbf X)^{-1}_{k}\mathbf x_\tau},\qquad \mathbf x_\tau = [\tau,\ 1]'$$
Kolejność składowych wektora musi pasować do macierzy (najpierw $t$, potem 1 – jak w CROSS).

**Przykład z kolokwium („Nowak–księgi”, 3 segmenty, $T=17$):** $S_e^2 = (4{,}42+0{,}34+7{,}6)/(17-6) = 1{,}1236$; dla 2006 ($\tau=19$) i $(\mathbf X'\mathbf X)^{-1}_3 = \frac{1}{50}\begin{bmatrix}5&-75\\-75&1135\end{bmatrix}$: $\mathbf x'(\mathbf X'\mathbf X)^{-1}\mathbf x = (5\cdot361 - 2\cdot75\cdot19 + 1135)/50 = 1{,}8$, więc $S_p = \sqrt{1{,}1236\cdot 2{,}8} \approx 1{,}7737$.

#### 4. Estymacja integralna (alternatywa)
Cały model jedną regresją ze zmiennymi zero-jedynkowymi segmentów (jak sezonowość w [W5](#wyklad-05)): $y_t = \sum_i (a_i t + b_i) D_{it}$, gdzie $D_{it}=1$ gdy $t$ należy do segmentu $i$. Daje te same parametry, co osobne regresje.

### Pytania kontrolne

1. Skąd w tabeli CROSS odczytasz $n$ i $\sum t$?
2. Dlaczego CROSS sąsiednich segmentów można dodawać?
3. Statystyka Chowa wynosi 2,1, a $F_{kr}=4{,}10$. Czy punkt zwrotny jest istotny?
4. Z którego segmentu bierzesz macierz $(\mathbf X'\mathbf X)^{-1}$ do błędu ex ante?

<details><summary>Odpowiedzi</summary>

1. Prawy dolny róg (kolumna 1 × wiersz 1) to $n$; $\sum t$ to element $(t, 1)$.
2. Bo każdy element to suma po obserwacjach – suma po połączonym okresie = suma sum po segmentach.
3. Nie – $F < F_{kr}$, brak podstaw do odrzucenia $H_0$ (wystarczy jeden trend).
4. Z ostatniego – z niego liczymy prognozę.

</details>

---

## Uzupełnienie B – Metody analogowe (analogie przestrzenno-czasowe) <a id="uzup-analogie"></a>

> 🧩 **Uzupełnienie przygotowane na podstawie kolokwiów.** W notatkach metody analogowe pojawiają się tylko jako jeden z rodzajów procedur ([W1](#wyklad-01-pojecia)), a na kolokwium było zadanie obliczeniowe za 2 pkt. Procedura odtworzona z arkusza rozwiązań – **sprawdź z prowadzącym**, czy wymaga wariantu różnicowego.

### W skrócie

Gdy zjawisko w jednym kraju (regionie, firmie) **powtarza z opóźnieniem** to, co już wydarzyło się w innym (kraj „wiodący”), możemy przyszłość „podejrzeć” w historii kraju wiodącego. Szukamy takich krajów i takich przesunięć w czasie, dla których przebiegi są najbardziej podobne (najwyższa korelacja), a potem przenosimy zmiany.

### Kluczowe pojęcia <a id="uzup-analogie-pojecia"></a>

- **Analogia przestrzenno-czasowa** – podobieństwo przebiegu tego samego zjawiska w różnych obiektach, **przesunięte w czasie** (np. spożycie cukru w Polsce 2008–2018 przypomina Danię 2002–2012 → Dania „wyprzedza” Polskę o 6 lat).
- **Opóźnienie (przesunięcie)** $\tau$ – o ile lat obiekt wiodący wyprzedza prognozowany. Odczytujemy je z okresów podanych przy korelacji.
- **Miara podobieństwa** – współczynnik korelacji szeregów (w Excelu `WSP.KORELACJI`). Obiekty o niskiej korelacji (np. 0,33) **odrzucamy**.
- Inne analogie (teoria): historyczne (to samo zjawisko w przeszłości), biologiczne, symulacyjne.

### Wzory <a id="uzup-analogie-wzory"></a>

**Krok 1 – przesunięcie:** Polska $T$ ↔ obiekt $i$ w roku $T-\tau_i$.

**Krok 2 – prognozy cząstkowe (wariant różnicowy):**
$$\Delta_i = y_{PL}(T) - y_i(T-\tau_i),\qquad y^*_{PL,i}(T+h) = y_i(T-\tau_i+h) + \Delta_i$$

**Krok 3 – prognoza końcowa** – średnia ważona współczynnikami korelacji:
$$y^*_{PL}(T+h) = \frac{\sum_i r_i\, y^*_{PL,i}(T+h)}{\sum_i r_i}$$

*(Wariant ilorazowy, rzadziej: $y^*_{PL,i}(T+h) = y_{PL}(T)\cdot \frac{y_i(T-\tau_i+h)}{y_i(T-\tau_i)}$.)*

**Przykład (kolokwium 2019/20, cukier):** PL 2018 = 42. Niemcy (2001–2011, $r=0{,}9$) i W. Brytania (2001–2011, $r=0{,}93$) → przesunięcie 7 lat; Dania (2002–2012, $r=0{,}95$) → 6 lat.
- Δ: Niemcy $42-42=0$; Dania $42-42=0$; WB $42-43=-1$.
- 2020: Niemcy (2013) 38; Dania (2014) 39; WB (2013) $39-1=38$ → $\frac{0{,}9\cdot38+0{,}95\cdot39+0{,}93\cdot38}{2{,}78}\approx 38{,}34$.

### Pytania kontrolne

1. Korelacja Polski 2008–2018 z Belgią 2001–2011 – o ile lat Belgia wyprzedza Polskę?
2. Dlaczego kraj z korelacją 0,33 pomijamy?

<details><summary>Odpowiedzi</summary>

1. O 7 lat (2008 − 2001).
2. Przebieg jest za mało podobny – analogia nie jest wiarygodna i psułaby prognozę.

</details>

---

## Uzupełnienie C – Stacjonarność, ARMA, test ADF i Boxa-Pierce'a <a id="uzup-stacjonarnosc"></a>

> 🧩 **Uzupełnienie przygotowane na podstawie kolokwiów** – w programie przedmiotu jest „szeregi czasowe (stacjonarność)”, a na kolokwium 2019/20 były 4 pytania teoretyczne z tego bloku. Nie ma tego w notatkach z wykładów.

### W skrócie

Wiele metod prognozowania zakłada, że szereg jest **stacjonarny** – jego „zachowanie” (średnia, zmienność, zależność od przeszłości) nie zmienia się w czasie. Trzeba umieć: rozpoznać proces stacjonarny po wzorze, odróżnić AR od MA po funkcjach ACF/PACF, przeczytać raport testu **ADF** (pierwiastek jednostkowy) i zinterpretować test **Boxa-Pierce'a** (biały szum).

### Kluczowe pojęcia <a id="uzup-stacjonarnosc-pojecia"></a>

#### Stacjonarność (słaba)
- Stała średnia $E(y_t)=\mu$, stała wariancja, a kowariancja $\text{cov}(y_t, y_{t-k})$ zależy **tylko od odstępu** $k$, nie od $t$.
- **Biały szum** – ciąg nieskorelowanych zmiennych o średniej 0 i stałej wariancji (czysty losowy „szum”, nic do prognozowania).

#### Które procesy są stacjonarne? (pytanie z kolokwium)

| Proces | Wzór | Stacjonarny? |
|---|---|---|
| Błądzenie losowe (z dryfem) | $y_t = c + y_{t-1} + u_t$ | ❌ pierwiastek jednostkowy |
| AR(1) | $y_t = c + \phi y_{t-1} + u_t$ | ✅ gdy $\lvert\phi\rvert<1$ |
| Trend deterministyczny | $y_t = a + bt + u_t$ | ❌ średnia zależy od $t$ („trendostacjonarny”) |
| MA(q) | $y_t = u_t + \theta_1 u_{t-1}+\dots$ | ✅ **zawsze** |

#### AR(p) a MA(q) – jak rozpoznać

| | ACF (autokorelacja) | PACF (autokorelacja cząstkowa) |
|---|---|---|
| **AR(p)** | wygasa wykładniczo / zanikająca sinusoida | **urywa się po $p$** |
| **MA(q)** | **urywa się po $q$** | wygasa wykładniczo / sinusoida |

- Prognoza z **MA(q)** na więcej niż $q$ okresów naprzód = **średnia procesu** (model „nie pamięta” dalej niż $q$ szoków).

#### Integracja
- Szereg jest **zintegrowany stopnia $d$**, $I(d)$, gdy trzeba go $d$ razy zróżnicować ($\Delta y_t = y_t - y_{t-1}$), by stał się stacjonarny. Błądzenie losowe to $I(1)$.

### Wzory <a id="uzup-stacjonarnosc-wzory"></a>

#### 1. Test Boxa-Pierce'a (czy to biały szum?)
$$Q(m) = T\sum_{k=1}^m r_k^2 \ \sim\ \chi^2_m$$
- $H_0$: $\rho_1=\dots=\rho_m=0$ (biały szum), $H_1$: któraś autokorelacja $\ne 0$.
- $Q > \chi^2_{kr}$ → odrzucamy $H_0$ → **to nie jest** biały szum. $Q < \chi^2_{kr}$ → **biały szum**.
- Wersja Ljunga-Boxa: $Q' = T(T+2)\sum_{k=1}^m \frac{r_k^2}{T-k}$.

#### 2. Test ADF (Augmented Dickey–Fuller) – pierwiastek jednostkowy
Regresja testowa:
$$\Delta y_t = \delta\, y_{t-1} + \sum_{i=1}^{p}\gamma_i \Delta y_{t-i} + c\ (+\beta t) + u_t$$
- $H_0$: $\delta = 0$ → **pierwiastek jednostkowy → niestacjonarny**; $H_1$: $\delta < 0$ → stacjonarny.
- Statystyka $\tau$ = **t-Statistic przy $y_{t-1}$** (w raporcie EViews: wiersz `ZMIENNA(-1)`).
- Porównujemy z **wartościami krytycznymi MacKinnona** (podane nad raportem), **nie** z kolumną `Prob.` (ta zakłada zwykły rozkład t – w ADF jest błędna).
- **Decyzja:** $\tau < \tau_{kr}$ (bardziej ujemne) → odrzucamy $H_0$ → stacjonarny. $\tau > \tau_{kr}$ → jest pierwiastek jednostkowy.
- Opóźnione przyrosty $\Delta y_{t-i}$ („augmented”) dodaje się, by usunąć autokorelację reszt.

**Przykład z kolokwium:** $\tau = -2{,}554$; wartości krytyczne: 1%: $-3{,}499$, 5%: $-2{,}891$, 10%: $-2{,}582$. Ponieważ $-2{,}554 > -2{,}582$, nawet na 10% nie odrzucamy $H_0$ → w procesie jest **co najmniej jeden pierwiastek jednostkowy**.

### Pytania kontrolne

1. Czy $y_t = 3 + 1{,}2y_{t-1} + u_t$ jest stacjonarny?
2. PACF urywa się po 2. opóźnieniu, ACF wygasa. Jaki to proces?
3. W ADF $\tau=-4{,}1$, wartość krytyczna 5% to $-2{,}89$. Wniosek?

<details><summary>Odpowiedzi</summary>

1. Nie – $|\phi| = 1{,}2 > 1$ (proces eksplodujący).
2. AR(2).
3. $-4{,}1 < -2{,}89$ → odrzucamy $H_0$ → szereg stacjonarny.

</details>
