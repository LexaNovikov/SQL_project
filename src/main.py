from DBManager_class import DBManager
def get_countries_and_aeroplanes_count(countries_and_planes):
    for country in countries_and_planes:
        print(f"Страна: {country[0]}, Количество самолетов: {country[1]}")
def get_all_aeroplanes(planes):
    for plane_id, callsign, velocity, country in planes:
        print(f"id: {plane_id}, "
              f"Позывной: {(callsign or "Неизвестен").strip()}, "
              f"Скорость: {velocity}, "
              f"Находится в воздушном пространстве страны {country}")
def main():
    db_manager = DBManager()
    db_manager.fill_bd()
    keyword = input("Введите ключевое слово, чтобы получить самолеты по позывному ")
    print("Страны и количество самолетов в их воздушном пространстве")
    get_countries_and_aeroplanes_count(db_manager.get_countries_and_aeroplanes_count())
    print("\nСамолеты, которые находятся в воздушном пространстве выбранных стран\n")
    get_all_aeroplanes(db_manager.get_all_aeroplanes())
    print(f"\nСредняя скорость самолетов: {db_manager.get_avg_speed()}\n")
    print("Самолеты со скоростью выше, чем средняя\n")
    get_all_aeroplanes(db_manager.get_aeroplanes_with_higher_speed())
    print(f"\nСамолеты по указанному позывному\n")
    get_all_aeroplanes(db_manager.get_aeroplanes_with_keyword(keyword))
if __name__ == "__main__":
    main()


