import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 24.01, 0.01)

S1 = np.cos(t)
S2 = -np.cos(t)

S3_first = np.zeros_like(t)

for i in range(len(t)):
    if t[i] < 12:
        S3_first[i] = -np.abs(S1[i])
    else:
        S3_first[i] = np.abs(S1[i])

S3_second = np.zeros_like(S3_first)

for i in range(len(S3_first)):
    if S3_first[i] > -0.8:
        S3_second[i] = S3_first[i]
    else:
        S3_second[i] = -0.8

S3_second = np.where(S3_first > -0.8, S3_first, -0.8)

plt.figure(figsize=(14, 10))

# Первая область, исходные сигналы
plt.subplot(3, 1, 1)
plt.plot(t, S1, 'b-', linewidth=1.5, label='S1(t) = cos(t)')
plt.plot(t, S2, 'r--', linewidth=1.5, label='S2(t) = -cos(t)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.ylabel('Амплитуда')
plt.title('Исходные сигналы S1(t) и S2(t)')
plt.legend(loc='upper right')
plt.xlim(0, 24)

# Вторая область по первому критерию
plt.subplot(3, 1, 2)
plt.plot(t, S3_first, 'g-', linewidth=1.5, label='S3(t) по первому критерию')
plt.grid(True, linestyle='--', alpha=0.7)
plt.ylabel('Амплитуда')
plt.title('Результирующий сигнал: отрицательные при t<12, положительные при t≥12')
plt.legend(loc='upper right')
plt.xlim(0, 24)

# Третья область по второму критерию
plt.subplot(3, 1, 3)
plt.plot(t, S3_second, 'm-', linewidth=1.5, label='S3(t) по второму критерию')
plt.grid(True, linestyle='--', alpha=0.7)
plt.xlabel('Время t (с)')
plt.ylabel('Амплитуда')
plt.title('Результирующий сигнал: значения не ниже -0.8')
plt.legend(loc='upper right')
plt.xlim(0, 24)

plt.tight_layout()
plt.show()


