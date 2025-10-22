def count_s(n):
    n = list(n)
    r1 = int(n[0])
    r2 = int(n[1])
    i1 = int(n[2])
    r3 = int(n[3])
    i2 = int(n[4])
    i3 = int(n[5])
    i4 = int(n[6])
    s1 = r1 ^ i1 ^ i2 ^ i4
    s2 = r2 ^ i1 ^ i3 ^ i4
    s3 = r3 ^ i2 ^ i3 ^ i4

    if (s1 + s2 + s3) != 0:
        num = s1 * 1 + s2 * 2 + s3 * 4 - 1
        n[num] = str(abs(int(n[num]) - 1))
        s = f'Ошибка в бите №{num + 1}'
    else:
        s = f'Ошибок нет!'
    return s, n[2] + n[4] + n[5] + n[6]

print(count_s('1000001'))
print(count_s('0001011'))
print(count_s('1011100'))
print(count_s('0100110'))
