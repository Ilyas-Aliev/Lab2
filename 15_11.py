def count_s(n):
    n = list(n)
    r1 = int(n[0])
    r2 = int(n[1])
    i1 = int(n[2])
    r3 = int(n[3])
    i2 = int(n[4])
    i3 = int(n[5])
    i4 = int(n[6])
    r4 = int(n[7])
    i5 = int(n[8])
    i6 = int(n[9])
    i7 = int(n[10])
    i8 = int(n[11])
    i9 = int(n[12])
    i10 = int(n[13])
    i11 = int(n[14])
    s1 = r1 ^ i1 ^ i2 ^ i4 ^ i5 ^ i7 ^ i9 ^ i11
    s2 = r2 ^ i1 ^ i3 ^ i4 ^ i6 ^ i7 ^ i10 ^ i11
    s3 = r3 ^ i2 ^ i3 ^ i4 ^ i8 ^ i9 ^ i10 ^ i11
    s4 = r4 ^ i5 ^ i6 ^ i7 ^ i8 ^ i9 ^ i10 ^ i11

    if (s1 + s2 + s3 + s4) != 0:
        num = s1 * 1 + s2 * 2 + s3 * 4 + s4 * 8 - 1
        n[num] = str(abs(int(n[num]) - 1))
        s = f'Ошибка в бите №{num + 1}'
    else:
        s = f'Ошибок нет!'

    return s, n[2] + n[4] + n[5] + n[6] + n[8] + n[9] + n[10] + n[11] + n[12] + n[13] + n[14]

print(count_s('011100010010000'))
