def from_decimal(num):
    """Переводит целое десятичное число в 2, 8 и 16-ричную системы."""
    num_2 = bin(num)[2:]
    num_8 = oct(num)[2:]
    num_16 = hex(num)[2:].upper()
    return num_2, num_8, num_16

def to_decimal(num_str, base):
    """Переводит число из 2, 8 или 16-ричной системы обратно в десятичную."""
    return int(num_str, base)

def ask_mode():
    while True:
        print("\nВыберите режим работы:")
        print("1 — Из десятичной системы в 2-чную, 8-ричную и 16-ричную")
        print("2 — Из 2-чной, 8-ричной или 16-ричной системы в десятичную")
        choice = input("Ваш выбор (1 или 2): ").strip()
        if choice in ("1", "2"):
            return choice
        print("Ошибка ввода. Введите 1 или 2.")

def ask_decimal_number():
    while True:
        raw = input("Введите целое неотрицательное десятичное число: ").strip()
        if raw.isdigit():
            return int(raw)
        print("Ошибка ввода. Введите целое число без букв и знаков (например, 42).")

def ask_base_and_number():
    bases = {"2": "двоичной", "8": "восьмеричной", "16": "шестнадцатеричной"}
    while True:
        base_str = input("Укажите исходную систему счисления (2, 8 или 16): ").strip()
        if base_str in bases:
            base = int(base_str)
            break
        print("Ошибка ввода. Доступны только системы: 2, 8 или 16.")

    while True:
        num_str = input(f"Введите число в {bases[base_str]} системе: ").strip()
        if not num_str:
            print("Ошибка: ввод не должен быть пустым.")
            continue
        try:
            decimal_value = to_decimal(num_str, base)
            return num_str.upper(), base, decimal_value
        except ValueError:
            print(f"Ошибка: «{num_str}» не является корректным числом в {base}-ричной системе. Попробуйте снова.")

print("=== Конвертер систем счисления ===")
mode = ask_mode()

if mode == "1":
    number = ask_decimal_number()
    b2, b8, b16 = from_decimal(number)
    print(f"\nРезультаты для числа {number}:")
    print(f"• Двоичная (2):          {b2}")
    print(f"• Восьмеричная (8):      {b8}")
    print(f"• Шестнадцатеричная (16): {b16}")
else:
    raw_num, base, dec = ask_base_and_number()
    print(f"\nЧисло {raw_num} ({base}-ричная система) в десятичной системе: {dec}")