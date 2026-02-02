import random

print("سلام! به بازی حدس عدد خوش آمدی!")
print("من یک عدد بین 1 تا 50 انتخاب کردم، تو باید حدس بزنی.")

number = random.randint(1, 50)  # عدد تصادفی
attempts = 0

while True:
    guess = input("حدست چیه؟ ")
    if not guess.isdigit():
        print("لطفاً فقط عدد وارد کن.")
        continue

    guess = int(guess)
    attempts += 1

    if guess < number:
        print("عدد بزرگتره! دوباره تلاش کن.")
    elif guess > number:
        print("عدد کوچکتره! دوباره تلاش کن.")
    else:
        print(f"تبریک! عدد درست بود. تعداد تلاش‌ها: {attempts}")
        break