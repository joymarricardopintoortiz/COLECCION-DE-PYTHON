n = int(input("Ingrese un número de personas: "))

while n > 0:

    dateOfBirth = int(input("Ingrese su fecha de nacimiento (ddmmyyyy): "))
    dateOfToday = int(input("Ingrese la fecha actual (ddmmyyyy): "))

    birth_day = dateOfBirth // 1000000
    birth_month = (dateOfBirth // 10000) % 100
    birth_year = dateOfBirth % 10000

    today_day = dateOfToday // 1000000
    today_month = (dateOfToday // 10000) % 100
    today_year = dateOfToday % 10000

    user_age = today_year - birth_year

    if (today_month < birth_month) or (today_month == birth_month and today_day < birth_day):
        user_age = user_age - 1

    if today_year >= birth_year and 0 <= user_age <= 99:
        print("Usted tiene", user_age, "años")
    else:
        print("La fecha actual no puede ser menor a la fecha de nacimiento ni tener más de 99 años")

    n -= 1