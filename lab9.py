import csv
def print_csv_content(filename):
    #Виводимо вміст CSV-файлу на екран
    try:
        with open(filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            print(f"Вміст вихідного файлу '{filename}':")
            for row in reader:
                print(' | '.join(row))
    except Exception as e:
        print(f"Помилка читання для виводу: {e}")
def read_csv_file(filename):
    #Зчитування даних із CSV-файлу
    data = []
    try:
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            try:
                sample = csvfile.read(1024)
                csvfile.seek(0)
                #Визначення роздільника (;, або інший)
                dialect = csv.Sniffer().sniff(sample, delimiters=';,')
                reader = csv.DictReader(csvfile, dialect=dialect)
                print(f"Інформація: Визначено роздільник '{dialect.delimiter}'")
            except Exception:
                csvfile.seek(0)
                print("Інформація: Sniffer не спрацював, використовуємо роздільник ';'")
                reader = csv.DictReader(csvfile, delimiter=';')
                
            for row in reader:
                # Очищення назв колонок від пробілів
                cleaned_row = {k.strip().replace('\ufeff', ''): v for k, v in row.items()}
                data.append(cleaned_row)
        return data
    except FileNotFoundError:
        print(f"Помилка: файл '{filename}' не знайдено.")
        return None
    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return None

def write_csv_file(filename, fieldnames, data):
    """Запис даних у новий CSV-файл та вивід його вмісту на екран."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            # Використовуємо кому для запису
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=',')
            writer.writeheader()
            for row in data:
                writer.writerow(row)
        print(f"\nРезультати успішно записано у файл: {filename}")
        print_csv_content(filename) # Виведення вмісту файлу на екран    
    except Exception as e:
        print(f"Помилка запису файлу: {e}")
def main():
    input_file = "Inflation.csv" 
    output_file = "inflation_results.csv"
    data = read_csv_file(input_file)
    if data is None:
        return
    # Обробка даних
    results = []
    for row in data:
        country = row.get('Country Name', '').strip()
        infl_2018 = row.get('2018', '').strip()
        infl_2019 = row.get('2019', '').strip()
        
        if country and (infl_2018 != '' or infl_2019 != ''):
            results.append({
                'Country': country,
                # Створення нормалізованого ключа для надійного пошуку
                'Country_Normalized': country.lower(), 
                'Inflation_2018': infl_2018,
                'Inflation_2019': infl_2019
            })
    print("\nДані про інфляцію (перші 5):")
    for i, r in enumerate(results):
        if i < 5:
            print(f"{r['Country']}: 2018={r['Inflation_2018']}%, 2019={r['Inflation_2019']}%")
    if len(results) > 5:
        print(f"та ще {len(results) - 5} рядків...")
    user_input_raw = input("\nВведіть назви країн через кому: ") # Введення даних користувачем
    user_countries_normalized = {c.strip().lower() for c in user_input_raw.split(',')} # Нормалізація введення користувача
    found = []
    # Шукаємо збіги
    for r in results:
        if r['Country_Normalized'] in user_countries_normalized:
            # Зберігаємо дані для запису
            found.append({
                'Country': r['Country'],
                'Inflation_2018': r['Inflation_2018'],
                'Inflation_2019': r['Inflation_2019']
            })
    # Вивід та запис результатів
    if found:
        print("\nЗнайдено дані для наступних країн:")
        for r in found:
            print(f"{r['Country']}: 2018={r['Inflation_2018']}%, 2019={r['Inflation_2019']}%")
            
        write_csv_file(output_file, ['Country', 'Inflation_2018', 'Inflation_2019'], found)
    else:
        print("Не знайдено даних для введених країн.")
if __name__ == "__main__":
    main()