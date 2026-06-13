# pr1_beta — розпізнавання Fashion-MNIST

Вебзастосунок на Django для навчання повнозв'язної нейромережі на датасеті **Fashion-MNIST** та розпізнавання завантажених зображень 28×28.

## Про проєкт

| Розділ | Опис |
|--------|------|
| **Завдання** | Класифікація 10 категорій одягу (футболка, штани, светр тощо) |
| **Навчання** | Сторінка `/Configuration` — налаштування гіперпараметрів, навчання, графіки accuracy/loss |
| **Інференс** | Головна `/` — завантаження моделі `.keras` та зображення, кнопка «Почати» |
| **Датасет** | Вбудований Fashion-MNIST (завантажується Keras під час першого навчання) |
| **Формат моделі** | `model_new.keras` (Keras 3) у корені проєкту |

### Класи розпізнавання

футболка, штани, светр, сукня, пальто, туфлі, сорочка, кросівки, сумка, чоботи.

### Структура репозиторію

```
pr1_beta/
├── Diplom/              # налаштування Django, urls
├── user/
│   ├── ml/neural.py     # навчання, збереження, predict
│   ├── views.py         # HTTP-обробники
│   ├── models.py        # UserImage, UserNeiron
│   └── drive_client.py  # Google Drive (необов'язково)
├── templates/           # HTML + registration/login.html
├── media/               # завантаження користувачів, plot PNG
├── scripts/smoke_ml.py  # перевірка ML без UI
├── model_new.keras      # остання навчена модель (генерується)
├── requirements.txt
├── pyproject.toml
└── manage.py
```

### URL

| Шлях | Призначення |
|------|-------------|
| `/` | Завантаження моделі та зображення, розпізнавання |
| `/Configuration` | Навчання мережі |
| `/Start` | Запуск розпізнавання |
| `/modeldown` | Завантажити `model_new.keras` |
| `/accounts/login/` | Вхід |
| `/admin/` | Адмінка Django |

---

## Стек (поточний)

| Компонент | Версія |
|-----------|--------|
| Python | **3.12–3.13** |
| Django | **4.2 – 5.1** |
| TensorFlow | **≥ 2.16** (включає **Keras 3**) |
| БД | SQLite (локально), PostgreSQL через `DATABASE_URL` |

---

## Перехід зі старої версії (2020 → зараз)

Вихідний проєкт був на **Python 3.7**, **TensorFlow 1.14**, **standalone Keras 2.3**, **Django 2.2**, моделі в **`.h5`**.

### Що змінилося

| Було | Стало |
|------|--------|
| `from keras...` + TF 1.14 | `keras` 3 через TensorFlow 2.x |
| `model.save('*.h5')` | `model.save('*.keras')` |
| `history['acc']` | `history['accuracy']` |
| `input_dim=784` | `input_shape=(784,)` |
| `keras.preprocessing.image` | `keras.utils.load_img` |
| `load_model` + `SafeGlorot` patch | `keras.models.load_model` без custom_objects |
| PyDrive при імпорті views | Lazy-init у `downloadFile` |
| Доступ без логіну | `@login_required` на всі view |

### Міграція даних і моделей

1. **Старі `.h5` не підтримуються** — перенавчіть модель на `/Configuration` і використовуйте новий `model_new.keras`.
2. Перестворіть віртуальне середовище (не використовуйте старий `.venv` з TF 1.14).
3. Запустіть міграції БД: `python manage.py migrate`.
4. Створіть користувача: `python manage.py createsuperuser`.

### Python 3.14

Поки **не рекомендується**: стабільні wheel TensorFlow для 3.14 на PyPI можуть бути відсутні. Використовуйте **3.12 або 3.13** (`requires-python` у `pyproject.toml`).

---

## Розгортання (локально)

### Вимоги

- Python **3.12** або **3.13**
- [uv](https://docs.astral.sh/uv/) (рекомендується) або pip
- (Необов'язково) [Graphviz](https://graphviz.org/download/) — схема архітектури мережі на сторінці конфігурації

### Встановлення через uv

```powershell
cd шлях\до\pr1_beta

uv venv --python 3.13
uv sync
# або: uv pip install -r requirements.txt

New-Item -ItemType Directory -Force -Path media\images, media\files

uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Відкрийте http://127.0.0.1:8000/ — редірект на сторінку входу.

### Встановлення через pip

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Перевірка ML без UI

```powershell
uv run python scripts\smoke_ml.py
```

---

## Використання

### 1. Вхід

http://127.0.0.1:8000/accounts/login/

### 2. Навчання моделі

1. `/Configuration`
2. Рекомендовані параметри для старту:
   - **Шари:** 2
   - **Нейрони:** 256 → 128
   - **Batch size:** 128
   - **Епохи:** 10–20
   - **Оптимізатор:** Adam
   - **Loss:** `categorical_crossentropy`
   - **Ініціалізація:** `glorot_uniform` (не `zeros`)
   - **Активація:** `relu`, **зміщення:** увімкнено
3. «Почати навчання» → файл `model_new.keras` у корені проєкту

**Датасет:** Fashion-MNIST, автозавантаження в `%USERPROFILE%\.keras\datasets\`.  
Джерело: https://github.com/zalandoresearch/fashion-mnist

### 3. Розпізнавання

1. `/` — завантажити `.keras` та зображення 28×28 (grayscale, у стилі MNIST)
2. «Почати» → клас і ймовірність

### 4. Завантажити модель

Кнопка на сторінці конфігурації або http://127.0.0.1:8000/modeldown

---

## Деплой (Heroku / production)

У репозиторії є `Procfile` і `runtime.txt`:

```
web: gunicorn Diplom.wsgi --log-file -
python-3.13.11
```

```powershell
# приклад
$env:DATABASE_URL = "postgres://..."
$env:SECRET_KEY = "ваш-секрет"
uv run python manage.py collectstatic --noinput
uv run python manage.py migrate
gunicorn Diplom.wsgi
```

`Diplom/settings.py` підключає `DATABASE_URL` через `dj-database-url`, статика — `whitenoise`.

**Важливо для production:** змініть `SECRET_KEY`, вимкніть `DEBUG`, задайте `ALLOWED_HOSTS`.

---

## Google Drive (необов'язково)

Кнопка завантаження jpg/png з кореня Google Drive на сторінці конфігурації.  
Потрібен `client_secrets.json` у корені проєкту. OAuth запускається **лише** при натисканні «Завантажити», не під час старту сервера.

---

## Часті проблеми

| Симптом | Рішення |
|---------|---------|
| `Field 'id' expected a number... AnonymousUser` | Увійти через `/accounts/login/` |
| `plot_model skipped (install Graphviz)` | Не помилка; навчання пройшло. Встановіть Graphviz для схеми мережі |
| accuracy ~10%, метрики не змінюються | Не використовувати `zeros`, loss = `categorical_crossentropy`, Adam, glorot |
| «Неправильний файл» при розпізнаванні | Завантажувати `.keras`, навчену в цій версії Keras |
| Довге перше навчання | Завантаження Fashion-MNIST (~30 МБ) |

---

## Ліцензія та авторство

Навчальний / дипломний проєкт. Fashion-MNIST: [Zalando Research](https://github.com/zalandoresearch/fashion-mnist), ліцензія MIT.
