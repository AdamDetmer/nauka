# -*- coding: utf-8 -*-
"""
Generator bazy pytań: Prognozowanie i symulacje.
Uruchom:  python tools/build_prognozowanie.py
Wynik:    data/subjects/prognozowanie/questions.json

Wszystkie odpowiedzi liczbowe są LICZONE tutaj z danych (a dla zadań z kluczem
– sprawdzane z kluczem przez assert), więc po zmianie danych wystarczy uruchomić ponownie.

Pola pytania:
  id, lecture (id sekcji notatek), topic, type: single|multi|numeric,
  source: {type: exam|variant, label}, points, text (markdown+LaTeX),
  options + correct (indeksy)  |  answers: [{label, value, tol?, alts?}]
  explanation, note (np. "odpowiedź niepotwierdzona kluczem"), keepOrder
"""
import json, math, os
import numpy as np
from scipy import stats

OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'subjects', 'prognozowanie', 'questions.json')
Q = []

# ---------- źródła ----------
K1_19 = 'Kol. 1 2019/20'
K2_19 = 'Kol. 2 2019/20'
K1_21 = 'Kol. 1 2021/22'
K2_21 = 'Kol. 2 2021/22'
POPR = 'Poprawka 2019/20'

def exam(*labels): return {'type': 'exam', 'label': ' · '.join(labels)}
VAR = {'type': 'variant', 'label': 'wariant'}

def add(**kw):
    kw.setdefault('points', 1)
    assert kw['id'] not in {q['id'] for q in Q}, kw['id']
    if kw['type'] in ('single', 'multi'):
        assert kw['correct'] and max(kw['correct']) < len(kw['options'])
        if kw['type'] == 'single': assert len(kw['correct']) == 1
    Q.append(kw)

def num(label, value, tol=None, alts=None, unit=None):
    d = {'label': label, 'value': round(float(value), 6)}
    if tol is not None: d['tol'] = tol
    if alts: d['alts'] = [round(float(a), 6) for a in alts]
    if unit: d['unit'] = unit
    return d

def pl(x, d=3):
    """liczba w zapisie polskim"""
    s = f'{x:.{d}f}'.replace('.', ',')
    return s

def md_table(header, rows):
    h = '| ' + ' | '.join(map(str, header)) + ' |\n|' + '---|' * len(header) + '\n'
    return h + '\n'.join('| ' + ' | '.join(str(c).replace('.', ',') if isinstance(c, (int, float)) else str(c) for c in r) + ' |' for r in rows)

def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    XtX_inv = np.linalg.inv(X.T @ X)
    b = XtX_inv @ X.T @ y
    e = y - X @ b
    n, k = X.shape
    skr = float(e @ e)
    se2 = skr / (n - k)
    seb = np.sqrt(np.diag(XtX_inv) * se2)
    osk = float(((y - y.mean()) ** 2).sum())
    return dict(b=b, XtX_inv=XtX_inv, skr=skr, se=math.sqrt(se2), seb=seb, r2=1 - skr / osk, n=n, k=k, osk=osk)

def ex_ante(fit, x):
    x = np.asarray(x, float)
    return fit['se'] * math.sqrt(1 + x @ fit['XtX_inv'] @ x)

# ====================================================================
#  W1 – błędy ex post
# ====================================================================
add(id='e-w1-rmse-dopuszczalnosc', lecture='wyklad-01', topic='RMSE, dopuszczalność prognozy', type='multi',
    source=exam(K1_21, K2_19),
    text=r"""Stosując metody proste oszacowano prognozę pewnej wielkości **Y** w roku 2009 i na podstawie prognoz wygasłych uzyskano średni kwadratowy błąd prognozy *ex-post*. W wyniku obliczeń otrzymaliśmy: $y^*_{2009} = 24{,}1$ oraz $RMSE_{2009} = 0{,}996$, $T = 13$, $t_{KR} = t(0{,}05;11) = 2{,}201$.""",
    options=['Uzyskana prognoza jest dopuszczalna dla 4% progu dopuszczalnego błędu.',
             'Uzyskana prognoza może odchylać się od wartości, którą będzie można obserwować w 2009 roku **średnio** o 0,996 jednostki',
             'Uzyskana prognoza może odchylać się od wartości, którą będzie można obserwować w 2009 roku **maksymalnie** o 0,996 jednostki',
             'Prognozy odchylały się od wartości rzeczywistych średnio o 2,201.'],
    correct=[1],
    explanation=r"""Względny błąd: $\eta = \frac{RMSE}{y^*} = \frac{0{,}996}{24{,}1} \approx 4{,}13\% > 4\%$ → **niedopuszczalna** przy progu 4%.
RMSE to **średnie** (przeciętne) odchylenie, nie maksymalne. $t_{KR}=2{,}201$ to wartość krytyczna, a nie błąd – pułapka.""",
    note='Klucz nie był widoczny na zrzucie – odpowiedź ustalona merytorycznie.')

# warianty W1
y = np.array([120, 126, 131, 128, 135, 140]); f = np.array([118, 124, 133, 131, 132, 138])
q = y - f
rmse = math.sqrt((q ** 2).mean()); mae = abs(q).mean(); mape = (abs(q) / y).mean() * 100
I2 = (q ** 2).sum() / (y ** 2).sum()
add(id='v-w1-miary', lecture='wyklad-01', topic='RMSE, MAE, MAPE, Theil', type='numeric', source=VAR, points=2,
    text='Dla prognoz wygasłych (rzeczywistość $Y_t$, prognoza $Y^*_t$) policz miary błędu ex post. Wyniki z dokładnością do 3 miejsc.\n\n'
         + md_table(['t', 1, 2, 3, 4, 5, 6], [['$Y_t$', *y], ['$Y^*_t$', *f]]),
    answers=[num('RMSE', rmse), num('MAE', mae), num('MAPE [%]', mape), num('Współczynnik Theila $I$ (pierwiastek)', math.sqrt(I2))],
    explanation=rf"""Błędy $q_t = Y_t - Y^*_t$: {', '.join(map(str, q))}.
- RMSE $= \sqrt{{\frac{{1}}{{6}}\sum q^2}} = \sqrt{{{(q**2).sum()}/6}} = {pl(rmse)}$
- MAE $= \frac{{1}}{{6}}\sum|q| = {abs(q).sum()}/6 = {pl(mae)}$
- MAPE $= \frac{{1}}{{6}}\sum\left|\frac{{q}}{{Y}}\right|\cdot 100\% = {pl(mape)}\%$
- $I^2 = \frac{{\sum q^2}}{{\sum Y^2}} = {pl(I2, 6)}$, więc $I = {pl(math.sqrt(I2))}$""")

add(id='v-w1-prognoza-symulacja', lecture='wyklad-01', topic='Prognoza vs symulacja', type='multi', source=VAR,
    text='Które z poniższych zdań są **prognozami** w sensie definicji z wykładu (niepewny sąd bezwarunkowy o ściśle określonym momencie w przyszłości)?',
    options=['„Sprzedaż w grudniu 2027 r. wyniesie 120 tys. szt.”',
             '„Jeżeli NBP obniży stopy o 1 pkt proc., kredyty wzrosną o 8%.”',
             '„Kiedyś PKB na osobę w Polsce przekroczy 50 tys. euro.”',
             '„Inflacja CPI w czerwcu 2027 r. wyniesie 3,1%.”',
             '„Jutro dwa razy dwa będzie cztery.”'],
    correct=[0, 3],
    explanation='Prognoza musi być **bezwarunkowa**, mieć **determinantę czasową** i nieznaną z góry wartość logiczną. (b) to sąd warunkowy → symulacja; (c) brak daty; (e) wartość logiczna znana z góry.')

add(id='v-w1-theil-dekompozycja', lecture='wyklad-01', topic='Dekompozycja Theila', type='single', source=VAR,
    text=r'W dekompozycji współczynnika Theila składnik $I_1^2$ stanowi 70% całego $I^2$. Co jest głównym problemem prognoz?',
    options=['Prognozy są obciążone – systematycznie za wysokie lub za niskie (nieodgadnięta średnia)',
             'Prognozy nie odwzorowują siły wahań zmiennej (niedostateczna elastyczność)',
             'Prognozy nie podążają za kierunkiem zmian (niezgodność kierunku)',
             'Prognozy są idealne'],
    correct=[0],
    explanation=r'$I_1^2$ – obciążoność (różnica średnich $\bar Y - \bar Y^*$), $I_2^2$ – niedostateczna elastyczność ($S_r - S_p$), $I_3^2$ – niezgodność kierunku ($1-r$). Obciążenie można często usunąć, korygując prognozy o średni błąd.')

add(id='v-w1-dm', lecture='wyklad-01', topic='Test Diebolda–Mariano', type='multi', source=VAR,
    text='Metoda A ma RMSE = 4,1, metoda B ma RMSE = 4,5. Statystyka testu Diebolda–Mariano wynosi 0,8 (wartość krytyczna 1,96). Wskaż prawdziwe zdania.',
    options=['W próbie metoda A miała mniejsze błędy niż B',
             'Metoda A jest istotnie statystycznie lepsza od B',
             'Brak podstaw do stwierdzenia, że metody różnią się dokładnością',
             'Test DM można stosować tylko do modeli ekonometrycznych'],
    correct=[0, 2],
    explanation='Niższy RMSE **opisuje próbę**, a test DM sprawdza, czy różnica strat jest **istotna**. $|0{,}8| < 1{,}96$ → brak podstaw do odrzucenia $H_0$ o równej dokładności. DM działa dla dowolnych metod (naiwnej, średniej ruchomej, Holta…).')

add(id='v-w1-wzgledny-dopuszczalnosc', lecture='wyklad-01', topic='Dopuszczalność prognozy', type='numeric', source=VAR,
    text=r'Prognoza sprzedaży na przyszły kwartał wynosi $y^* = 250$ tys. zł, a RMSE prognoz wygasłych $S^* = 9{,}5$ tys. zł. Oblicz względny błąd $\eta$ [%] i oceń, czy prognoza **krótkoterminowa** (próg 5%) jest dopuszczalna.',
    answers=[num('$\\eta$ [%]', 9.5 / 250 * 100)],
    explanation=r'$\eta = \frac{S^*}{y^*}\cdot 100\% = \frac{9{,}5}{250}\cdot100\% = 3{,}8\% < 5\%$ → prognoza **dopuszczalna**.')

# ====================================================================
#  W2 – metody naiwne, średnie ruchome
# ====================================================================
add(id='e-w2-wykres-sezonowy', lecture='wyklad-02', topic='Dobór metody prostej', type='multi', source=exam(K1_21),
    text='Dla szeregu czasowego przedstawionego na wykresie (wartości odczytane z wykresu):\n\n'
         + md_table(['t', *range(1, 13)], [['y', 240, 430, 100, 230, 240, 430, 100, 230, 245, 425, 105, 235]])
         + '\n\nWykres: wyraźna powtarzalność co 4 okresy, stały średni poziom, brak trendu.',
    options=['Powinno stosować się metody proste odzwierciedlające średni poziom zjawiska i (zmienną) tendencję rozwojową',
             'Powinno stosować się metody proste odzwierciedlające średni poziom zjawiska i sezonowość',
             'Powinno stosować się metody proste odzwierciedlające wyłącznie odchylenia sezonowe (cykliczne)',
             'Powinno stosować się metody proste odzwierciedlające tylko średni poziom zjawiska'],
    correct=[1],
    explanation='Szereg ma **stały poziom** (brak trendu) i **sezonowość o okresie 4** → metoda musi uwzględniać poziom + sezonowość (np. średnia z analogicznych sezonów, tendencja z sezonowością – wzory 8–9 z W2).',
    note='Klucz nie był widoczny – odpowiedź ustalona merytorycznie.')

ys = [63, 64, 63, 66, 63, 64, 65, 62.5]
ma = [np.mean(ys[i - 4:i]) for i in range(4, 9)]
mae4 = np.mean([abs(ys[i] - ma[i - 4]) for i in range(4, 8)])
assert abs(ma[-1] - 63.625) < 1e-9 and abs(mae4 - 1) < 1e-9
add(id='e-w2-ma4', lecture='wyklad-02', topic='Średnia ruchoma, MAE', type='numeric', source=exam(K1_21), points=2,
    text='Sprzedaż multimedialnych programów do nauki języka angielskiego (szt.) w pewnej księgarni od stycznia do sierpnia kształtowała się jak poniżej. Stosując model **średniej ruchomej o stałej wygładzania k = 4** postaw prognozę dla września oraz wylicz MAE (Mean Absolute Error) tej prognozy.\n\n'
         + md_table(['miesiąc', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'], [['Y', *ys]]),
    answers=[num('Prognoza na wrzesień $Y^*_{IX}$', ma[-1]), num('MAE', mae4)],
    explanation=r"""Prognozy wygasłe (średnia z 4 poprzednich): V: $(63+64+63+66)/4=64$; VI: 64; VII: 64; VIII: $(66+63+64+65)/4 = 64{,}5$.
Wrzesień: $(63+64+65+62{,}5)/4 = 63{,}625$.
MAE $= \frac{|63-64|+|64-64|+|65-64|+|62{,}5-64{,}5|}{4} = \frac{1+0+1+2}{4} = 1$.""",
    note='Klucz nie był widoczny – wynik obliczony.')

# warianty W2
kop = [220.1, 252.1, 265.4]
add(id='v-w2-naiwne', lecture='wyklad-02', topic='Metody naiwne z tendencją', type='numeric', source=VAR, points=2,
    text='Kwartalne obroty firmy (tys. zł) wynosiły: I kw. 210,0; II kw. 228,5; III kw. 241,0. Wyznacz prognozę na IV kwartał metodą naiwną:\n\n'
         '1. z **jednookresową** tendencją (przyrost bezwzględny),\n2. z **przeciętnym przyrostem bezwzględnym** z całego okresu,\n3. z **przeciętnym tempem względnym** (średnia geometryczna).',
    answers=[num('1) jednookresowa', 241 + (241 - 228.5)), num('2) przeciętny przyrost', 241 + (241 - 210) / 2),
             num('3) przeciętne tempo', 241 * math.sqrt(241 / 210))],
    explanation=rf"""1. $241 + (241 - 228{{,}}5) = 253{{,}}5$
2. $\bar c = \frac{{241-210}}{{3-1}} = 15{{,}}5$ → $241 + 15{{,}}5 = 256{{,}}5$
3. $\bar c_{{wzgl}} = \sqrt{{241/210}} - 1 = {pl(math.sqrt(241/210)-1, 4)}$ → $241\cdot{pl(math.sqrt(241/210), 4)} = {pl(241*math.sqrt(241/210))}$""")

w = [0.5, 0.3, 0.2]; yy = [52, 55, 51, 58, 60]
add(id='v-w2-ma-wazona', lecture='wyklad-02', topic='Średnia ruchoma ważona', type='numeric', source=VAR,
    text=r'Szereg: 52, 55, 51, 58, 60. Wyznacz prognozę na okres 6 **ważoną średnią ruchomą** z 3 ostatnich obserwacji o wagach 0,5 (najnowsza), 0,3, 0,2.',
    answers=[num('$Y^*_6$', 0.5 * 60 + 0.3 * 58 + 0.2 * 51)],
    explanation=r'$Y^*_6 = 0{,}5\cdot60 + 0{,}3\cdot58 + 0{,}2\cdot51 = 30 + 17{,}4 + 10{,}2 = 57{,}6$. Najnowsza obserwacja dostaje największą wagę (postulat postarzania informacji).')

add(id='v-w2-sezon-naiwna', lecture='wyklad-02', topic='Tendencja z sezonowością', type='numeric', source=VAR,
    text=r'Sprzedaż kwartalna: rok 1: 40, 62, 35, 50; rok 2: 44, 67, 38, 55. Wyznacz prognozę na **I kwartał roku 3** metodą naiwną z sezonowością – wariant: ostatni przyrost między analogicznymi sezonami.',
    answers=[num('$Y^*$ (I kw. roku 3)', 44 + (44 - 40))],
    explanation=r'$Y^*_{I,3} = Y_{I,2} + (Y_{I,2} - Y_{I,1}) = 44 + (44 - 40) = 48$.')

add(id='v-w2-teoria', lecture='wyklad-02', topic='Metody naiwne – teoria', type='multi', source=VAR,
    text='Wskaż prawdziwe zdania o średniej ruchomej prostej rzędu $k$.',
    options=['Im większe $k$, tym silniej wygładzone są wahania przypadkowe',
             'Im większe $k$, tym szybciej prognoza reaguje na zmiany poziomu',
             'Dla szeregu z wyraźnym trendem prognozy z prostej średniej ruchomej są systematycznie opóźnione',
             'Każda z $k$ ostatnich obserwacji ma taką samą wagę $1/k$'],
    correct=[0, 2, 3],
    explanation='Duże $k$ = mocne wygładzanie, ale **wolna** reakcja. Przy trendzie średnia „nie nadąża” (prognozy zaniżone przy trendzie rosnącym). Wagi w średniej prostej są równe.')

# ====================================================================
#  W3 – wygładzanie wykładnicze
# ====================================================================
def brown(y, a, f1=None):
    f = [y[0] if f1 is None else f1]
    for t in range(1, len(y) + 1):
        f.append(a * y[t - 1] + (1 - a) * f[t - 1])
    return f  # f[t] = prognoza na okres t+1 (indeks od 0)

yb = [30, 33, 35, 37]
fb = brown(yb, 0.6)
rel = np.mean([abs(yb[t] - fb[t]) / yb[t] for t in range(1, 4)])
assert abs(fb[-1] - 35.688) < 1e-9 and abs(rel - 0.09032877) < 1e-7
add(id='e-w3-brown-prognoza', lecture='wyklad-03', topic='Model Browna', type='numeric', source=exam(K2_19, K1_19),
    text=r'Wartość (w setkach tys. zł) zawartych umów wypożyczeń samochodów w firmie usługowo-leasingowej w latach 1999–2002 kształtowała się następująco: 30, 33, 35, 37. Postaw prognozę umów na rok 2003, stosując model wygładzania wykładniczego dla $\alpha = 0{,}6$, przyjmując pierwszą prognozę równą pierwszej obserwacji.',
    answers=[num('$y^*_{2003}$', fb[-1], tol=0.35, alts=[36])],
    explanation=r"""$y^*_{t+1} = \alpha y_t + (1-\alpha) y^*_t$, $y^*_1 = y_1 = 30$:

| t | rok | Y | y* |
|---|---|---|---|
| 1 | 1999 | 30 | 30 |
| 2 | 2000 | 33 | 30 |
| 3 | 2001 | 35 | 31,8 |
| 4 | 2002 | 37 | 33,72 |
| 5 | 2003 | – | **35,688** |

W kluczu przyjęto odpowiedź **36 umów** (zaokrąglenie).""")

add(id='e-w3-brown-wzgledny', lecture='wyklad-03', topic='Brown + względna trafność prognoz wygasłych', type='numeric', source=exam(K1_19, POPR), points=2,
    text=r'Dane jak wyżej: 30, 33, 35, 37 (lata 1999–2002), $\alpha = 0{,}6$. Podaj błąd prognozy, stosując **względną trafność prognoz wygasłych**. Przyjmij pierwszą prognozę równą pierwszej obserwacji. Wynik z dokładnością do 3 miejsc po przecinku.',
    answers=[num('Błąd względny', rel)],
    explanation=r"""Względna trafność = średnia z $\left|\frac{Y_t - Y^*_t}{Y_t}\right|$ dla prognoz wygasłych $t = 2..4$ (w $t=1$ prognoza = obserwacja, więc to nie jest prawdziwa prognoza):
$$\frac13\left(\frac{3}{33} + \frac{3{,}2}{35} + \frac{3{,}28}{37}\right) = 0{,}0903$$
⚠️ Typowy błąd na kolokwium: wpisanie RMSE (2,739) albo błędu bezwzględnego (2,656) – dawało 0 pkt.""")

yk = [64, 63, 64, 65, 63, 64, 65, 62, 62]
fk = brown(yk, 0.6)
add(id='e-w3-brown-ksiegarnia', lecture='wyklad-03', topic='Model Browna', type='numeric', source=exam(K1_19 + ' (Excel, zad 4)'),
    text=r'Sprzedaż programów do nauki języka (szt.) od stycznia do września: 64, 63, 64, 65, 63, 64, 65, 62, 62. Postaw prognozę sprzedaży na październik, stosując model wygładzania wykładniczego dla $\alpha = 0{,}6$ ($y^*_1 = y_1$). Następnie oceń procentową trafność prognozy, wiedząc, że w październiku sprzedano 67 programów.',
    answers=[num('$y^*_X$', fk[-1]), num('Błąd względny realizacji [%]', abs(67 - fk[-1]) / 67 * 100)],
    explanation='Rekurencja Browna krok po kroku: ' + ', '.join(pl(x) for x in fk) + rf'. Trafność: $|67 - {pl(fk[-1])}|/67 = {pl(abs(67-fk[-1])/67*100, 2)}\%$.',
    note='Arkusz z pliku Excela do kolokwium – klucz nieznany, wynik obliczony.')

# Holt – dane z arkusza „zad 1”
yh = [10.2, 10.5, 10.4, 10.8, 11, 10.9, 11.3, 11.1, 11.3, 11.8, 11.5, 12, 11.9, 12.1, 12.3, 12.5, 12, 12.9, 13.2, 13, 13.5, 13.1, 13.8, 14]
def holt(y, a, b):
    F, S = [y[0]], [0.0]; fc = [None]
    for t in range(1, len(y)):
        fc.append(F[-1] + S[-1])
        Fn = a * y[t] + (1 - a) * (F[-1] + S[-1])
        S.append(b * (Fn - F[-1]) + (1 - b) * S[-1]); F.append(Fn)
    return F, S, fc
F, S, fc = holt(yh, 0.2, 0.6)
holt_fc = F[-1] + S[-1]
holt_rmse = math.sqrt(np.mean([(yh[t] - fc[t]) ** 2 for t in range(1, 24)]))
assert abs(holt_fc - 14.05474) < 1e-4, holt_fc
months = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']
add(id='e-w3-holt', lecture='wyklad-03', topic='Model Holta', type='numeric', source=exam(K1_19, K1_21, POPR), points=2,
    text=r'Tabela przedstawia sprzedaż odkurzaczy firmy X w miesiącach 2000–2001 (zaobserwowano tendencję rozwojową). Przy użyciu **modelu Holta** ($\alpha = 0{,}2$, $\beta = 0{,}6$) sporządź prognozę sprzedaży na styczeń 2002 dla wartości początkowych $F_1 = Y_1$ oraz $S_1 = 0$. Odpowiedź z dokładnością do 3 miejsc po przecinku.' + '\n\n'
         + md_table(['miesiąc', *months], [['2000', *yh[:12]], ['2001', *yh[12:]]]),
    answers=[num('Prognoza na I 2002', holt_fc)],
    explanation=rf"""$F_t = \alpha Y_t + (1-\alpha)(F_{{t-1}} + S_{{t-1}})$, $S_t = \beta(F_t - F_{{t-1}}) + (1-\beta)S_{{t-1}}$, prognoza $Y^*_{{T+1}} = F_T + S_T$.
Na końcu: $F_{{24}} = {pl(F[-1], 4)}$, $S_{{24}} = {pl(S[-1], 4)}$ → $Y^* = {pl(holt_fc, 5)}$ (klucz: 14,05474).
Dodatkowo (pkt b arkusza): RMSE prognoz wygasłych $t=2..24$ ≈ {pl(holt_rmse)}.
💡 W Excelu: kolumny F, S, Y* i przeciągnięcie formuł – bez pomyłki w kolejności $F$ przed $S$!""")

# warianty W3
yv = [40, 39, 42, 38, 39, 41]
fv = brown(yv, 0.3)
add(id='v-w3-brown', lecture='wyklad-03', topic='Model Browna', type='numeric', source=VAR,
    text=r'Szereg: 40, 39, 42, 38, 39, 41. Wyznacz prognozę na okres 7 modelem Browna z $\alpha = 0{,}3$, przyjmując $Y^*_1 = Y_1$.',
    answers=[num('$Y^*_7$', fv[-1])],
    explanation='Kolejne prognozy $Y^*_1..Y^*_7$: ' + '; '.join(pl(x) for x in fv) + '.')

F2, S2, fc2 = holt([20, 22, 23, 26, 27], 0.5, 0.4)
add(id='v-w3-holt', lecture='wyklad-03', topic='Model Holta', type='numeric', source=VAR, points=2,
    text=r'Szereg: 20, 22, 23, 26, 27. Model Holta z $\alpha = 0{,}5$, $\beta = 0{,}4$, $F_1 = Y_1$, $S_1 = 0$. Podaj $F_5$, $S_5$ oraz prognozę na okres 6 i 7.',
    answers=[num('$F_5$', F2[-1]), num('$S_5$', S2[-1]), num('$Y^*_6$', F2[-1] + S2[-1]), num('$Y^*_7$', F2[-1] + 2 * S2[-1])],
    explanation=r'Kolejno $F$: ' + '; '.join(pl(x) for x in F2) + r', $S$: ' + '; '.join(pl(x) for x in S2) + r'. Prognoza na $h$ okresów: $Y^*_{T+h} = F_T + h\cdot S_T$.')

add(id='v-w3-alfa', lecture='wyklad-03', topic='Współczynnik wygładzania', type='multi', source=VAR,
    text=r'Wskaż prawdziwe zdania o współczynniku $\alpha$ w modelu Browna.',
    options=[r'Duże $\alpha$ (bliskie 1) oznacza szybką reakcję na ostatnie obserwacje („krótka pamięć”)',
             r'Małe $\alpha$ silnie wygładza wahania przypadkowe',
             r'Przy $\alpha = 0{,}6$ trzy ostatnie obserwacje mają łącznie ok. 94% wagi',
             r'Model Browna dobrze prognozuje szereg z wyraźnym trendem',
             r'Prognoza Browna na kilka okresów naprzód jest stała (płaska)'],
    correct=[0, 1, 2, 4],
    explanation=r'Wagi: $\alpha(1-\alpha)^j$ → dla 0,6: 0,6 + 0,24 + 0,096 = 0,936. Model Browna jest dla szeregów **bez trendu i sezonowości** – przy trendzie nie nadąża (do tego jest Holt).')

add(id='v-w3-winters', lecture='wyklad-03', topic='Model Wintersa', type='multi', source=VAR,
    text='Model Wintersa (wersja multiplikatywna) – wskaż prawdziwe zdania.',
    options=['Uwzględnia poziom, trend i sezonowość', 'Ma trzy parametry wygładzania ($\\alpha$, $\\beta$, $\\gamma$)',
             'Wersję multiplikatywną stosujemy, gdy amplituda wahań sezonowych rośnie wraz z poziomem',
             'Nie wymaga wartości początkowych', 'Wskaźniki sezonowe w wersji multiplikatywnej oscylują wokół 0'],
    correct=[0, 1, 2],
    explanation='Winters = Holt + składnik sezonowy. Multiplikatywne wskaźniki oscylują wokół **1** (addytywne – wokół 0). Wartości początkowe są potrzebne dla poziomu, trendu i wszystkich wskaźników sezonowych.')

# ====================================================================
#  W4 – regresja, ex ante, modele nieliniowe
# ====================================================================
add(id='e-w4-depozyty-ln', lecture='wyklad-04', topic='Trend wykładniczy – linearyzacja', type='multi', source=exam(K1_19, K2_19, K1_21, POPR),
    text=r"""Oszacowano pomocniczy liniowy model ekonometryczny postaci:
$$\ln(Y) = \ln(27{,}3) - 0{,}15\cdot t$$
gdzie: Y – wartość depozytów złotowych w mln zł w latach 1990–98, t = 1 dla 1990 i $\Delta t = 1$. Zaznacz prawdziwe sformułowania:""",
    options=['Oryginalny model trendu depozytów złotowych to funkcja logarytmiczna',
             'Oryginalny model trendu depozytów złotowych to funkcja wykładnicza',
             'Zgodnie z modelem, wartość depozytów złotowych co roku malała o 15%',
             'Zgodnie z modelem, w 2017 roku spodziewamy się, że wartość depozytów osiągnie 31,7 mln',
             'Parametr −0,15 nazywa się stałą stopą wzrostu'],
    correct=[1, 2, 4],
    explanation=r"""Model oryginalny: $Y = 27{,}3\cdot e^{-0{,}15t}$ – **wykładniczy**. Parametr przy $t$ to **stała stopa wzrostu**: wzrost $t$ o 1 zmienia $Y$ o ok. $-0{,}15\cdot100\% = -15\%$ (klucz akceptuje 15%; dokładnie $e^{-0{,}15} - 1 = -13{,}9\%$).
2017 → $t = 28$: $27{,}3e^{-4{,}2} \approx 0{,}41$ mln, więc 31,7 mln to fałsz (31,7 to wynik z innego zadania – pułapka).""")

add(id='e-w4-potegowy-log', lecture='wyklad-04', topic='Model potęgowy – elastyczność', type='multi', source=exam(K1_19, K2_19, POPR),
    text=r"""Oszacowano pomocniczy liniowy model ekonometryczny postaci:
$$\log(W) = 1{,}2 + 0{,}13\cdot\log(D)$$
gdzie: W – roczne wydatki na produkt A (w 100 złotych), D – roczny dochód na osobę w tysiącach zł. Zaznacz prawdziwe sformułowania:""",
    options=['Zgodnie z modelem, wartość wydatków na produkt rosła o 1,3% przy wzroście dochodów o 10%',
             'Oryginalny model to funkcja potęgowa',
             'Przebieg zmienności tego modelu: krzywa **rosnąca, wklęsła** (rośnie coraz wolniej)',
             'Przebieg zmienności tego modelu: krzywa **malejąca, wypukła** (jak hiperbola opadająca do osi OX)',
             'Zgodnie z modelem, dla dochodu 20 tys. zł spodziewamy się wydatków na produkt A rzędu 1 460 zł'],
    correct=[0, 1, 2],
    explanation=r"""$W = 10^{1{,}2}\cdot D^{0{,}13}$ – **potęgowa**, parametr 0,13 to **elastyczność**: +1% dochodu → +0,13% wydatków, więc +10% → ok. +1,3%.
$0 < 0{,}13 < 1$ → funkcja rosnąca i wklęsła.
Dla $D = 20$: $\log W = 1{,}2 + 0{,}13\cdot\log 20 \approx 1{,}369$ → $W \approx 23{,}4$ (·100 zł ≈ 2340 zł) → 1460 zł fałsz.
*(W oryginale opcja b brzmiała „…trendu depozytów złotowych…” – błąd kopiuj-wklej w quizie, mimo to była uznana.)*""")

add(id='e-w4-ln-wykladniczy', lecture='wyklad-04', topic='Linearyzacja – powrót do modelu', type='single', source=exam(K2_21),
    text=r'Dana jest postać modelu pomocniczego po oszacowaniu: $\ln\hat Y = 2 + 0{,}1X_1 + 0{,}2X_2$. Modelem oryginalnym jest zatem:',
    options=[r'model potęgowy o postaci: $\hat Y = 2\cdot X_1^{0,1}\cdot X_2^{0,2}$', r'model potęgowy o postaci: $\hat Y = e^2\cdot X_1^{0,1}\cdot X_2^{0,2}$',
             r'model wykładniczy o postaci: $\hat Y = 2\cdot e^{0,1X_1+0,2X_2}$', r'model wykładniczy o postaci: $\hat Y = e^{2+0,1X_1+0,2X_2}$', 'żaden z powyższych'],
    correct=[3], keepOrder=True,
    explanation=r'Logarytm tylko po lewej stronie ($X$-y bez logarytmu) → model **wykładniczy**. $\hat Y = e^{2 + 0{,}1X_1 + 0{,}2X_2}$ (równoważnie $e^2\cdot e^{0{,}1X_1}\cdot e^{0{,}2X_2}$). Opcja c ma błąd: $2$ zamiast $e^2$.')

add(id='e-w4-log10-potegowy', lecture='wyklad-04', topic='Linearyzacja – powrót do modelu', type='single', source=exam(K2_21),
    text=r'Dana jest postać modelu pomocniczego po oszacowaniu: $\log\hat Y = 3 + 0{,}2\log X_1 - 0{,}4\log X_2$. Modelem oryginalnym jest zatem:',
    options=[r'model potęgowy o postaci: $\hat Y = 3\cdot X_1^{0,2}\cdot X_2^{-0,4}$', r'model potęgowy o postaci: $\hat Y = e^3\cdot X_1^{0,2}\cdot X_2^{-0,4}$',
             r'model wykładniczy o postaci: $\hat Y = 1000\cdot 10^{0,2X_1-0,4X_2}$', r'model wykładniczy o postaci: $\hat Y = e^{3+0,2X_1-0,4X_2}$', 'żaden z powyższych'],
    correct=[4], keepOrder=True,
    explanation=r'Logarytmy po obu stronach → model **potęgowy**. Logarytm **dziesiętny** ($\log$), więc stała to $10^3 = 1000$: $\hat Y = 1000\cdot X_1^{0,2}X_2^{-0,4}$. Takiej opcji nie ma (b ma $e^3$ – pułapka dla log naturalnego) → **żaden z powyższych**.')

cross = dict(yy=2454, xy=361, y=110, xx=63, x=17, n=5)
A = np.array([[63, 17], [17, 5]]); c = np.array([361, 110]); bb = np.linalg.solve(A, c)
assert np.allclose(bb, [-2.5, 30.5])
add(id='e-w4-cross', lecture='wyklad-04', topic='MNK z macierzy CROSS', type='single', source=exam(K1_21),
    text='W celu oszacowania parametrów strukturalnych modelu liniowego uzupełniono macierz CROSS:\n\n'
         + md_table(['CROSS', 'Y', 'X', 'const'], [['Y', 2454, '', ''], ['X', 361, 63, ''], ['const', 110, 17, 5]])
         + '\n\nModel ekonometryczny, mogący być podstawą prognozowania, ma zatem postać:',
    options=[r'$\hat Y = -2{,}5X + 30{,}5$', r'$\hat Y = 30{,}5X - 2{,}5$', r'$\hat Y = -65X + 793$', r'$\hat Y = 24613X + 6687$', r'$\hat Y = 946{,}65X + 257{,}19$', 'Żadne z powyższych'],
    correct=[0], keepOrder=True,
    explanation=r"""$\mathbf X'\mathbf X = \begin{bmatrix}63 & 17\\ 17 & 5\end{bmatrix}$, $\mathbf X'\mathbf y = \begin{bmatrix}361\\110\end{bmatrix}$, $\det = 63\cdot5 - 17^2 = 26$.
$a = \frac{5\cdot361 - 17\cdot110}{26} = \frac{-65}{26} = -2{,}5$; $\ b = \frac{63\cdot110 - 17\cdot361}{26} = \frac{793}{26} = 30{,}5$.
Opcja c to liczniki bez dzielenia przez wyznacznik – pułapka.""",
    note='Klucz nie był widoczny – wynik obliczony.')

add(id='e-w4-parabola', lecture='wyklad-04', topic='Parabola – interpretacja', type='multi', source=exam(K1_21),
    text=r'Oszacowano parabolę opisującą, jak zmienia się wydajność pracownika produkcyjnego (w sztukach na zmianę) w zależności od stażu pracy (w latach): $\hat Y = -X^2 + 35X + 200$. Które z poniższych sformułowań są słuszne?',
    options=['maksymalna wydajność wynosi około 506 sztuk wyrobu',
             'nie ma sensu prognozować wydajności pracownika pracującego 30 lat i więcej, bowiem model wskazuje ujemne wartości',
             'zgodnie z tym modelem wydajność pracownika początkowo rośnie wraz ze wzrostem stażu pracy, a następnie zaczyna spadać',
             'należy oczekiwać, że nowicjusz wykona 200 sztuk wyrobu w ciągu zmiany',
             'najwyższą wydajność osiągają pracownicy między 17 a 18 rokiem pracy',
             'nie ma sensu prognozować wydajności pracownika pracującego więcej niż 40 lat, bowiem model wskazuje ujemne wartości'],
    correct=[0, 2, 3, 4, 5],
    explanation=r"""Wierzchołek: $X^* = -\frac{b}{2a} = \frac{35}{2} = 17{,}5$; $\hat Y(17{,}5) = -306{,}25 + 612{,}5 + 200 = 506{,}25$.
$\hat Y(0) = 200$. Miejsca zerowe: $-X^2 + 35X + 200 = 0$ → $X = 40$ (dla $X > 40$ wartości ujemne). $\hat Y(30) = -900 + 1050 + 200 = 350 > 0$ → zdanie o 30 latach fałszywe.""",
    note='Klucz nie był widoczny – odpowiedź obliczona.')

add(id='e-w4-hiperbola', lecture='wyklad-04', topic='Hiperbola – interpretacja', type='multi', source=exam(K1_21),
    text=r'Na podstawie odpowiedzi studentów oszacowano model zależności uzyskanych ocen (Y) od czasu poświęconego na indywidualne przygotowanie się do egzaminu (X w godzinach): $\hat Y = 6 - \dfrac{15}{X}$. Które z poniższych wniosków są słuszne?',
    options=['postać analityczna modelu nie jest właściwa dla przedstawienia tego typu zależności, bowiem hiperbola nie jest funkcją ograniczoną',
             'z modelu wynika, że studenci poświęcający na naukę 15 godzin otrzymali średnio ocenę bdb',
             'aby oczekiwać wyniku 3,0 należałoby poświęcić na naukę przynajmniej 5 godzin',
             'model wskazuje, że wraz z wydłużaniem czasu na naukę uzyskiwana ocena podwyższa się, ale coraz wolniej i nie osiągnie granicznego poziomu wskazanego przez wyraz wolny',
             'model wskazuje, że wraz z wydłużaniem czasu na naukę uzyskiwana ocena obniża się'],
    correct=[1, 2, 3],
    explanation=r'$\hat Y(15) = 6 - 1 = 5$ (bdb). $6 - 15/X = 3$ → $X = 5$. Funkcja rosnąca (bo $-15/X$ rośnie), z asymptotą poziomą $Y = 6$ – jest ograniczona z góry, więc (a) fałsz.',
    note='Klucz nie był widoczny – odpowiedź obliczona.')

add(id='e-w4-elastycznosc-popyt', lecture='wyklad-04', topic='Model potęgowy – elastyczność', type='single', source=exam(K1_21),
    text=r'Dany jest model dla wielkości popytu (Y – w tys. zł): $Y = 20\cdot Cena^{-0,3}\cdot Dochód^{0,5}\cdot Reklama^{1,5}$. Zmienne objaśniające wyrażone były w zł. Jak zmieni się wartość popytu, jeżeli dochód przeciętny wzrósłby z 2000 zł do 2040 zł, zaś pozostałe czynniki nie zmieniłyby się?',
    options=['Dochód wzrósł o 40 jednostek, zatem (ceteris paribus) Y wzrośnie o około 40·0,5 = 20 tys. zł',
             'Dochód wzrósł o 2%, zatem zmienna Y powinna wzrosnąć (ceteris paribus) o około 2·0,5 jednostek',
             'Dochód wzrósł o 40 jednostek, zatem Y powinien wzrosnąć (ceteris paribus) o około 40·0,5% = 20%',
             'Dochód wzrósł o 2%, zatem zmienna Y powinna wzrosnąć (ceteris paribus) o około 2·0,5% = 1%'],
    correct=[3], keepOrder=True,
    explanation=r'W modelu potęgowym wykładnik to **elastyczność**: wzrost $X$ o 1% → zmiana $Y$ o $\beta\%$. $\frac{2040-2000}{2000} = 2\%$ → $Y$ rośnie o ok. $2\cdot0{,}5\% = 1\%$.',
    note='Klucz nie był widoczny – odpowiedź ustalona merytorycznie.')

add(id='e-w4-anova-r2', lecture='wyklad-04', topic='Raport Excela – R²', type='multi', source=exam(K1_19, K2_19, POPR),
    text='Na podstawie fragmentu raportu Excela wskaż prawidłowe sformułowania.\n\n**ANALIZA WARIANCJI**\n\n'
         + md_table(['', 'df', 'SS', 'MS', 'F', 'Istotność F'], [['Regresja', 1, '128,3320929', '128,3321', '129,5252', '2E-07'], ['Resztkowy', 11, '', '0,990789', '', ''], ['Razem', 12, '139,2307692', '', '', '']]),
    options=['Model jest źle dopasowany, gdyż nie mamy podanej wartości SKR', 'Model jest dobrze dopasowany do danych empirycznych',
             'Model jest dobrze dopasowany, gdyż MS dla reszt jest większe niż 0,9', 'Dopasowanie modelu wynosi około 92,17%',
             'Model jest źle dopasowany, gdyż dopasowanie modelu wynosi 7,83%'],
    correct=[1, 3],
    explanation=r'$R^2 = \frac{SS_{reg}}{SS_{razem}} = \frac{128{,}332}{139{,}231} = 0{,}9217$. SKR da się wyliczyć: $139{,}231 - 128{,}332 = 10{,}899$ (albo $MS_{res}\cdot df = 0{,}9908\cdot 11$). 7,83% to $\varphi^2 = 1 - R^2$ (współczynnik zbieżności) – nie „dopasowanie”.')

add(id='e-w4-tstat', lecture='wyklad-04', topic='Raport Excela – test t', type='multi', source=exam(K1_19, K2_19, POPR),
    text='Na podstawie fragmentu raportu Excela wskaż prawidłowe sformułowania.\n\n'
         + md_table(['', 'df', 'SS', 'MS'], [['Regresja', 1, '4084,609', '4084,609'], ['Resztkowy', 8, '', '350,9864'], ['Razem', 9, '6892,5', '']])
         + '\n\n' + md_table(['', 'Współczynniki', 'Błąd standardowy', 't Stat'], [['Przecięcie', '27,8', '12,79819', ''], ['Zmienna pom. Z1', '7,036364', '2,062615', '']]),
    options=['Model jest dobrze dopasowany do danych empirycznych, gdyż współczynnik determinacji wynosi ponad 0,9',
             'Model jest policzony na podstawie 9 obserwacji',
             'Na poziomie istotności 0,05 parametr przy zmiennej pom. Z1 jest istotnie różny od zera, gdyż statystyka t Stat jest wyższa niż 0,05',
             'Na poziomie istotności 0,05 parametr przy zmiennej pom. Z1 jest istotnie różny od zera, gdyż statystyka t Stat jest niższa niż 0,05',
             'Na poziomie istotności 0,05 parametr przy zmiennej pom. Z1 jest istotnie różny od zera, gdyż statystyka t Stat jest wyższa niż 2,306'],
    correct=[4],
    explanation=r'$t = \frac{7{,}036}{2{,}063} = 3{,}41 > t_{0,05;8} = 2{,}306$ → istotny. Statystykę $t$ porównujemy z wartością krytyczną, a z $\alpha = 0{,}05$ – **p-value**. $R^2 = 4084{,}6/6892{,}5 = 0{,}593$. df Razem $= n - 1 = 9$ → $n = 10$.')

add(id='e-w4-absolwenci', lecture='wyklad-04', topic='Trend liniowy – prognoza, R²', type='multi', source=exam(K1_19, K2_19, POPR),
    text=r"""Na podstawie informacji z lat 1995–2003 dotyczących liczby absolwentów pewnej uczelni (w tys. osób) uzyskano trend liniowy $Y = 1{,}3t + 0{,}5$, gdzie t = 1 dla 1995, a
$(\mathbf X'\mathbf X)^{-1} = \frac{1}{540}\begin{bmatrix}9 & -45\\ -45 & 285\end{bmatrix}$; SKR = 1,12; OSK = 102,52; T = 9 (SKR = suma kwadratów reszt).""",
    options=['Model jest dobrze dopasowany, gdyż SKR (suma kwadratów reszt) jest mniejsza niż 0,05',
             'Zgodnie z modelem, w 2017 roku spodziewamy się, że liczba absolwentów osiągnie 31,7 tys.',
             'Zgodnie z modelem, w 2018 roku spodziewamy się, że liczba absolwentów osiągnie 31,7 tys.',
             'Zgodnie z modelem spodziewamy się, że liczba absolwentów co roku zwiększa się o 1300 osób',
             'Model jest dobrze dopasowany, gdyż współczynnik determinacji wynosi około 0,989'],
    correct=[2, 3, 4],
    explanation=r'2018 → $t = 24$: $1{,}3\cdot24 + 0{,}5 = 31{,}7$ (2017 → $t=23$ → 30,4). Parametr 1,3 tys. = 1300 osób rocznie. $R^2 = 1 - \frac{SKR}{OSK} = 1 - \frac{1{,}12}{102{,}52} = 0{,}989$. SKR nie porównuje się z poziomem istotności.')

add(id='e-w4-exante-teoria', lecture='wyklad-04', topic='Błąd ex ante – teoria', type='multi', source=exam(K2_19),
    text='Błąd prognozy *ex-ante*:',
    options=['Jest oceną średniego odchylenia prognozy od „prawdziwej” wartości zmiennej', 'Może być liczony w oparciu o model oszacowany MNK',
             'Może być liczony pod warunkiem znajomości postawionej prognozy', 'Jest oceną maksymalnego odchylenia prognozy od „prawdziwej” wartości zmiennej'],
    correct=[0, 1],
    explanation=r"""$S_p = S_e\sqrt{1 + \mathbf x_\tau'(\mathbf X'\mathbf X)^{-1}\mathbf x_\tau}$ – liczony **przed** poznaniem realizacji, z modelu MNK; nie wymaga wartości samej prognozy (potrzebne są wartości zmiennych objaśniających $\mathbf x_\tau$). Mierzy **średnie** odchylenie.""",
    note='Klucz częściowy: zaznaczenie A, B, C dało 0,5 pkt → poprawne A i B.')

# zad 2 – udział pracujących w handlu
t9 = np.arange(1, 10); yh2 = np.array([7.1, 7.3, 7.2, 7.4, 7.5, 7.6, 7.6, 7.9, 7.9])
fit = ols(np.column_stack([t9, np.ones(9)]), yh2)
sp = ex_ante(fit, [11, 1])
assert abs(sp - 0.098882646) < 1e-6, sp
add(id='e-w4-exante-handel', lecture='wyklad-04', topic='Trend liniowy – błąd ex ante', type='numeric', source=exam(K1_19, POPR), points=2,
    text='W latach 1994–2002 zaobserwowano następujące wielkości udziału pracujących w handlu w ogólnej liczbie pracujących (w %):\n\n'
         + md_table(['Rok', *range(1994, 2003)], [['t', *t9], ['Udział', *yh2]])
         + '\n\nKlasyczną MNK wyznacz trend liniowy, sformułuj prognozę na rok 2004 i podaj **błąd ex ante** tej prognozy (3 miejsca po przecinku).',
    answers=[num('Prognoza na 2004', fit['b'] @ [11, 1]), num('Błąd ex ante $S_p$', sp)],
    explanation=rf"""$\hat Y_t = {pl(fit['b'][0], 1)}t + {pl(fit['b'][1], 1)}$, $SKR = {pl(fit['skr'], 2)}$, $S_e = \sqrt{{SKR/(9-2)}} = {pl(fit['se'], 4)}$.
2004 → $t = 11$: $y^* = 8{{,}}1$. $\mathbf x_\tau = [11;\,1]$, $\mathbf x'(\mathbf X'\mathbf X)^{{-1}}\mathbf x = {pl(np.array([11,1]) @ fit['XtX_inv'] @ np.array([11,1]), 4)}$.
$S_p = {pl(fit['se'], 4)}\cdot\sqrt{{1 + {pl(np.array([11,1]) @ fit['XtX_inv'] @ np.array([11,1]), 4)}}} = {pl(sp, 4)}$ (klucz: 0,098882646). Względny: $0{{,}}0989/8{{,}}1 = 1{{,}}22\%$ → dopuszczalna.
💡 Excel: `REGLINP(Y; t; PRAWDA; PRAWDA)` daje $S_e$; macierz `MACIERZ.ODW(MACIERZ.ILOCZYN(TRANSPONUJ(X);X))`.""")

# zad 5 – wyspy
isl = [('Nugu', 9, 6.7, 0.0577), ('Savo', 37, 8.4, 11.8), ('Three Sisters', 32, 12.2, 4.28), ('Mono', 43, 17.8, 28.1), ('Pavuvu/Baniko', 45, 28.8, 68),
       ('Borokua', 13, 36.4, 1.56), ('Nissan', 29, 38.9, 14.3), ('Bellona', 20, 97.6, 7.62), ('Rennell', 42, 104.4, 264), ('Sikaiana', 6, 108.5, 0.502),
       ('Ongtong Java', 9, 147, 3.69), ('Malaita', 69, 30, 1663), ('San Cristobal', 69, 30, 1193), ('Ndeni', 24, 225, 169), ('Espiritu Santo', 43, 384, 1520)]
SP = np.array([r[1] for r in isl]); X2 = np.array([r[2] for r in isl]); X3 = np.array([r[3] for r in isl])
fitw = ols(np.column_stack([np.ones(15), np.log(X2), np.log(X3)]), np.log(SP))
assert abs(fitw['b'][2] - 0.261262729) < 1e-6
add(id='e-w4-wyspy', lecture='wyklad-04', topic='Model potęgowy – estymacja', type='numeric', source=exam(K1_19, POPR), points=2,
    text=r'Dane: wyspy archipelagu Salomona – liczba gatunków ptaków (SP), odległość od źródłowego siedliska ($X_2$) i obszar wyspy ($X_3$). Oszacuj parametry funkcji $SP = A\,X_2^{b_1}X_3^{b_2}$ i podaj parametr $b_2$ (wpływ wielkości wyspy na liczbę gatunków) oraz $b_1$. Wyniki z dokładnością do 3 miejsc.' + '\n\n'
         + md_table(['Wyspa', 'l. gatunków', 'odległość', 'obszar'], [list(r) for r in isl]),
    answers=[num('$b_2$ (obszar)', fitw['b'][2]), num('$b_1$ (odległość)', fitw['b'][1])],
    explanation=rf"""Linearyzacja: $\ln SP = \ln A + b_1\ln X_2 + b_2\ln X_3$ → MNK na logarytmach (Excel: `REGLINP(LN(SP); LN(X2:X3))`).
Wynik: $\ln SP = {pl(fitw['b'][0], 4)} {pl(fitw['b'][1], 4)}\ln X_2 + {pl(fitw['b'][2], 4)}\ln X_3$, $R^2 = {pl(fitw['r2'], 3)}$, $A = e^{{{pl(fitw['b'][0], 4)}}} = {pl(math.exp(fitw['b'][0]), 2)}$.
Interpretacja $b_2$: wyspa większa o 1% → ok. {pl(fitw['b'][2], 2)}% więcej gatunków (elastyczność). Klucz: 0,261262729.
⚠️ Typowy błąd: wpisanie $R^2$ lub parametru z modelu bez logarytmów.""")

# zad 6 – Tajwan (Cobb-Douglas) – obliczone
tw = [(1958, 16607.7, 275.5, 17803.7), (1959, 17511.3, 274.4, 18096.8), (1960, 20171.2, 269.7, 18271.8), (1961, 20932.9, 267, 19167.3), (1962, 20406, 267.8, 19647.6),
      (1963, 20831.6, 275, 20803.5), (1964, 24806.3, 283, 22076.6), (1965, 26465.8, 300.7, 23445.2), (1966, 27403, 307.5, 24939), (1967, 28628.7, 303.7, 26713.7),
      (1968, 29904.5, 304.7, 29957.8), (1969, 27508.2, 298.6, 31585.9), (1970, 29035.5, 295.5, 33474.5), (1971, 29281.5, 299, 34821.8), (1972, 31535.8, 288.1, 41794.3)]
G = np.array([r[1] for r in tw]); L = np.array([r[2] for r in tw]); K = np.array([r[3] for r in tw])
fcd = ols(np.column_stack([np.ones(15), np.log(L), np.log(K)]), np.log(G))
fk_ = ols(np.column_stack([np.arange(1, 16), np.ones(15)]), K)
K73 = fk_['b'] @ [16, 1]
G73 = math.exp(fcd['b'] @ [1, math.log(275), math.log(K73)])
add(id='e-w4-cobb-douglas', lecture='wyklad-04', topic='Funkcja Cobba-Douglasa', type='numeric', source=exam(K1_19 + ' (Excel, zad 6)'), points=2,
    text=r'PKB (GDP), zatrudnienie (Labor) i kapitał (Capital) w sektorze rolniczym Tajwanu 1958–1972. (1) Oszacuj $GDP = A\,X_2^{b_1}X_3^{b_2}$ ($X_2$ – zatrudnienie, $X_3$ – kapitał). (2) Przyjmując, że kapitał rośnie zgodnie z trendem liniowym, podaj prognozę kapitału na 1973 r. (3) Dla zatrudnienia 275,00 w 1973 r. podaj prognozę PKB.' + '\n\n'
         + md_table(['Rok', 'GDP', 'Labor', 'Capital'], [list(r) for r in tw]),
    answers=[num('$b_1$ (praca)', fcd['b'][1]), num('$b_2$ (kapitał)', fcd['b'][2]), num('Kapitał 1973', K73, tol=1), num('PKB 1973', G73, tol=max(5, G73 * 0.002))],
    explanation=rf"""$\ln GDP = {pl(fcd['b'][0], 4)} + {pl(fcd['b'][1], 4)}\ln L + {pl(fcd['b'][2], 4)}\ln K$ ($R^2 = {pl(fcd['r2'], 3)}$).
Suma elastyczności $b_1 + b_2 = {pl(fcd['b'][1] + fcd['b'][2], 3)}$ – {'rosnące' if fcd['b'][1] + fcd['b'][2] > 1 else 'malejące'} korzyści skali.
Trend kapitału: $\hat K_t = {pl(fk_['b'][0], 2)}t + {pl(fk_['b'][1], 2)}$ → 1973 ($t=16$): {pl(K73, 2)}.
PKB 1973 $= e^{{{pl(fcd['b'][0], 4)}}}\cdot 275^{{{pl(fcd['b'][1], 4)}}}\cdot {pl(K73, 1)}^{{{pl(fcd['b'][2], 4)}}} \approx {pl(G73, 1)}$.""",
    note='Arkusz z pliku Excela do kolokwium – nie wiadomo, o którą wartość pytano; wyniki obliczone.')

# zad 8 – Törnquist I
Xd = np.array([1 / 11, 1 / 10, 1 / 9, 1 / 8, 1 / 7, 1 / 6, 1 / 5, 1 / 4, 1 / 3, 1 / 2]); Yd = np.array([1 / 12, 1 / 13, 1 / 11, 1 / 10, 1 / 9, 1 / 9, 1 / 6, 1 / 6, 1 / 5, 1 / 4])
ft = ols(np.column_stack([1 / Xd, np.ones(10)]), 1 / Yd)  # 1/Y = (b/a)(1/X) + 1/a
a_t = 1 / ft['b'][1]; b_t = ft['b'][0] * a_t
Yf = a_t * 0.25 / (0.25 + b_t)
add(id='e-w4-tornquist', lecture='wyklad-04', topic='Funkcja Törnquista', type='numeric', source=exam(K1_19 + ' (Excel, zad 8)'), points=2,
    text=r'W 10 rodzinach zaobserwowano przeciętny roczny dochód osobisty (X) i roczny wydatek na żywność (Y), na osobę, jako ułamek kwoty 10 tys. zł. Wydatki zależą od dochodu zgodnie z **funkcją Törnquista I rodzaju** $Y = \dfrac{aX}{X + b}$. Wyznacz parametry $a$, $b$ oraz oszacuj wydatek (w zł) osoby o dochodzie 2,5 tys. zł.' + '\n\n'
         + md_table(['Dochód X', '1/11', '1/10', '1/9', '1/8', '1/7', '1/6', '1/5', '1/4', '1/3', '1/2'], [['Wydatek Y', '1/12', '1/13', '1/11', '1/10', '1/9', '1/9', '1/6', '1/6', '1/5', '1/4']]),
    answers=[num('$a$', a_t), num('$b$', b_t), num('Wydatek [zł]', Yf * 10000, tol=5)],
    explanation=rf"""Linearyzacja: $\frac1Y = \frac1a + \frac ba\cdot\frac1X$ → regresja $1/Y$ na $1/X$ (tu $1/X$ i $1/Y$ to liczby całkowite z tabeli!).
$\frac1Y = {pl(ft['b'][1], 4)} + {pl(ft['b'][0], 4)}\cdot\frac1X$ ($R^2 = {pl(ft['r2'], 3)}$) → $a = 1/{pl(ft['b'][1], 4)} = {pl(a_t, 4)}$, $b = {pl(ft['b'][0], 4)}\cdot a = {pl(b_t, 4)}$.
Dochód 2,5 tys. = 0,25 (w jednostkach 10 tys.): $Y = \frac{{{pl(a_t, 4)}\cdot0{{,}}25}}{{0{{,}}25 + {pl(b_t, 4)}}} = {pl(Yf, 4)}$ → ok. {pl(Yf*10000, 0)} zł.""",
    note='Arkusz z pliku Excela do kolokwium – klucz nieznany, wyniki obliczone.')

# zad 9 – regresja wieloraka
TWS = np.array([72.8, 77, 78.8, 70.4, 68.4, 80.8, 95.8, 82.2, 65.6, 62.2, 90.6, 85.2, 92.8, 98, 102.8, 89])
TVP = np.array([13, 11.2, 15.8, 10.2, 11.2, 17, 14.6, 14.6, 8.2, 8.4, 19, 16, 17.4, 16.4, 20.2, 17.6])
SAL = np.array([6, 9, 6.4, 6, 3.2, 9.4, 16.6, 13, 4.2, 3.4, 10.2, 14.4, 13.2, 18, 15.2, 19])
fm = ols(np.column_stack([np.ones(16), TVP, SAL]), TWS)
tst = fm['b'] / fm['seb']; tkr = stats.t.isf(0.025, 13)
xm = np.array([1, TVP.mean(), SAL.mean()])
spm = ex_ante(fm, xm)
add(id='e-w4-wieloraka', lecture='wyklad-04', topic='Regresja wieloraka – prognoza', type='numeric', source=exam(K1_19 + ' (Excel, zad 9)'), points=2,
    text='Tygodniowa sprzedaż TWS (tys. zł), wydatki na reklamę TV – TVP (tys. zł) i na prezentacje w salonach – SAL (tys. zł). Oszacuj $TWS = b_0 + b_1 TVP + b_2 SAL$, postaw prognozę sprzedaży na 17. tydzień przy **średnim** poziomie wydatków z poprzednich tygodni i podaj błąd ex ante. Oceń dopuszczalność przy progu 5%.\n\n'
         + md_table(['tydzień', *range(1, 17)], [['TWS', *TWS], ['TVP', *TVP], ['SAL', *SAL]]),
    answers=[num('$b_1$ (TVP)', fm['b'][1]), num('$b_2$ (SAL)', fm['b'][2]), num('Prognoza $y^*_{17}$', fm['b'] @ xm), num('Błąd ex ante $S_p$', spm)],
    explanation=rf"""$\widehat{{TWS}} = {pl(fm['b'][0], 3)} + {pl(fm['b'][1], 3)}\,TVP + {pl(fm['b'][2], 3)}\,SAL$, $R^2 = {pl(fm['r2'], 3)}$, $S_e = {pl(fm['se'], 3)}$.
Statystyki t: {pl(tst[1], 2)} i {pl(tst[2], 2)} vs $t_{{0,05;13}} = {pl(tkr, 3)}$.
Przy średnich $X$ prognoza = średnia $Y$ (prosta MNK przechodzi przez punkt średnich): $y^* = {pl(fm['b'] @ xm, 3)}$.
$S_p = S_e\sqrt{{1 + \mathbf x'(\mathbf X'\mathbf X)^{{-1}}\mathbf x}} = {pl(spm, 3)}$; względny $= {pl(spm / (fm['b'] @ xm) * 100, 2)}\%$ → {'dopuszczalna' if spm / (fm['b'] @ xm) < 0.05 else 'niedopuszczalna'} przy 5%.""",
    note='Arkusz z pliku Excela do kolokwium – klucz nieznany, wyniki obliczone (model bez korekty).')

# warianty W4
add(id='v-w4-cross', lecture='wyklad-04', topic='MNK z macierzy CROSS', type='numeric', source=VAR,
    text='Z macierzy CROSS wyznacz parametry modelu $\\hat Y = aX + b$ oraz SKR.\n\n'
         + md_table(['CROSS', 'Y', 'X', '1'], [['Y', 1406, '', ''], ['X', 470, 220, ''], ['1', 104, 40, 8]]),
    answers=[num('$a$', (8 * 470 - 40 * 104) / (8 * 220 - 1600)), num('$b$', (220 * 104 - 40 * 470) / (8 * 220 - 1600)),
             num('SKR', 1406 - ((8 * 470 - 40 * 104) / 160 * 470 + (220 * 104 - 40 * 470) / 160 * 104))],
    explanation=rf"""$\det = 8\cdot220 - 40^2 = 160$. $a = \frac{{8\cdot470 - 40\cdot104}}{{160}} = {pl((8*470-40*104)/160)}$, $b = \frac{{220\cdot104 - 40\cdot470}}{{160}} = {pl((220*104-40*470)/160)}$.
$SKR = \mathbf y'\mathbf y - \mathbf b'\mathbf X'\mathbf y = 1406 - (a\cdot470 + b\cdot104)$.""")

add(id='v-w4-wykladniczy', lecture='wyklad-04', topic='Trend wykładniczy – linearyzacja', type='multi', source=VAR,
    text=r'Oszacowano $\ln\hat Y = 3{,}2 + 0{,}08t$, gdzie $Y$ – sprzedaż (mln zł), $t = 1$ dla 2015. Wskaż prawdziwe zdania.',
    options=[r'Model oryginalny: $\hat Y = e^{3{,}2}\cdot e^{0{,}08t} \approx 24{,}5\cdot e^{0{,}08t}$',
             'Sprzedaż rośnie co roku o ok. 8% (dokładnie o ok. 8,3%)',
             'Sprzedaż rośnie co roku o 0,08 mln zł',
             r'Prognoza na 2025 r. ($t = 11$) wynosi ok. 59 mln zł',
             'Model oryginalny jest potęgowy'],
    correct=[0, 1, 3],
    explanation=rf'$e^{{3,2}} = {pl(math.exp(3.2), 2)}$. Stopa wzrostu $e^{{0,08}} - 1 = {pl((math.exp(0.08)-1)*100, 2)}\%$. Dla $t = 11$: $e^{{3,2 + 0,88}} = e^{{4,08}} = {pl(math.exp(4.08), 1)}$.')

fitv = ols(np.column_stack([np.arange(1, 9), np.ones(8)]), np.array([12, 14, 15, 15, 18, 19, 21, 22]))
spv = ex_ante(fitv, [10, 1])
add(id='v-w4-exante', lecture='wyklad-04', topic='Trend liniowy – błąd ex ante', type='numeric', source=VAR, points=2,
    text='Dla szeregu 12, 14, 15, 15, 18, 19, 21, 22 ($t = 1..8$) oszacuj trend liniowy MNK, postaw prognozę na $t = 10$ i policz błąd ex ante oraz względny błąd ex ante [%].',
    answers=[num('$y^*_{10}$', fitv['b'] @ [10, 1]), num('$S_p$', spv), num('Względny [%]', spv / (fitv['b'] @ [10, 1]) * 100)],
    explanation=rf"""$\hat y = {pl(fitv['b'][0], 4)}t + {pl(fitv['b'][1], 4)}$, $SKR = {pl(fitv['skr'], 4)}$, $S_e = \sqrt{{SKR/6}} = {pl(fitv['se'], 4)}$.
$\mathbf x' (\mathbf X'\mathbf X)^{{-1}}\mathbf x = {pl(np.array([10,1]) @ fitv['XtX_inv'] @ np.array([10,1]), 4)}$ → $S_p = {pl(spv, 4)}$.""")

add(id='v-w4-anova', lecture='wyklad-04', topic='Raport Excela – R², n', type='numeric', source=VAR,
    text='Fragment raportu Excela (ANALIZA WARIANCJI):\n\n'
         + md_table(['', 'df', 'SS', 'MS'], [['Regresja', 2, '540', '270'], ['Resztkowy', 17, '', '8'], ['Razem', 19, '', '']])
         + '\n\nPodaj liczbę obserwacji, SKR, $R^2$ oraz błąd standardowy reszt $S_e$.',
    answers=[num('n', 20), num('SKR', 136), num('$R^2$', 540 / 676), num('$S_e$', math.sqrt(8))],
    explanation=r'df Razem $= n - 1 = 19$ → $n = 20$. $SKR = MS_{res}\cdot df_{res} = 8\cdot17 = 136$. $SS_{razem} = 540 + 136 = 676$, $R^2 = 540/676 = 0{,}799$. $S_e = \sqrt{MS_{res}} = \sqrt 8 = 2{,}828$.')

add(id='v-w4-parabola', lecture='wyklad-04', topic='Parabola – interpretacja', type='numeric', source=VAR,
    text=r'Koszt jednostkowy (zł) w zależności od wielkości produkcji (tys. szt.): $\hat K = 0{,}5X^2 - 12X + 110$. Przy jakiej produkcji koszt jednostkowy jest minimalny i ile wynosi?',
    answers=[num('$X^*$ [tys. szt.]', 12), num('$K_{min}$ [zł]', 0.5 * 144 - 144 + 110)],
    explanation=r'$X^* = -\frac{b}{2a} = \frac{12}{2\cdot0{,}5} = 12$; $K(12) = 72 - 144 + 110 = 38$ zł. Gałęzie w górę ($a > 0$) → minimum.')

add(id='v-w4-niepewnosc', lecture='wyklad-04', topic='Przedział predykcji', type='multi', source=VAR,
    text='Wskaż prawdziwe zdania o błędzie ex ante w klasycznym modelu regresji.',
    options=[r'Błąd ex ante jest najmniejszy, gdy $\mathbf x_\tau$ jest równy średnim wartościom zmiennych objaśniających',
             'Im dalej wybiegamy w przyszłość (przy trendzie), tym większy błąd ex ante',
             'Przedział predykcji jest węższy niż przedział ufności dla średniej',
             'Jeśli przyszłe X są nieznane i też prognozowane, rzeczywista niepewność jest większa niż wynika ze wzoru klasycznego'],
    correct=[0, 1, 3],
    explanation=r"""Składnik $\mathbf x'(\mathbf X'\mathbf X)^{-1}\mathbf x$ rośnie z odległością od środka próby. Przedział predykcji zawiera dodatkowo wariancję nowego składnika losowego (+1 pod pierwiastkiem) – jest **szerszy**.""")

# ====================================================================
#  W5 – sezonowość
# ====================================================================
add(id='e-w5-murarskie-125', lecture='wyklad-05', topic='Sezonowość multiplikatywna', type='numeric', source=exam(K2_21, POPR), points=3,
    text=r"""Analizowano zamówienia na roboty murarskie w pewnym zakładzie w kolejnych kwartałach lat 1990–1995 i sformułowano model: $Y = (1{,}25\cdot t + 270)\cdot S(t)$, gdzie $S(I)=0{,}5$; $S(II)=1{,}1$; $S(III)=1{,}4$; $S(IV) = ?$
a) uzupełnij brakujące odchylenie sezonowe dla IV kwartału;
b) podaj, o ile zmienia się średnia liczba zamówień pomiędzy analogicznymi sezonami kolejnych cykli;
c) postaw prognozę na II kwartał 1996 r. (2 miejsca po przecinku).""",
    answers=[num('a) $S(IV)$', 1.0), num('b) zmiana', 5), num('c) prognoza II kw. 1996', 332.75)],
    explanation=r"""a) Multiplikatywnie wskaźniki sumują się do liczby faz: $0{,}5 + 1{,}1 + 1{,}4 + S(IV) = 4$ → $S(IV) = 1$.
b) Między analogicznymi kwartałami mijają 4 okresy: $4\cdot 1{,}25 = 5$.
c) $t = 1$ dla I kw. 1990 → II kw. 1996 to $t = 26$: $(1{,}25\cdot26 + 270)\cdot1{,}1 = 302{,}5\cdot1{,}1 = 332{,}75$.
⚠️ Najczęstszy błąd: zła numeracja $t$ (np. $t = 25$ lub 27).""")

add(id='e-w5-murarskie-10', lecture='wyklad-05', topic='Sezonowość multiplikatywna', type='numeric', source=exam(K2_19), points=3,
    text=r"""Zamówienia na roboty murarskie w kolejnych kwartałach lat 1990–1995: model $Y = (1{,}0\cdot t + 270)\cdot S(t)$, gdzie $S(I)=0{,}6$; $S(II)=1{,}1$; $S(III)=1{,}4$; $S(IV) = ?$
a) uzupełnij $S(IV)$; b) o ile zmienia się średnia liczba zamówień pomiędzy analogicznymi sezonami kolejnych cykli; c) prognoza na **III kwartał 1996**.""",
    answers=[num('a) $S(IV)$', 0.9), num('b) zmiana', 4), num('c) prognoza III kw. 1996', 415.8)],
    explanation=r'a) $4 - 0{,}6 - 1{,}1 - 1{,}4 = 0{,}9$. b) $4\cdot1{,}0 = 4$. c) III kw. 1996 → $t = 27$: $(27 + 270)\cdot1{,}4 = 415{,}8$.',
    note='Na kolokwium 2019/20 odpowiedzi 1,6; 1; 40 dały 0 pkt – wynik obliczony analogicznie do klucza wersji 2021/22.')

harm = [(-0.04254, 0.651912), (-0.30311, -0.525), (-1.8, 2.233333), (0.274241, 0.025), (0.592543, -0.18525), (0, 0.85)]
A2 = [a * a + b * b for a, b in harm]
order = sorted(range(6), key=lambda i: -A2[i])
assert order[:2] == [2, 5]
add(id='e-w5-harmoniki', lecture='wyklad-05', topic='Analiza harmoniczna', type='numeric', source=exam(K2_21, K2_19), points=2,
    text=r'Kwartalna sprzedaż konserw (3 lata danych, $n = 12$). Trend: SPRZEDAŻ = 0,005t + 1,515. Ze względu na sezonowość opisano zjawisko harmonikami o stałej amplitudzie. Tabela – od harmoniki o najdłuższym okresie (3 lata) do najkrótszego:' + '\n\n'
         + md_table(['nr', '$a_i$ (sin)', '$b_i$ (cos)'], [[i + 1, a, b] for i, (a, b) in enumerate(harm)])
         + '\n\nNajwiększy udział w wyjaśnieniu zjawiska ma harmonika nr __ opisująca cykl oparty na __ kwartałach. Kolejna – nr __ (cykl __ kwartałów). Aby wyjaśnić ponad 90% zmienności sezonowej, należy użyć łącznie __ harmonik.',
    answers=[num('1. harmonika nr', 3, tol=0), num('…cykl [kwartały]', 4, tol=0), num('2. harmonika nr', 6, tol=0), num('…cykl [kwartały]', 2, tol=0), num('Liczba harmonik >90%', 3, tol=0)],
    explanation=r"""Amplituda$^2$: $A_i^2 = a_i^2 + b_i^2$ → """ + ', '.join(f'$A_{i+1}^2={pl(v, 3)}$' for i, v in enumerate(A2)) + r""".
Udział harmoniki ~ $A_i^2$ / suma. Największe: nr 3 (≈80%), nr 6 (≈7%), potem nr 1 (≈4%) → razem > 90% przy **3** harmonikach.
Okres harmoniki $i$: $n/i$ = 12/3 = **4 kwartały** (cykl roczny), 12/6 = **2 kwartały**.""")

add(id='v-w5-addytywna', lecture='wyklad-05', topic='Wskaźniki sezonowości – addytywne', type='numeric', source=VAR, points=2,
    text=r'Surowe efekty sezonowe (model addytywny, dane kwartalne) wynoszą: $-8{,}3$; $+12{,}3$; $-5{,}7$; $-1{,}3$. Oczyść je (postulat normalizacji) i postaw prognozę na II kwartał, jeśli trend w tym okresie wynosi 150.',
    answers=[num('Oczyszczony efekt II kw.', 12.3 + 0.75), num('Prognoza II kw.', 150 + 13.05)],
    explanation=r'Suma surowych $= -3$, średnia $-0{,}75$ → od każdego odejmujemy $-0{,}75$ (dodajemy 0,75). II kw.: $12{,}3 + 0{,}75 = 13{,}05$. Prognoza: $150 + 13{,}05 = 163{,}05$.')

add(id='v-w5-multiplikatywna', lecture='wyklad-05', topic='Wskaźniki sezonowości – multiplikatywne', type='numeric', source=VAR, points=2,
    text=r'Surowe wskaźniki sezonowości (model multiplikatywny, kwartały): 0,82; 1,15; 1,25; 0,86. Oczyść je i postaw prognozę na III kwartał, jeśli wartość trendu wynosi 400.',
    answers=[num('Oczyszczony wskaźnik III kw.', 1.25 / (4.08 / 4)), num('Prognoza III kw.', 400 * 1.25 / 1.02)],
    explanation=r'Suma $= 4{,}08$, średnia $1{,}02$ → dzielimy każdy przez 1,02. III kw.: $1{,}25/1{,}02 = 1{,}2255$. Prognoza: $400\cdot1{,}2255 = 490{,}2$.')

add(id='v-w5-dummy', lecture='wyklad-05', topic='Zmienne zero-jedynkowe', type='multi', source=VAR,
    text=r'Modelujesz kwartalną sprzedaż: $Y_t = \beta t + \sum_j \gamma_j Z_{jt} + \alpha_0 + \varepsilon_t$. Wskaż prawdziwe zdania.',
    options=['Nie można jednocześnie użyć wyrazu wolnego i wszystkich czterech zmiennych $Z_1..Z_4$',
             'Przyczyną problemu jest doskonała współliniowość ($Z_1+Z_2+Z_3+Z_4 = 1$)',
             'Parametr przy $Z_j$ mierzy efekt sezonu $j$ (względem pominiętego sezonu, jeśli jest wyraz wolny)',
             'Zmienne zero-jedynkowe nadają się tylko do sezonowości multiplikatywnej'],
    correct=[0, 1, 2],
    explanation='To **pułapka zmiennych zero-jedynkowych** – $(\\mathbf X\'\\mathbf X)^{-1}$ nie istnieje. Usuwamy wyraz wolny albo jedną zmienną $Z_j$.')

add(id='v-w5-addytywna-multipl', lecture='wyklad-05', topic='Addytywna vs multiplikatywna', type='single', source=VAR,
    text='Sprzedaż firmy szybko rośnie, a wahania sezonowe w sztukach z roku na rok są coraz większe (stały procent poziomu). Który model sezonowości wybrać?',
    options=['Multiplikatywny: $Y = S\\cdot C$', 'Addytywny: $Y = S + C$', 'Bez znaczenia – oba dadzą to samo', 'Model Browna'],
    correct=[0],
    explanation='Stałe są **ilorazy** (wahania rosną wraz z poziomem, efekt „lejka”) → multiplikatywny. Addytywny, gdy stałe są **różnice** w jednostkach.')

add(id='v-w5-harmonika-okres', lecture='wyklad-05', topic='Analiza harmoniczna', type='numeric', source=VAR,
    text=r'Dane miesięczne z 2 lat ($n = 24$). Harmonika nr 2 ma $a_2 = 3$, $b_2 = 4$. Podaj okres tej harmoniki (w miesiącach) i jej amplitudę.',
    answers=[num('Okres [mies.]', 12, tol=0), num('Amplituda', 5)],
    explanation=r'Okres $= n/i = 24/2 = 12$ miesięcy (cykl roczny). $A = \sqrt{a^2 + b^2} = \sqrt{9 + 16} = 5$.')

# ====================================================================
#  W6 – logit / probit
# ====================================================================
coef = dict(X3=0.001161, X2=0.00108, X1=2.44754, c=-14.5)
def plog(x3, x2, x1):
    z = coef['c'] + coef['X1'] * x1 + coef['X2'] * x2 + coef['X3'] * x3
    return 1 / (1 + math.exp(-z)), z
p4, z4 = plog(600, 14015.55, 0); p2, z2 = plog(400, 3200, 2)
assert round(p4, 3) == 0.791 and round(p2, 3) == 0.003
add(id='e-w6-logit-kredyt', lecture='wyklad-06', topic='Logit – prawdopodobieństwo', type='numeric', source=exam(K2_21), points=2,
    text='Szacowano prawdopodobieństwo niespłacenia kredytu. Na podstawie dochodu (X3), wielkości kredytu (X2) i kategorii ryzyka ze scoringu (X1, od 0 – brak ryzyka do 4 – wysokie) oszacowano model **logitowy**:\n\n'
         + md_table(['X3', 'X2', 'X1', 'w. wolny'], [['0,001161', '0,00108', '2,44754', '-14,5']]) + '\n\nKlienci:\n\n'
         + md_table(['Klient', 'X3', 'X2', 'X1'], [[1, 300, '5713,55', 4], [2, 400, '3200,00', 2], [3, 500, '4515,25', 1], [4, 600, '14015,55', 0]])
         + '\n\nPodaj prawdopodobieństwo niespłacenia dla klienta 4 i klienta 2 (3 miejsca po przecinku).',
    answers=[num('Klient 4', p4, tol=0.0015), num('Klient 2', p2, tol=0.0015)],
    explanation=rf"""$z = -14{{,}}5 + 2{{,}}44754X_1 + 0{{,}}00108X_2 + 0{{,}}001161X_3$, $\;p = \frac{{e^z}}{{1 + e^z}} = \frac{{1}}{{1 + e^{{-z}}}}$.
Klient 4: $z = {pl(z4, 4)}$ → $p = {pl(p4, 4)}$. Klient 2: $z = {pl(z2, 4)}$ → $p = {pl(p2, 4)}$.
💡 Excel: `=1/(1+EXP(-z))`.""")

add(id='v-w6-logit-efekt', lecture='wyklad-06', topic='Logit – efekt krańcowy', type='numeric', source=VAR,
    text=r'W modelu logitowym $\ln\frac{P}{1-P} = -3 + 0{,}05X$ ($X$ – dochód w setkach zł). Dla $X = 50$ policz prawdopodobieństwo, szansę oraz efekt krańcowy $\partial P/\partial X$.',
    answers=[num('$P$', 1 / (1 + math.exp(0.5))), num('Szansa $P/(1-P)$', math.exp(-0.5)), num('Efekt krańcowy', 0.05 * (1 / (1 + math.exp(0.5))) * (1 - 1 / (1 + math.exp(0.5))), tol=0.0002)],
    explanation=rf'$z = -3 + 2{{,}}5 = -0{{,}}5$; $P = 1/(1+e^{{0,5}}) = {pl(1/(1+math.exp(0.5)), 4)}$; szansa $= e^z = {pl(math.exp(-0.5), 4)}$; efekt $= \beta P(1-P) = 0{{,}}05\cdot{pl(1/(1+math.exp(0.5)),4)}\cdot{pl(1-1/(1+math.exp(0.5)),4)} = {pl(0.05*(1/(1+math.exp(0.5)))*(1-1/(1+math.exp(0.5))), 5)}$.')

add(id='v-w6-lpm', lecture='wyklad-06', topic='LPM, probit, logit – teoria', type='multi', source=VAR,
    text='Wskaż prawdziwe zdania o modelach wyboru dyskretnego.',
    options=['Liniowy model prawdopodobieństwa może dawać „prawdopodobieństwa” spoza przedziału [0; 1]',
             'W LPM składnik losowy jest heteroskedastyczny',
             'W logicie efekt krańcowy jest największy przy P = 0,5 i wynosi wtedy β/4',
             'Parametry probitu i logitu interpretujemy wprost jako zmianę prawdopodobieństwa',
             'Parametry logitu są zwykle ok. 1,6 razy większe niż probitu'],
    correct=[0, 1, 2, 4],
    explanation='W probicie/logicie interpretujemy **znak** parametru i efekty krańcowe, a nie wielkość parametru wprost (skala zależy od normalizacji wariancji).')

add(id='v-w6-probit', lecture='wyklad-06', topic='Probit – prawdopodobieństwo', type='numeric', source=VAR,
    text=r'W modelu probitowym $\mathbf x\boldsymbol\beta = 0{,}8$ dla danego klienta. Podaj prawdopodobieństwo $P = \Phi(0{,}8)$ oraz – dla porównania – wartość logitu $1/(1+e^{-0{,}8})$.',
    answers=[num('Probit $\\Phi(0,8)$', stats.norm.cdf(0.8)), num('Logit', 1 / (1 + math.exp(-0.8)))],
    explanation=rf'$\Phi(0{{,}}8) = {pl(stats.norm.cdf(0.8), 4)}$ (Excel: `ROZKŁAD.NORMALNY.S(0,8;PRAWDA)`); logit: {pl(1/(1+math.exp(-0.8)), 4)}. Przy tym samym $\mathbf x\boldsymbol\beta$ dają różne wartości, bo parametry probitu i logitu mają inne skale.')

# W6b – tobit
add(id='v-w6b-tobit', lecture='wyklad-06b', topic='Model tobitowy – teoria', type='multi', source=VAR,
    text='Wskaż prawdziwe zdania o modelu tobitowym.',
    options=['Stosujemy go, gdy zmienna zależna jest ocenzurowana (np. wiele zer w wydatkach)',
             'KMNK na całej próbie daje obciążone oszacowania parametrów',
             'Szacujemy go metodą największej wiarygodności',
             'Literatura sugeruje go, gdy ocenzurowaniu podlega ok. 25–75% obserwacji',
             'Obcięcie próby i cenzurowanie to to samo'],
    correct=[0, 1, 2, 3],
    explanation='Przy **cenzurowaniu** znamy X dla wszystkich, a Y tylko „na granicy”; przy **obcięciu** obserwacje spoza zakresu w ogóle znikają z próby.')

add(id='v-w6b-efekty', lecture='wyklad-06b', topic='Model tobitowy – efekty cząstkowe', type='multi', source=VAR,
    text='Model tobitowy wydatków na leki (cenzurowanie w 0). Jakie trzy typy efektów cząstkowych można policzyć dla zmiennej „wiek”?',
    options=['Wpływ na prawdopodobieństwo, że wydatki są dodatnie', 'Wpływ na wydatki osób, które już kupują leki (warunkowa wartość oczekiwana)',
             'Wpływ na przeciętne wydatki w całej populacji (bezwarunkowa wartość oczekiwana)', 'Wpływ na wariancję składnika losowego'],
    correct=[0, 1, 2],
    explanation='Trzy efekty: na $P(y>0)$, na $E(y\\mid y>0)$ i na $E(y)$ – ten ostatni łączy oba kanały.')

# ====================================================================
#  Uzupełnienie A – segmentowe
# ====================================================================
NOWAK_TXT = r"""W pewnym niewielkim mieście od 1988 roku usługi doradztwa rachunkowego prowadziła tylko jedna firma „Nowak–księgi”. Na podstawie obserwacji przychodów (Y, tys. zł) z lat 1988–2004 (**t = 1 w 1988**) oszacowano trend globalny:
$\hat Y_t = 1{,}38t + 23{,}77$, $OSK = 1451{,}1$, $SKR = 668{,}6$.
Od 1994 do 1999 r. włącznie działała też konkurencyjna firma, więc oszacowano trend segmentowy z trzech segmentów liniowych (punkty zwrotne: 1994 i 2000):
- Segment 1: $\hat Y_t = 5{,}8t + 10{,}5$, $SKR_1 = 4{,}42$, $RSK_1 = 582{,}9$
- Segment 2: $\hat Y_t = -1{,}5t + 48{,}3$, $SKR_2 = 0{,}34$, $RSK_2 = 37{,}16$
- Segment 3: $\hat Y_t = 4{,}8t - 27$, $SKR_3 = 7{,}6$, $RSK_3 = 230{,}4$, zaś $(\mathbf X'\mathbf X)_3^{-1} = \frac{1}{50}\begin{bmatrix}5 & -75\\ -75 & 1135\end{bmatrix}$"""
sp_seg = math.sqrt((4.42 + 0.34 + 7.6) / 11 * (1 + (5 * 361 - 2 * 75 * 19 + 1135) / 50))
assert abs(sp_seg - 1.773748) < 1e-6
add(id='e-seg-exante', lecture='uzup-segmentowe', topic='Trend segmentowy – błąd ex ante', type='numeric', source=exam(K2_21, K2_19, POPR),
    text=NOWAK_TXT + '\n\nDla oszacowanego modelu oblicz **błąd ex-ante prognozy na 2006 rok** (4 miejsca po przecinku).',
    answers=[num('$S_p$ (2006)', sp_seg, tol=0.0006)],
    explanation=r"""1. Prognoza z ostatniego segmentu: 2006 → $\tau = 19$, $y^* = 4{,}8\cdot19 - 27 = 64{,}2$.
2. $S_e^2 = \frac{\sum SKR_i}{T - 6} = \frac{4{,}42 + 0{,}34 + 7{,}6}{17 - 6} = 1{,}1236$ (3 segmenty × 2 parametry).
3. $\mathbf x_\tau = [19;\ 1]$: $\mathbf x'(\mathbf X'\mathbf X)_3^{-1}\mathbf x = \frac{5\cdot361 - 2\cdot75\cdot19 + 1135}{50} = 1{,}8$.
4. $S_p = \sqrt{1{,}1236\cdot(1 + 1{,}8)} = 1{,}7737$ (klucz: 1,773748).
⚠️ Odpowiedzi 584,6092 i 0,0225 były błędne (złe zakresy w Excelu / SKR globalny).""")

S1 = (557.69, 195, 57.7, 91, 21, 6); S2 = (682.27, 788.8, 73.5, 924, 84, 8); S3 = (570.59, 1025.5, 58.5, 1855, 105, 6)
def seg(yy, ty, y_, tt, t_, n):
    A_ = np.array([[tt, t_], [t_, n]]); c_ = np.array([ty, y_]); b_ = np.linalg.solve(A_, c_); return b_, yy - b_ @ c_
def chow(a_, b_):
    n = a_[5] + b_[5]
    o = seg(*[x + z for x, z in zip(a_, b_)])[1]; s = seg(*a_)[1] + seg(*b_)[1]
    return (o - s) / 2 / (s / (n - 4)), o, s, n
F69, o69, s69, n69 = chow(S1, S2); F77, o77, s77, n77 = chow(S2, S3)
assert round(F69, 2) == 446.63 and round(F77, 1) == 167.6
PRZ = [10.6, 10.3, 9.7, 9.5, 8.9, 8.7, 7.8, 8.1, 8.5, 9.0, 9.6, 9.8, 10.1, 10.6, 9.5, 9.7, 9.6, 9.8, 9.8, 10.1]
def cross_tbl(s): return md_table(['CROSS', 'Y', 'X', '1'], [['Y', s[0], s[1], s[2]], ['X', s[1], s[3], s[4]], ['1', s[2], s[4], s[5]]])
CHOW_TXT = ('W tabeli podano wielkości przyrostu naturalnego (w promilach). Zaproponowano punkty zwrotne dla t = 7 (rok 1969) oraz t = 15 (rok 1977). Część obliczeń wykonano w postaci tabel CROSS dla potencjalnych segmentów.\n\n'
            + md_table(['Rok', *range(1963, 1983)], [['t', *range(1, 21)], ['Przyrost', *PRZ]])
            + '\n\n**I segment** (t = 1–6):\n\n' + cross_tbl(S1) + '\n\n**II segment** (t = 7–14):\n\n' + cross_tbl(S2) + '\n\n**III segment** (t = 15–20):\n\n' + cross_tbl(S3))
chow_expl = rf"""Z każdej tabeli: $\mathbf b = (\mathbf X'\mathbf X)^{{-1}}\mathbf X'\mathbf y$, $SKR = \mathbf y'\mathbf y - \mathbf b'\mathbf X'\mathbf y$ → $SKR_I = {pl(seg(*S1)[1], 4)}$, $SKR_{{II}} = {pl(seg(*S2)[1], 4)}$, $SKR_{{III}} = {pl(seg(*S3)[1], 4)}$.
Model łączny: **sumujemy tabele CROSS** dwóch segmentów i liczymy jego SKR.
$F = \frac{{(SKR_o - SKR_s)/2}}{{SKR_s/(n - 4)}}$, $F_{{0,05;2;10}} = {pl(stats.f.isf(0.05, 2, 10), 2)}$.
- 1969 (I+II): $SKR_o = {pl(o69, 4)}$, $SKR_s = {pl(s69, 4)}$ → $F = {pl(F69, 2)}$ → **jest** punkt zwrotny.
- 1977 (II+III): $SKR_o = {pl(o77, 4)}$, $SKR_s = {pl(s77, 4)}$ → $F = {pl(F77, 2)}$ → **jest** punkt zwrotny.
⚠️ W Excelu $F_{{kr}}$ = `ROZKŁAD.F.ODW.PS(0,05;2;10)`, nie `ROZKŁAD.F.ODW` (lewy ogon!)."""
add(id='e-seg-chow-1969', lecture='uzup-segmentowe', topic='Test Chowa', type='numeric', source=exam(K2_21), points=3,
    text=CHOW_TXT + '\n\nb) Podaj wartość statystyki F testu Chowa, na której podstawie można zweryfikować istotność punktu zwrotnego w **1969** roku (2 miejsca po przecinku).',
    answers=[num('F Chowa (1969)', F69, tol=0.05)], explanation=chow_expl)
add(id='e-seg-chow-1977', lecture='uzup-segmentowe', topic='Test Chowa', type='numeric', source=exam(K2_19), points=3,
    text=CHOW_TXT + '\n\nb) Podaj wartość statystyki F testu Chowa, na której podstawie można zweryfikować istotność punktu zwrotnego w **1977** roku, gdyby przyjąć rok 1969 za punkt zwrotny (wybór 1969 jest arbitralny).',
    answers=[num('F Chowa (1977)', F77, tol=0.05)], explanation=chow_expl)
add(id='e-seg-chow-decyzja', lecture='uzup-segmentowe', topic='Test Chowa – decyzja', type='single', source=exam(K2_21, K2_19),
    text=CHOW_TXT + '\n\na) Na podstawie danych można stwierdzić, że:',
    options=['w 1969 r. **jest** punkt zwrotny i w 1977 r. **jest** punkt zwrotny', 'w 1969 r. jest punkt zwrotny, a w 1977 r. nie ma',
             'w 1969 r. nie ma punktu zwrotnego, a w 1977 r. jest', 'w żadnym z tych lat nie ma punktu zwrotnego'],
    correct=[0], keepOrder=True, explanation=chow_expl)

# wariant segmentowy – generujemy nowe dane
tA = np.arange(1, 8); tB = np.arange(8, 15)
yA = np.array([20.1, 21.9, 24.2, 25.8, 28.1, 29.7, 32.0]); yB = np.array([30.2, 29.5, 28.1, 27.6, 26.0, 25.3, 24.1])
def cross_of(t, y): return (float(y @ y), float(t @ y), float(y.sum()), float(t @ t), float(t.sum()), len(t))
CA, CB = cross_of(tA, yA), cross_of(tB, yB)
Fv, ov, sv, nv = chow(CA, CB)
add(id='v-seg-chow', lecture='uzup-segmentowe', topic='Test Chowa', type='numeric', source=VAR, points=3,
    text='Sprzedaż firmy (mln zł) w latach t = 1..14. Podejrzewamy punkt zwrotny w t = 8. Tabele CROSS segmentów:\n\n**Segment I** (t = 1–7):\n\n'
         + cross_tbl(tuple(round(x, 2) for x in CA)) + '\n\n**Segment II** (t = 8–14):\n\n' + cross_tbl(tuple(round(x, 2) for x in CB))
         + '\n\nPodaj SKR segmentu I, SKR modelu łącznego oraz statystykę F Chowa.',
    answers=[num('$SKR_I$', seg(*CA)[1]), num('$SKR_o$ (łączny)', ov, tol=max(0.01, ov * 0.002)), num('F Chowa', Fv, tol=max(0.1, Fv * 0.003))],
    explanation=rf"""Seg. I: $\hat y = {pl(seg(*CA)[0][0], 4)}t + {pl(seg(*CA)[0][1], 4)}$, $SKR_I = {pl(seg(*CA)[1], 4)}$. Seg. II: $\hat y = {pl(seg(*CB)[0][0], 4)}t + {pl(seg(*CB)[0][1], 4)}$, $SKR_{{II}} = {pl(seg(*CB)[1], 4)}$.
Łączny (CROSS zsumowane): $SKR_o = {pl(ov, 4)}$. $F = \frac{{({pl(ov, 4)} - {pl(sv, 4)})/2}}{{{pl(sv, 4)}/10}} = {pl(Fv, 2)} > F_{{kr}} = 4{{,}}10$ → punkt zwrotny istotny.""")

add(id='v-seg-exante', lecture='uzup-segmentowe', topic='Trend segmentowy – błąd ex ante', type='numeric', source=VAR, points=2,
    text=r"""Trend segmentowy z 2 segmentów oszacowano na $T = 14$ obserwacjach: $SKR_1 = 3{,}2$, $SKR_2 = 2{,}8$. Ostatni segment obejmuje $t = 8..14$ i ma $(\mathbf X'\mathbf X)^{-1}_2 = \frac{1}{196}\begin{bmatrix}7 & -77\\ -77 & 875\end{bmatrix}$ (kolejność $[t, 1]$). Model 2. segmentu: $\hat y = 1{,}5t + 12$. Podaj prognozę i błąd ex ante na $t = 16$.""",
    answers=[num('$y^*_{16}$', 1.5 * 16 + 12), num('$S_p$', math.sqrt(6 / 10 * (1 + (7 * 256 - 2 * 77 * 16 + 875) / 196)))],
    explanation=rf"""$S_e^2 = \frac{{3{{,}}2 + 2{{,}}8}}{{14 - 4}} = 0{{,}}6$. $\mathbf x'(\mathbf X'\mathbf X)^{{-1}}\mathbf x = \frac{{7\cdot256 - 2\cdot77\cdot16 + 875}}{{196}} = {pl((7*256-2*77*16+875)/196, 4)}$.
$S_p = \sqrt{{0{{,}}6\cdot(1 + {pl((7*256-2*77*16+875)/196, 4)})}} = {pl(math.sqrt(0.6*(1+(7*256-2*77*16+875)/196)), 4)}$.""")

# ====================================================================
#  Uzupełnienie B – analogie
# ====================================================================
def analog(pl_T, objs):
    """objs: lista (r, y_odp_T, y_odp_T+h list)"""
    parts = [[y + (pl_T - y0) for y in ys_] for r, y0, ys_ in objs]
    w_ = [o[0] for o in objs]
    return [sum(wi * p[h] for wi, p in zip(w_, parts)) / sum(w_) for h in range(len(objs[0][2]))], parts
cuk, cuk_parts = analog(42, [(0.9, 42, [38, 38]), (0.95, 42, [39, 38]), (0.93, 43, [39, 40])])
add(id='e-anal-cukier', lecture='uzup-analogie', topic='Analogie przestrzenno-czasowe', type='numeric', source=exam(K2_19), points=2,
    text='Spożycie cukru w kg na mieszkańca w trzech krajach europejskich przedstawia tabela. W Polsce w 2018 r. spożycie cukru wynosiło 42 kg na mieszkańca.\n\n'
         + md_table(['Kraj', 2009, 2010, 2011, 2012, 2013, 2014, 2015], [['Niemcy', 46, 47, 42, 39, 38, 38, 39], ['Dania', 45, 45, 46, 42, 37, 39, 38], ['Wielka Brytania', 46, 45, 43, 45, 39, 40, 40]])
         + '\n\nWspółczynnik korelacji szeregu spożycia cukru w Polsce w latach 2008–2018 z szeregami: Niemiec 2001–2011 wynosił 0,9, Danii 2002–2012 – 0,95, Wielkiej Brytanii 2001–2011 – 0,93. Metodą **analogii przestrzenno-czasowych** sporządź prognozy spożycia cukru w Polsce na 2020 i 2021 r.',
    answers=[num('2020', cuk[0], tol=0.02, alts=[39]), num('2021', cuk[1], tol=0.02, alts=[38])],
    explanation=rf"""Przesunięcia: Niemcy i WB – 7 lat (PL 2018 ↔ 2011), Dania – 6 lat (PL 2018 ↔ 2012).
Δ = $y_{{PL}}(2018) - y_i$(odpowiednik): Niemcy $42-42=0$, Dania $42-42=0$, WB $42-43=-1$.
Prognozy cząstkowe 2020 (odpowiedniki 2013/2014/2013): 38; 39; 38. 2021: 38; 38; 39.
Średnia ważona korelacjami: 2020 = {pl(cuk[0], 2)}, 2021 = {pl(cuk[1], 2)}.
*(Akceptowana też wersja tylko z krajem o najwyższej korelacji – Dania: 39 i 38.)*""",
    note='Brak klucza – metoda odtworzona z arkusza rozwiązań (średnia ważona korelacjami). Zapytaj prowadzącego o wymagany wariant.')

maka, _ = analog(43, [(0.91, 37, [38, 38]), (0.95, 36, [39, 38])])
add(id='e-anal-maka', lecture='uzup-analogie', topic='Analogie przestrzenno-czasowe', type='numeric', source=exam(POPR), points=2,
    text='Spożycie mąki w kg na mieszkańca w trzech krajach europejskich przedstawia tabela:\n\n'
         + md_table(['Kraj', "'09", "'10", "'11", "'12", "'13", "'14", "'15"], [['Belgia', 36, 37, 37, 37, 38, 38, 39], ['Dania', 35, 35, 36, 36, 37, 39, 38], ['Węgry', 36, 35, 34, 35, 34, 35, 35]])
         + '\n\nW Polsce w 2018 r. spożycie mąki wynosiło 43 kg na mieszkańca. Największy współczynnik korelacji szeregu spożycia mąki w Polsce w latach 2008–2018 z szeregami Belgii w latach 2001–2011 wynosił 0,91, Danii 2002–2012 – 0,95 i Węgier 2001–2011 – 0,33. Metodą analogii przestrzenno-czasowych sporządź prognozy na 2020 i 2021 r.',
    answers=[num('2020', maka[0], tol=0.02, alts=[46, 46.583]), num('2021', maka[1], tol=0.02, alts=[45, 45.389])],
    explanation=rf"""Węgry ($r = 0{{,}}33$) odrzucamy – za słaba analogia.
Belgia (przesunięcie 7 lat): PL 2018 ↔ BE 2011 = 37, Δ = 6 → 2020 ↔ BE 2013 = 38 → 44; 2021 ↔ BE 2014 = 38 → 44.
Dania (6 lat): PL 2018 ↔ DK 2012 = 36, Δ = 7 → 2020 ↔ DK 2014 = 39 → 46; 2021 ↔ DK 2015 = 38 → 45.
Średnia ważona ($0{{,}}91$, $0{{,}}95$): 2020 = {pl(maka[0], 2)}, 2021 = {pl(maka[1], 2)}.
*(Akceptowane też: tylko Dania – 46 i 45, albo wariant ilorazowy – 46,58 i 45,39.)*""",
    note='Brak klucza – wynik zależy od wariantu metody; zapytaj prowadzącego.')

anv, _ = analog(25, [(0.92, 20, [22, 23, 25])])
add(id='v-anal', lecture='uzup-analogie', topic='Analogie przestrzenno-czasowe', type='numeric', source=VAR,
    text='Liczba smartfonów na 100 mieszkańców w kraju A w 2024 r. wynosiła 25. Przebieg w kraju A w latach 2014–2024 najsilniej koreluje ($r = 0{,}92$) z krajem B w latach 2010–2020. W kraju B: 2020 – 20, 2021 – 22, 2022 – 23, 2023 – 25. Prognoza dla kraju A na 2026 r. (wariant różnicowy)?',
    answers=[num('A, 2026', 25 + (23 - 20))],
    explanation='Przesunięcie 4 lata: A 2024 ↔ B 2020 = 20, Δ = 25 − 20 = 5. A 2026 ↔ B 2022 = 23 → 23 + 5 = 28.')

add(id='v-anal-teoria', lecture='uzup-analogie', topic='Analogie – teoria', type='multi', source=VAR,
    text='Wskaż prawdziwe zdania o metodzie analogii przestrzenno-czasowych.',
    options=['Wykorzystuje obiekt „wiodący”, w którym zjawisko rozwijało się wcześniej', 'Przesunięcie czasowe dobiera się tak, by korelacja przebiegów była największa',
             'Obiekty o niskiej korelacji (np. 0,3) warto uwzględnić z dużą wagą', 'Prognozy cząstkowe z kilku obiektów można połączyć średnią ważoną korelacjami'],
    correct=[0, 1, 3], explanation='Analogię opieramy na obiektach o wysokim podobieństwie przebiegów; słabe analogie odrzucamy.')

# ====================================================================
#  Uzupełnienie C – stacjonarność, ARMA, ADF, Box-Pierce
# ====================================================================
add(id='e-stac-procesy', lecture='uzup-stacjonarnosc', topic='Stacjonarność procesów', type='multi', source=exam(K2_19),
    text='Który z poniższych procesów jest procesem stacjonarnym?',
    options=[r'Błądzenie losowe z dryfem $y_t = 6 + y_{t-1} + u_t$', r'Proces autoregresyjny $y_t = 2 - 0{,}8y_{t-1} + u_t$',
             r'Proces o stacjonarnym trendzie $y_t = 6 + 2t + u_t$', r'Proces średniej ruchomej $y_t = 0{,}6u_{t-1} + u_t$'],
    correct=[1, 3],
    explanation=r'AR(1) z $|\phi| = 0{,}8 < 1$ – stacjonarny. MA(q) – zawsze stacjonarny. Błądzenie losowe ma pierwiastek jednostkowy. Trend deterministyczny → średnia zależy od $t$.')

add(id='e-stac-ma', lecture='uzup-stacjonarnosc', topic='MA(q) – własności', type='multi', source=exam(K2_19),
    text='W modelu MA(q) (modelu średniej ruchomej z klasy modeli ARMA):',
    options=['Funkcja autokorelacji maleje wykładniczo lub jest zanikającą sinusoidą', 'Funkcja autokorelacji cząstkowej urywa się po odstępie równym rzędowi procesu',
             'Prognoza na wiele okresów dąży do średniej po liczbie okresów równej rzędowi procesu', 'Obserwuje się stałą w czasie wariancję i wartość średnią'],
    correct=[2, 3],
    explanation='W MA(q) **ACF urywa się po q**, a PACF wygasa – opcje a i b opisują AR(p). Prognoza dla $h > q$ = średnia procesu. MA(q) zawsze stacjonarny.')

add(id='e-stac-adf', lecture='uzup-stacjonarnosc', topic='Test ADF', type='multi', source=exam(K2_19),
    text='Raport testu ADF (EViews). D(ZMIENNA) – przyrost zmiennej, ZMIENNA(−i) – zmienna opóźniona o i okresów.\n\n**Augmented Dickey-Fuller Unit Root Test on ZMIENNA5**\n\n'
         + md_table(['Poziom', 'Critical Value'], [['1%', '-3,4986'], ['5%', '-2,8912'], ['10%', '-2,5824']])
         + '\n\n*MacKinnon critical values for rejection of hypothesis of a unit root.* Dependent Variable: D(ZMIENNA5), Included observations: 97\n\n'
         + md_table(['Variable', 'Coefficient', 'Std. Error', 't-Statistic', 'Prob.'],
                    [['ZMIENNA5(-1)', '-0,159714', '0,062524', '-2,554436', '0,0123'], ['D(ZMIENNA5(-1))', '-0,231293', '0,106439', '-2,173013', '0,0323'],
                     ['D(ZMIENNA5(-2))', '0,138941', '0,101902', '1,363487', '0,1760'], ['C', '16,04486', '6,274199', '2,557276', '0,0122']]),
    options=['Zmienna5 jest stacjonarna na 1% poziomie istotności', 'Zmienna5 jest stacjonarna na 10% poziomie istotności',
             'Przyjmując 5% poziom istotności, przyjęto zbyt dużo zmiennych opóźnionych', 'W procesie generującym Zmienna5 jest przynajmniej jeden pierwiastek jednostkowy'],
    correct=[3],
    explanation=r'$\tau = -2{,}554$ (t-Statistic przy ZMIENNA5(-1)) porównujemy z wartościami MacKinnona: $-2{,}554 > -2{,}582$ (10%) → nawet na 10% **nie odrzucamy** $H_0$ o pierwiastku jednostkowym. Kolumna Prob. (0,0123) jest tu myląca – w ADF jej nie używamy!')

add(id='e-stac-boxpierce', lecture='uzup-stacjonarnosc', topic='Test Boxa-Pierce\'a', type='single', source=exam(K2_19),
    text='Stosując test autokorelacji dla statystyki Q Box-Pierce weryfikowano, czy na podstawie poniższych wyników uzyskanych dla próby 275 obserwacji można powiedzieć, że szereg mógł pochodzić z procesu białego szumu.\n\n'
         + md_table(['Lag', '(kol. 2)', '$Q(m)\\sim\\chi^2_m$'], [[2, '0,095', '5,02'], [3, '0,004', '9,35'], [4, '0,001', '7,38']]),
    options=['To nie jest proces białego szumu, ponieważ statystyka Q jest powyżej wartości krytycznej', 'To nie jest proces białego szumu, ponieważ statystyka Q jest poniżej wartości krytycznej',
             'To jest proces białego szumu, ponieważ statystyka Q jest poniżej wartości krytycznej'],
    correct=[2], keepOrder=True,
    explanation=r'$H_0$: biały szum. $Q = T\sum r_k^2 \sim \chi^2_m$. $Q < \chi^2_{kr}$ → brak podstaw do odrzucenia $H_0$ → **biały szum**. Opcja b jest wewnętrznie sprzeczna (niskie Q nie daje podstaw do odrzucenia $H_0$).',
    note='Odpowiedź wg notatek studentki (C) – nagłówki tabeli na zrzucie były nieczytelne, więc wynik nie jest w 100% pewny.')

add(id='v-stac-adf', lecture='uzup-stacjonarnosc', topic='Test ADF', type='single', source=VAR,
    text=r'W teście ADF statystyka $\tau = -3{,}62$. Wartości krytyczne MacKinnona: 1%: $-3{,}50$; 5%: $-2{,}89$; 10%: $-2{,}58$. Prob. przy zmiennej opóźnionej = 0,0005. Wniosek:',
    options=['Szereg stacjonarny nawet na poziomie 1%', 'Szereg niestacjonarny, bo Prob. < 0,05', 'Szereg stacjonarny tylko na poziomie 10%', 'Nie da się stwierdzić bez p-value MacKinnona'],
    correct=[0], explanation=r'$-3{,}62 < -3{,}50$ → odrzucamy $H_0$ (pierwiastek jednostkowy) na 1% → stacjonarny.')

add(id='v-stac-acf', lecture='uzup-stacjonarnosc', topic='AR vs MA', type='single', source=VAR,
    text='Funkcja ACF szeregu wygasa wykładniczo, a PACF urywa się po 2. opóźnieniu. Jaki to proces?',
    options=['AR(2)', 'MA(2)', 'ARMA(2,2)', 'biały szum'], correct=[0],
    explanation='AR(p): PACF urywa się po p, ACF wygasa. MA(q): odwrotnie.')

add(id='v-stac-bp', lecture='uzup-stacjonarnosc', topic='Test Boxa-Pierce\'a', type='numeric', source=VAR,
    text=r'Dla $T = 100$ obserwacji reszt modelu autokorelacje wynoszą: $r_1 = 0{,}25$, $r_2 = 0{,}10$, $r_3 = -0{,}05$. Policz statystykę Boxa-Pierce’a $Q(3)$. Czy reszty są białym szumem przy $\chi^2_{0,05;3} = 7{,}815$?',
    answers=[num('$Q(3)$', 100 * (0.0625 + 0.01 + 0.0025))],
    explanation=r'$Q = 100\cdot(0{,}0625 + 0{,}01 + 0{,}0025) = 7{,}5 < 7{,}815$ → brak podstaw do odrzucenia $H_0$ → reszty mogą być białym szumem (na granicy!).')

# ====================================================================
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump({'subject': 'prognozowanie', 'generated': 'tools/build_prognozowanie.py', 'questions': Q}, fh, ensure_ascii=False, indent=1)
ex = sum(1 for q in Q if q['source']['type'] == 'exam')
print(f'OK: {len(Q)} pytań ({ex} egzaminacyjnych, {len(Q) - ex} wariantów) -> {os.path.normpath(OUT)}')
from collections import Counter
print(Counter(q['lecture'] for q in Q))
