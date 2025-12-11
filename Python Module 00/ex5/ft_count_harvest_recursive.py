def ft_count_harvest_recursive():
    days_until = int(input("Days until harvest: "))

    def count_day(i):
        if i > days_until:
            print("Harvest time!")
        else:
            print("Days ", i)
            count_day(i + 1)

    count_day(1)
