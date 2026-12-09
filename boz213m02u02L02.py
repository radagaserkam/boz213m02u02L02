
# Sifrelenecek metni al
text = input("Mesaj girin: ")

# Gecerli bir kaydirma degeri al
shift = 0

while shift == 0:
    try:
        shift = int(input("Kaydirma degeri girin (1-25): "))

        if shift not in range(1, 26):
            raise ValueError

    except ValueError:
        shift = 0

    if shift == 0:
        print("Yanlis kaydirma degeri!")

cipher = ""

for char in text:
    if char.isalpha():
        code = ord(char) + shift

        if char.isupper():
            first = ord('A')
        else:
            first = ord('a')

        code -= first
        code %= 26

        cipher += chr(first + code)

    else:
        cipher += char

print(cipher)
