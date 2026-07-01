import numpy as np
PV = 15
PD = 10
#===ТЕСТЫ===
#Для проверки тестов раскомментруйте массив
#Тест, где всё хорошо
#v = np.array([10, 9, 8, 4, 15, 10, 11, 9])
#d = np.array([9, 10, 4, 7, 3, 10, 7, 3])
#Тест, где мало бракованных деталей
#v = np.array([10, 9, 14, 4, 10, 17, 13, 10])
#d = np.array([20, 10, 4, 7, 3, 20, 8, 10])
#Тест, где много бракованных деталей
#v = np.array([10, 17, 14, 4, 10, 17, 18, 10])
#d = np.array([20, 10, 4, 19, 3, 20, 8, 19])
#Тест, где всё плохо
v = np.array([19, 20, 8, 24, 13, 22, 13, 4])
d = np.array([9, 10, 31, 7, 31, 8, 19, 22])
#===========
N = len(v)
deformed_details = 0
deformed_weight_sum = 0

for i in range(N):
    if v[i] > PV or d[i] > PD:
        deformed_weight_sum += v[i]
        deformed_details += 1
if (deformed_details == 0):
    print("В партии нет бракованных деталей")
elif deformed_details > N - deformed_details:
    print("В партии больше бракованных деталей, чем нормальных")
elif deformed_details == N - deformed_details:
    print("В партии одинаковое количество бракованных и нормальных деталей")
elif deformed_details < N - deformed_details:
    print("В партии больше нормальных деталей, чем бракованных")

if (deformed_details > 1):
    average_deformed_weight = deformed_weight_sum / deformed_details
    print("Средний вес бракованных деталей:", average_deformed_weight)
print("deformed_count =",deformed_details)
print("N =",N)
if ((deformed_details / N * 100) > 30):
    print("В партии больше 30% бракованных деталей, партия бракованная")
