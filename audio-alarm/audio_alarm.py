import time
import sys

def set_alarm(minutes, message="حان وقت التنبيه!"):
    if not isinstance(minutes, (int, float)) or minutes <= 0:
        print("خطأ: يجب أن يكون الوقت بالدقائق رقمًا موجبًا.")
        sys.exit(1)

    seconds = minutes * 60
    print(f"تم ضبط المنبه لمدة {minutes} دقيقة. سيتنبّه في {minutes} دقيقة من الآن.")
    time.sleep(seconds)
    print("\n" + "="*30)
    print(f"!!! {message} !!!")
    print("="*30 + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("الاستخدام: python audio_alarm.py <عدد_الدقائق> [رسالة_التنبيه]")
        sys.exit(1)
    
    try:
        minutes_to_wait = float(sys.argv[1])
        alarm_message = sys.argv[2] if len(sys.argv) > 2 else "حان وقت التنبيه!"
        set_alarm(minutes_to_wait, alarm_message)
    except ValueError:
        print("خطأ: يجب أن يكون عدد الدقائق رقمًا.")
        sys.exit(1)

