temps = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_temp = max(temps)
min_temp = min(temps)
avg_temp = sum(temps) / len(temps)

days_above_avg = 0
for t in temps:
    if t > avg_temp:
        days_above_avg += 1

sorted_temps = sorted(temps)
fahrenheit_temps = [round(c * 9 / 5 + 32, 1) for c in temps]

print(f"Температуры: {temps}")
print(f"Максимальная: {max_temp}°C")
print(f"Минимальная: {min_temp}°C")
print(f"Средняя: {avg_temp:.1f}°C")
print(f"Дней выше средней: {days_above_avg}")
print(f"Отсортированный список: {sorted_temps}")
print(f"В Фаренгейтах: {fahrenheit_temps}")
