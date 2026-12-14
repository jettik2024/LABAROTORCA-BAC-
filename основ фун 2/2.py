def build_user_profile(user_id: int, **kwargs) -> dict:
    """Формирует словарь с профилем пользователя на основе ID и доп. данных."""
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile


# Пример вызова
profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)
