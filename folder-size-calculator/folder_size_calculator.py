import os
import sys

def get_dir_size(path='.'):
    total = 0
    for entry in os.scandir(path):
        if entry.is_file():
            total += entry.stat().st_size
        elif entry.is_dir():
            total += get_dir_size(entry.path)
    return total

def format_bytes(size):
    # 2**10 = 1024
    power = 2**10
    n = 0
    power_labels = {0 : 'B', 1: 'KB', 2: 'MB', 3: 'GB', 4: 'TB'}
    while size > power:
        size /= power
        n += 1
    return f"{size:.2f} {power_labels[n]}"

def calculate_and_sort_folder_sizes(directory_path):
    if not os.path.isdir(directory_path):
        print(f"خطأ: المسار {directory_path} ليس مجلدًا صالحًا.")
        return

    print(f"حساب أحجام المجلدات الفرعية في: {directory_path}")
    folder_sizes = []
    for entry in os.scandir(directory_path):
        if entry.is_dir():
            size = get_dir_size(entry.path)
            folder_sizes.append((entry.name, size))
    
    # Sort from largest to smallest
    folder_sizes.sort(key=lambda x: x[1], reverse=True)

    print("\nأحجام المجلدات (من الأكبر إلى الأصغر):")
    for name, size in folder_sizes:
        print(f"- {name}: {format_bytes(size)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("الاستخدام: python folder_size_calculator.py <مسار_المجلد>")
        sys.exit(1)
    
    target_directory = sys.argv[1]
    calculate_and_sort_folder_sizes(target_directory)

