#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для конвертации JSON данных биллинга в CSV формат

INPUT: Выгрузка tarificationData в формате JSON
OUTPUT: CSV файл с основными метриками по проектам
"""

import json
import csv
from datetime import datetime
from pathlib import Path

# ============ НАСТРОЙКИ ============
# Укажите путь к входному файлу (по умолчанию input/input.json)
# Входной файл - это выгрузка tarificationData
INPUT_FILE = 'input/input.json'
# ===================================


def convert_json_to_csv(input_file, output_dir):
    """
    Конвертирует JSON файл с данными биллинга в CSV
    
    Args:
        input_file: путь к входному JSON файлу
        output_dir: путь к папке для сохранения результата
    """
    # Читаем JSON файл
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Создаем папку output если её нет
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # Формируем имя выходного файла с датой и временем
    # Берем месяц и год из первой записи
    if data and len(data) > 0:
        month = data[0].get('month', datetime.now().month)
        year = data[0].get('year', datetime.now().year)
    else:
        month = datetime.now().month
        year = datetime.now().year
    
    # Форматируем дату и время для имени файла
    time_str = datetime.now().strftime('%H-%M')
    output_filename = f'billing_{year}_{month:02d}_{time_str}.csv'
    output_file = output_path / output_filename
    
    # Определяем поля для CSV
    fieldnames = [
        'Project',
        'Plan',
        'Emails sent',
        'SMS',
        'Mobile Push',
        'Web Push',
        'Retail Orders',
        'Authorized Orders',
        'Brands',
        'MAU'
    ]
    
    # Записываем данные в CSV
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        
        for project in data:
            row = {
                'Project': project.get('projectSystemName', ''),
                'Plan': project.get('pricingPlanSystemName', ''),
                'Emails sent': project.get('billDto', {}).get('emailsSentCount', 0),
                'SMS': project.get('billDto', {}).get('smsSentCount', 0),
                'Mobile Push': project.get('billDto', {}).get('mobilePushSentCount', 0),
                'Web Push': project.get('billDto', {}).get('webPushSentCount', 0),
                'Retail Orders': project.get('billDto', {}).get('retailOrdersCount', 0),
                'Authorized Orders': project.get('billDto', {}).get('calculateParams', {}).get('statistics', {}).get('authorizedOrdersCountInCurrentMonth', 0),
                'Brands': project.get('billDto', {}).get('calculateParams', {}).get('statistics', {}).get('brandsCount', 0),
                'MAU': project.get('billDto', {}).get('calculateParams', {}).get('statistics', {}).get('mau', 0)
            }
            writer.writerow(row)
    
    print(f'✅ CSV файл успешно создан: {output_file}')
    print(f'📊 Обработано проектов: {len(data)}')
    return output_file


if __name__ == '__main__':
    # Путь к выходной папке
    output_dir = 'output'
    
    try:
        print(f'🔄 Обработка файла: {INPUT_FILE}')
        result_file = convert_json_to_csv(INPUT_FILE, output_dir)
    except FileNotFoundError:
        print(f'❌ Ошибка: Файл {INPUT_FILE} не найден')
        print(f'💡 Проверьте путь к файлу в настройках скрипта')
    except json.JSONDecodeError as e:
        print(f'❌ Ошибка при чтении JSON: {e}')
    except Exception as e:
        print(f'❌ Ошибка: {e}')
        raise

