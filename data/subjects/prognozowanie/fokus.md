# Fokus egzaminacyjny – co faktycznie było na kolokwiach (2019/20, 2021/22)

Każda sekcja „## @id” pojawia się na górze notatek danego wykładu.

## @wstep
- To nie jest materiał „do zakucia”, tylko **narzędzia** używane w zadaniach: $R^2$, test $t$ (porównanie z wartością krytyczną!), stopnie swobody, logarytm i $e^x$.
- Na kolokwium wraca pułapka: **statystykę porównujemy z wartością krytyczną**, a z $\alpha = 0{,}05$ porównujemy tylko **p-value**.

## @wyklad-01
- **RMSE = średnie** (nie maksymalne!) odchylenie prognozy – pytanie zamknięte pojawiło się 2×.
- Względny błąd $\eta = RMSE / y^*$ i **dopuszczalność** względem progu (np. 4%, 5%, 10%).
- „Względna trafność prognoz wygasłych” = średnia z $|Y - Y^*|/Y$ (liczona w Excelu, 3 miejsca po przecinku) – **nie** RMSE.
- Theil i dekompozycja ($I_1^2$ – obciążenie, $I_2^2$ – elastyczność, $I_3^2$ – kierunek) – arkusz Excela na kolokwium 1.
- Prognoza vs symulacja – definicje (pytania teoretyczne).

## @wyklad-02
- **Średnia ruchoma k=4**: prognozy wygasłe + prognoza + **MAE** – zadanie z polami do uzupełnienia (Kol. 1 2021/22).
- Rozpoznanie z wykresu: poziom / trend / sezonowość → którą metodę prostą wybrać.
- Metody naiwne z tendencją (przyrost bezwzględny, tempo względne) – wzory na pamięć.

## @wyklad-03
- **Model Browna ręcznie**: $y^*_{t+1} = \alpha y_t + (1-\alpha)y^*_t$, $y^*_1 = y_1$ – pojawił się na **każdym** kolokwium 2019/20.
- **Model Holta w Excelu** ($F_1 = Y_1$, $S_1 = 0$): prognoza z dokładnością do 3 miejsc (klucz 14,05474) – było 3×.
- Kolejność: najpierw $F_t$, potem $S_t$; prognoza $= F_T + S_T$ (na $h$ okresów: $F_T + hS_T$).
- Winters – raczej teoria (kiedy addytywny/multiplikatywny).

## @wyklad-04
- 🔥 **Najważniejszy wykład** – ok. 40% wszystkich punktów.
- **Linearyzacja i powrót do modelu oryginalnego**: $\ln Y = a + bt$ → wykładniczy (stała stopa wzrostu ≈ $b\cdot100\%$); $\log Y = a + b\log X$ → potęgowy (elastyczność $b$). Uwaga na $\log$ (dziesiętny, stała $10^a$) vs $\ln$ ($e^a$)!
- **Raport Excela**: $R^2 = SS_{reg}/SS_{razem}$, $n = df_{razem} + 1$, $t = b/S(b)$ vs $t_{kr}$, SKR $= MS_{res}\cdot df_{res}$.
- **Prognoza z trendu**: poprawna numeracja $t$ (2018 przy t=1 w 1995 to $t=24$!).
- **Błąd ex ante** $S_p = S_e\sqrt{1 + \mathbf x'(\mathbf X'\mathbf X)^{-1}\mathbf x}$ – w Excelu (3 miejsca) i teoria (średnie odchylenie, liczony z modelu MNK).
- **Macierz CROSS → parametry MNK** (ręcznie, wyznacznik 2×2).
- Interpretacja paraboli (wierzchołek $-b/2a$, miejsca zerowe), hiperboli (asymptota), elastyczności w modelu potęgowym.
- Model potęgowy w Excelu (regresja na logarytmach) – parametr $b_2$ do 3 miejsc.

## @wyklad-05
- **Sezonowość multiplikatywna** (zadanie 3 pkt, 2×): brakujący wskaźnik (suma = liczba faz), zmiana między analogicznymi sezonami ($4\cdot$ współczynnik trendu), prognoza z poprawnym $t$.
- **Harmoniki** (2 pkt, 2×): $A_i^2 = a_i^2 + b_i^2$, udział w wariancji, okres harmoniki $= n/i$, ile harmonik do >90%.
- Pułapka zmiennych zero-jedynkowych, addytywna vs multiplikatywna – teoria.

## @wyklad-06
- **Logit – policzenie prawdopodobieństwa** dla konkretnego klienta: $p = 1/(1 + e^{-z})$, 3 miejsca po przecinku (Kol. 2 2021/22).
- Efekt krańcowy $\beta P(1-P)$, szansa $P/(1-P)$ – możliwe warianty.

## @wyklad-06b
- Na znanych kolokwiach **nie było** zadań z tobitu – wystarczy teoria: cenzurowanie vs obcięcie, 3 efekty cząstkowe, kiedy stosować.

## @uzup-segmentowe
- 🔥 Zadania za **1–4 pkt** na obu kolokwiach 2. stopnia:
  - **Test Chowa z tabel CROSS** (sumowanie CROSS, SKR, statystyka F) – wynik do 2 miejsc,
  - **Błąd ex ante w modelu segmentowym**: $S_e^2 = \sum SKR_i/(T - 2k)$, macierz z ostatniego segmentu (klucz 1,773748).

## @uzup-analogie
- Zadanie obliczeniowe 2 pkt (2019/20): przesunięcie czasowe z okresów korelacji, Δ, prognozy cząstkowe, średnia ważona korelacjami.

## @uzup-stacjonarnosc
- Pytania zamknięte (2019/20): które procesy są stacjonarne, własności MA(q)/AR(p), odczyt **raportu ADF** (τ vs wartości MacKinnona, nie Prob.!), test Boxa-Pierce’a.
