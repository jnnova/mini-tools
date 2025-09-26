import os
import shutil
import sys

def organize_files(directory_path):
    if not os.path.isdir(directory_path):
        print(f"خطأ: المسار {directory_path} ليس مجلدًا صالحًا.")
        return

    print(f"بدء ترتيب الملفات في المجلد: {directory_path}")
    for filename in os.listdir(directory_path):
        if os.path.isfile(os.path.join(directory_path, filename)):
            file_extension = os.path.splitext(filename)[1].lower()
            if not file_extension: # Handle files without extension
                file_extension = "no_extension"
            
            # Remove the leading dot for directory name
            if file_extension.startswith('.'):
                folder_name = file_extension[1:]
            else:
                folder_name = file_extension

            destination_folder = os.path.join(directory_path, folder_name)

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)
                print(f"تم إنشاء مجلد جديد: {destination_folder}")

            source_path = os.path.join(directory_path, filename)
            destination_path = os.path.join(destination_folder, filename)
            shutil.move(source_path, destination_path)
            print(f"تم نقل {filename} إلى {destination_folder}")
    print("اكتمل ترتيب الملفات.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("الاستخدام: python file_organizer.py <مسار_المجلد>")
        sys.exit(1)
    
    target_directory = sys.argv[1]
    organize_files(target_directory)

