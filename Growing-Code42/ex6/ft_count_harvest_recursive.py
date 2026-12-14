def ft_harvest_recursive(n, n_days):
    if (n <= n_days):
        print("Day ", n)
        ft_harvest_recursive(n + 1, n_days)


def ft_count_harvest_recursive():
    n_days = int(input("Days until harvest: "))
    ft_harvest_recursive(1, n_days)
    print("Harvest time!")
