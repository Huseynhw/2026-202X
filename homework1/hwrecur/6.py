def f(curr, target):
    if curr > target or curr == 15:
        return 0

    if curr == target:
        return 1

    return f(curr + 1, target) + f(curr * 2, target)


ans = f(2, 10) * f(10, 20)
print(ans)
