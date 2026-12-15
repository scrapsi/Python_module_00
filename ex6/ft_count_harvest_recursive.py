def ft_count_harvest_recursive() -> None:
    def count(day: int, days: int) -> None:
        if (day > days):
            print("Harvest time!")
            return
        print(f"Day {day}")
        count(day + 1, days)

    days = int(input("Days until harvest: "))
    count(1, days)
