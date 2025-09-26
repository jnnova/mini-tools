from PIL import Image
import os
import sys

def compress_image(input_path, output_path=None, quality=85):
    try:
        img = Image.open(input_path)
        if output_path is None:
            # If no output path is specified, append _compressed to the filename
            base, ext = os.path.splitext(input_path)
            output_path = f"{base}_compressed{ext}"
        
        img.save(output_path, quality=quality, optimize=True)
        print(f"تم ضغط الصورة بنجاح: {input_path} -> {output_path} بجودة {quality}")
    except FileNotFoundError:
        print(f"خطأ: الملف {input_path} غير موجود.")
    except Exception as e:
        print(f"حدث خطأ أثناء ضغط الصورة {input_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("الاستخدام: python image_compressor.py <مسار_الصورة_المدخلة> [مسار_الصورة_المخرجة] [جودة_الضغط_0-100]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    quality_val = int(sys.argv[3]) if len(sys.argv) > 3 else 85

    compress_image(input_file, output_file, quality_val)

