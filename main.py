import sys
from pathlib import Path
from src.io.excel_reader import read_excel
from src.io.excel_writer import write_excel
from src.domain.logic import process_rows


def get_input_path():
    if getattr(sys, 'frozen', False):
        exe_dir = Path(sys.executable).parent
        return exe_dir / "input.xlsx"
    else:
        return Path("input.xlsx")


def get_output_path():
    if getattr(sys, 'frozen', False):
        exe_dir = Path(sys.executable).parent
        return exe_dir / "output.xlsx"
    else:
        return Path("output.xlsx")


def main():
    input_path = get_input_path()
    output_path = get_output_path()

    if not input_path.exists():
        print(f"❌ Файл {input_path} не найден!")
        print("Поместите файл input.xlsx в ту же папку, что и программу")
        if getattr(sys, 'frozen', False):
            input("Нажмите Enter для выхода...")
        return

    try:
        headers, raw = read_excel(input_path)
        processed = process_rows(raw)
        write_excel(output_path, headers, processed)
        print(f"✅ Готово: {len(raw)} строк входа → {len(processed)} строк выхода")
        print(f"📁 Результат: {output_path}")

    except Exception as e:
        print(f"❌ Ошибка: {e}")

    if getattr(sys, 'frozen', False):
        input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    main()
