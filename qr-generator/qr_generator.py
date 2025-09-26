import qrcode
import sys

def generate_qr_code(text, filename="qrcode.png"):
    img = qrcode.make(text)
    img.save(filename)
    print(f"تم إنشاء رمز QR بنجاح وحفظه باسم {filename}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("الاستخدام: python qr_generator.py \"النص المراد تحويله\" [اسم_الملف.png]")
        sys.exit(1)
    
    text_to_encode = sys.argv[1]
    output_filename = sys.argv[2] if len(sys.argv) > 2 else "qrcode.png"
    generate_qr_code(text_to_encode, output_filename)

