# Симуляция закона Био-Савара

#### Экзамен по общей физике 1 семестр 2 курса ФРКТ МФТИ.

> Выполнил: Баринов Кирилл, группа Б01-404.


#### Закон Био-Савара

Если радиус-вектор точки наблюдения по отношению к рассматриваемому элементу тока есть $r$, то поле, создаваемое объёмным элементом тока $jdV$ равно

$$
dB = \frac{1}{c} \frac{\overline{j}\times \overline{r}}{r^3} dV
$$


Это физический закон, который определяет вектор индукции магнитного поля, порождаемого электрическим током.

Проинтегрируем

$$
B(r) = \frac{1}{c} \int \frac{\overline{j}\times \overline{r}}{r^3}dV = \frac{I}{c}\int \frac{\overline{dl} \times r}{r^3} = \frac{I}{c}\int\frac{\frac{\overline{dl}}{dt}\times r}{r^3}dt
$$

------------

В симуляции нам нужно задать кривую $l(t)$.
В данном вопросе во выбору я рассмотрел **10** таких кривых. Благодаря численным методам мы сможем увидеть как формируется поле вокруг проводов.

----

### 1. Окружность
$$
\begin{cases}
x = cos(t) \\
y = sin(t) \\
z = 0
\end{cases}
$$

![alt text](./md/circle.png)


### 2. Спираль (Helix)
$$
\begin{cases}
x = a * cos(t) \\
y = a * sin(t) \\
z = b * t
\end{cases}
$$

![alt text](./md/helix.png)


### 3. Тороидальная спираль (Torus Knot)
$$
\begin{cases}
x = R + r * cos(q * t) * cos(p * t) \\
y = R + r * cos(q* t) * sin(p * t) \\
z = r * sin(q * t)
\end{cases}
$$

![alt text](./md/torus_knot.png)


### 4. Лемнискатта Бернулли
$$
\begin{cases}
x = \sqrt{cos(2t)^2} * cos(t) \\
y = \sqrt{cos(2t)^2} * sin(t) \\
z = 0.1 * sin(2t)
\end{cases}
$$

![alt text](./md/lemniscate.png)

### 5. Кривая Вивиани
$$
\begin{cases}
x = R(1 + cos(t)) \\
y = R * sin(t) \\
z = 2 * R * sin(t/2)
\end{cases}
$$

![alt text](./md/vivani.png)

### 6. Коническая спираль
$$
\begin{cases}
x = a * t * cos(b * t) \\
y = a * t * sin(b * t) \\
z = c * t
\end{cases}
$$

![alt text](./md/conical%20spiral.png)

### 7. Cинусоидальная спираль
$$
\begin{cases}
x = cos(t/n)^n * r * cos(t) \\
y = cos(t/n)^n * r * sin(t) \\
z = 0.1 * sin(4 * t)
\end{cases}
$$

![alt text](./md/sin_spiral.png)

### 8. Эпитрохоида
$$
\begin{cases}
x = (R+r)cos(t) - d * cos((R+r)/r * t) \\
y = (R+r)sin(t) - d * sin((R+r)/r * t) \\
z = 0
\end{cases}
$$

![alt text](./md/epi.png)

### 9. Локон Аньези
$$
\begin{cases}
x = 2 * a * tg(t/2) \\
y = 2*a/(1 + tg(t/2)) \\
z = 0.1 * sin(3*t)
\end{cases}
$$

![alt text](./md/anesi.png)

### 10. Циссоида Диокла
$$
\begin{cases}
x = a * tg(t)^2/(1 + tg(t)^2) \\
y = a*tg(t)^3 / (1 + tg(t)^2) \\
z = 0
\end{cases}
$$

![alt text](./md/cissoid.png)

----
## Результаты
Мы убедились в том, как формируются поля вокруг проводов, использовав выражение для закона Био-Савара.
