# pr1_beta — распознавание Fashion-MNIST

Веб-приложение на Django для обучения полносвязной нейросети на датасете **Fashion-MNIST** и распознавания загруженных изображений 28×28.

## О проекте

| Раздел | Описание |
|--------|----------|
| **Задача** | Классификация 10 категорий одежды (футболка, брюки, свитер и т.д.) |
| **Обучение** | Страница `/Configuration` — настройка гиперпараметров, обучение, графики accuracy/loss |
| **Инференс** | Главная `/` — загрузка модели `.keras` и картинки, кнопка «Начать» |
| **Датасет** | Встроенный Fashion-MNIST (скачивается Keras при первом обучении) |
| **Формат модели** | `model_new.keras` (Keras 3) в корне проекта |

### Классы распознавания

футболка, брюки, свитер, платье, пальто, туфли, рубашка, кроссовки, сумка, ботинки.

### Структура репозитория

```
pr1_beta/
├── Diplom/              # настройки Django, urls
├── user/
│   ├── ml/neural.py     # обучение, сохранение, predict
│   ├── views.py         # HTTP-обработчики
│   ├── models.py        # UserImage, UserNeiron
│   └── drive_client.py  # Google Drive (опционально)
├── templates/           # HTML + registration/login.html
├── media/               # загрузки пользователей, plot PNG
├── scripts/smoke_ml.py  # проверка ML без UI
├── model_new.keras      # последняя обученная модель (генерируется)
├── requirements.txt
├── pyproject.toml
└── manage.py
```

### URL

| Путь | Назначение |
|------|------------|
| `/` | Загрузка модели и изображения, распознавание |
| `/Configuration` | Обучение сети |
| `/Start` | Запуск распознавания |
| `/modeldown` | Скачать `model_new.keras` |
| `/accounts/login/` | Вход |
| `/admin/` | Админка Django |

---

## Стек (текущий)

| Компонент | Версия |
|-----------|--------|
| Python | **3.12–3.13** |
| Django | **4.2 – 5.1** |
| TensorFlow | **≥ 2.16** (включает **Keras 3**) |
| БД | SQLite (локально), PostgreSQL через `DATABASE_URL` |

---

## Переход со старой версии (2020 → сейчас)

Исходный проект был на **Python 3.7**, **TensorFlow 1.14**, **standalone Keras 2.3**, **Django 2.2**, модели в **`.h5`**.

### Что изменилось

| Было | Стало |
|------|--------|
| `from keras...` + TF 1.14 | `keras` 3 через TensorFlow 2.x |
| `model.save('*.h5')` | `model.save('*.keras')` |
| `history['acc']` | `history['accuracy']` |
| `input_dim=784` | `input_shape=(784,)` |
| `keras.preprocessing.image` | `keras.utils.load_img` |
| `load_model` + `SafeGlorot` patch | `keras.models.load_model` без custom_objects |
| PyDrive при импорте views | Lazy-init в `downloadFile` |
| Доступ без логина | `@login_required` на все view |

### Миграция данных и моделей

1. **Старые `.h5` не поддерживаются** — переобучите модель на `/Configuration` и используйте новый `model_new.keras`.
2. Пересоздайте виртуальное окружение (не используйте старый `.venv` с TF 1.14).
3. Прогоните миграции БД: `python manage.py migrate`.
4. Создайте пользователя: `python manage.py createsuperuser`.

### Python 3.14

Пока **не рекомендуется**: стабильные wheel TensorFlow для 3.14 на PyPI могут отсутствовать. Используйте **3.12 или 3.13** (`requires-python` в `pyproject.toml`).

---

## Развёртывание (локально)

### Требования

- Python **3.12** или **3.13**
- [uv](https://docs.astral.sh/uv/) (рекомендуется) или pip
- (Опционально) [Graphviz](https://graphviz.org/download/) — схема архитектуры сети на странице конфигурации

### Установка через uv

```powershell
cd путь\к\pr1_beta

uv venv --python 3.13
uv sync
# или: uv pip install -r requirements.txt

New-Item -ItemType Directory -Force -Path media\images, media\files

uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Откройте http://127.0.0.1:8000/ — редирект на страницу входа.

### Установка через pip

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Проверка ML без UI

```powershell
uv run python scripts\smoke_ml.py
```

---

## Использование

### 1. Вход

http://127.0.0.1:8000/accounts/login/

### 2. Обучение модели

1. `/Configuration`
2. Рекомендуемые параметры для старта:
   - **Слои:** 2
   - **Нейроны:** 256 → 128
   - **Batch size:** 128
   - **Эпохи:** 10–20
   - **Оптимизатор:** Adam
   - **Loss:** `categorical_crossentropy`
   - **Инициализация:** `glorot_uniform` (не `zeros`)
   - **Активация:** `relu`, **смещение:** включено
3. «Начать обучение» → файл `model_new.keras` в корне проекта

**Датасет:** Fashion-MNIST, автозагрузка в `%USERPROFILE%\.keras\datasets\`.  
Источник: https://github.com/zalandoresearch/fashion-mnist

### 3. Распознавание

1. `/` — загрузить `.keras` и изображение 28×28 (grayscale, в стиле MNIST)
2. «Начать» → класс и вероятность

### 4. Скачать модель

Кнопка на странице конфигурации или http://127.0.0.1:8000/modeldown

---

## Деплой (Heroku / production)

В репозитории есть `Procfile` и `runtime.txt`:

```
web: gunicorn Diplom.wsgi --log-file -
python-3.13.11
```

```powershell
# пример
$env:DATABASE_URL = "postgres://..."
$env:SECRET_KEY = "ваш-секрет"
uv run python manage.py collectstatic --noinput
uv run python manage.py migrate
gunicorn Diplom.wsgi
```

`Diplom/settings.py` подключает `DATABASE_URL` через `dj-database-url`, статика — `whitenoise`.

**Важно для production:** смените `SECRET_KEY`, отключите `DEBUG`, задайте `ALLOWED_HOSTS`.

---

## Google Drive (опционально)

Кнопка загрузки jpg/png с корня Google Drive на странице конфигурации.  
Нужен `client_secrets.json` в корне проекта. OAuth запускается **только** при нажатии «Загрузить», не при старте сервера.

---

## Частые проблемы

| Симптом | Решение |
|---------|---------|
| `Field 'id' expected a number... AnonymousUser` | Войти через `/accounts/login/` |
| `plot_model skipped (install Graphviz)` | Не ошибка; обучение прошло. Установите Graphviz для схемы сети |
| accuracy ~10%, метрики не меняются | Не использовать `zeros`, loss = `categorical_crossentropy`, Adam, glorot |
| «Неправильный файл» при распознавании | Загружать `.keras`, обученную в этой версии Keras |
| Долгое первое обучение | Скачивание Fashion-MNIST (~30 МБ) |

---

## Лицензия и авторство

Учебный / дипломный проект. Fashion-MNIST: [Zalando Research](https://github.com/zalandoresearch/fashion-mnist), лицензия MIT.
