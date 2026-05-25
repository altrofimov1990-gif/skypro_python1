# Получить от пользователя оценку
rate = input(" Оцените работу оператора от 1 до 5:")
rate_as_number=int(rate)
print (rate)

# Проверить что оценка от 1 до 5

if (rate_as_number<1):
    rate_as_number = 1
if (rate_as_number>5):
    rate_as_number=5

print(rate_as_number)