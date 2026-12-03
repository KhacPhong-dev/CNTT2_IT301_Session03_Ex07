def balance_after(principal, rate, years):
    if years == 0:
        return principal
    prev = balance_after(principal, rate, years - 1)
    return prev + prev * rate // 100


def history(principal, rate, years):
    if years == 0:
        return [principal]
    prev = history(principal, rate, years - 1)
    last = prev[-1]
    prev.append(last + last * rate // 100)
    return prev


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
