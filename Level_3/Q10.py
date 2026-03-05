def cafe_problem(N, S):
    using_computer = set()
    rejected = set()
    walked_away = 0

    for customer in S:
        if customer in using_computer:
            using_computer.remove(customer)
        elif customer in rejected:
            pass
        elif len(using_computer) < N:
            using_computer.add(customer)
        else:
            rejected.add(customer)
            walked_away = walked_away + 1

    return walked_away

print("Example 1:", cafe_problem(3, "GACCBDDBAGEE"))
print("Example 2:", cafe_problem(1, "ABCBAC"))