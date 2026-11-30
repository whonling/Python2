def broken_calculator(n):
    ans = []

    for num in range(n + 1):
        ans.append(n + 1)

    ans[1] = 0

    for num in range(1, n):
        ans[num + 1] = min(ans[num + 1], ans[num] + 1)

        if num * 2 <= n:
            ans[num * 2] = min(ans[num * 2], ans[num] + 1)

        if num * 3 <= n:
            ans[num * 3] = min(ans[num * 3], ans[num] + 1)

    return ans[n]

print(broken_calculator(int(input("the number: "))))