# 1. Множества студентов по курсам
math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

# Студенты, посещающие все три курса (пересечение множеств)
all_three = math_students & physics_students & cs_students
print("Посещают все три курса:", all_three)

# Студенты, посещающие только один курс
only_math = math_students - physics_students - cs_students
only_physics = physics_students - math_students - cs_students
only_cs = cs_students - math_students - physics_students
only_one = only_math | only_physics | only_cs
print("Посещают только один курс:", only_one)

# Студенты, посещающие математику, но не физику (разность множеств)
math_not_physics = math_students - physics_students
print("Математика, но не физика:", math_not_physics)

# Общее количество уникальных студентов (объединение множеств)
total_unique = len(math_students | physics_students | cs_students)
print("Общее количество уникальных студентов:", total_unique)
