import random

def password_random_generate(length):
    """Генерирует пароль заданной длины"""

    if length <= 0:
        print("Error: lenght will be > 0")
        return ''
    
    digits = '0123456789'
    lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
    uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    punctuation = '!#$%&*+-=?@^_'
    password = ''

    # Получаем выбор пользователя
    digits_ask = input('add a number to the password?  y/n: ').strip().lower() == 'y'
    lowercase_letters_ask = input('add a lowercase_letters to the password?  y/n: ').strip().lower() == 'y'
    uppercase_letters_ask = input('add a uppercase_letters_ask to the password?  y/n: ').strip().lower() == 'y'
    punctuation_ask = input('add a punctuation to the password?  y/n: ').strip().lower() == 'y'

    # Формируем пул символов
    available_chars = ''
    if digits_ask: available_chars += digits
    if lowercase_letters_ask: available_chars += lowercase_letters
    if uppercase_letters_ask: available_chars += uppercase_letters
    if punctuation_ask: available_chars += punctuation

    # Добавляю гарантированно выбранные символы пользователя
    password_chars = []
    remaining_length = length
    
    if digits_ask and remaining_length > 0:
        password_chars.append(random.choice(digits))
        remaining_length -= 1
    if lowercase_letters_ask and remaining_length > 0:
        password_chars.append(random.choice(lowercase_letters))
        remaining_length -= 1
    if uppercase_letters_ask and remaining_length > 0:
        password_chars.append(random.choice(uppercase_letters))
        remaining_length -= 1
    if punctuation_ask and remaining_length > 0:
        password_chars.append(random.choice(punctuation))
        remaining_length -= 1       

    if not available_chars:
        print("Error: Please select at least one character type!")
        return ''
    
    for _ in range(length):
        password += random.choice(available_chars)

    return password


length = int(input('Write length your password: '))

password = password_random_generate(length)
print(f'Your new password: {password}')