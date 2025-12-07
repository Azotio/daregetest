import tkinter as tk
from tkinter import ttk


def normal_pow(a, n):
    result = 1
    steps = []
    for i in range(1, n + 1):
        result = a
        steps.append(f"Шаг {i}: {result}")
    return result, steps


def fast_pow(a, n):
    result = 1
    steps = []
    current_power = a
    bit_index = 0

    while n > 0:
        steps.append(f"Бит {bit_index}: n = {n}, результат = {result}")

        if n % 2 == 1:
            result= current_power
            steps.append(f"   Бит = 1 → умножаем: результат = {result}")

        current_power *= current_power
        steps.append(f"   Квадрат основания: {current_power}")

        n //= 2
        bit_index += 1

    return result, steps


def calculate():
    output.delete(1.0, tk.END)

    try:
        a = int(entry_a.get())
        n = int(entry_n.get())
    except ValueError:
        output.insert(tk.END, "Ошибка: введите целые числа!\n")
        return

    result1, steps1 = normal_pow(a, n)
    output.insert(tk.END, "=== Обычное возведение в степень ===\n")
    for s in steps1:
        output.insert(tk.END, s + "\n")
    output.insert(tk.END, f"Результат: {result1}\n\n")

    result2, steps2 = fast_pow(a, n)
    output.insert(tk.END, "=== Быстрое (бинарное) возведение в степень ===\n")
    for s in steps2:
        output.insert(tk.END, s + "\n")
    output.insert(tk.END, f"Результат: {result2}\n")


window = tk.Tk()
window.title("Визуализация возведения в степень")
window.geometry("600x500")

label_a = ttk.Label(window, text="Число a:")
label_a.pack()
entry_a = ttk.Entry(window)
entry_a.pack()

label_n = ttk.Label(window, text="Степень n:")
label_n.pack()
entry_n = ttk.Entry(window)
entry_n.pack()

btn = ttk.Button(window, text="Вычислить", command=calculate)
btn.pack(pady=10)

output = tk.Text(window, height=20, width=70)
output.pack()

window.mainloop()