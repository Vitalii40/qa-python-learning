try :
    age = int(input("Введите возраст: "))

    if age < 14:
        print("Ребенок")
    elif age < 18:
        print("Подросток")
    elif age < 65:    
        print("Взрослый")    
    else : 
        print("Пожилой")  
except ValueError:
        print ("Ошибка : введите целое число!")  