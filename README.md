# Project Data Scripts

Скрипты для обработки данных проектов

## convert_to_csv.py

Конвертирует выгрузку tarificationData (JSON) в CSV файл с основными метриками.

### Использование

1. Положите файл с данными tarificationData в папку `input/` (по умолчанию `input/input.json`)
2. Запустите скрипт:
```bash
python3 convert_to_csv.py
```
3. Результат будет сохранен в папку `output/` с именем формата: `billing_YYYY_MM_HH-MM.csv`

### Выходные колонки

- **Project** - название проекта
- **Plan** - тарифный план
- **Emails sent** - количество отправленных email
- **SMS** - количество отправленных SMS
- **Mobile Push** - количество отправленных mobile push
- **Web Push** - количество отправленных web push
- **Retail Orders** - количество заказов
- **Authorized Orders** - количество авторизованных заказов в текущем месяце
- **Brands** - количество брендов
- **MAU** - месячная активная аудитория

### Настройки

В начале файла `convert_to_csv.py` можно изменить путь к входному файлу:

```python
INPUT_FILE = 'input/input.json'  # Измените на нужный путь
```

