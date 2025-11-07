def to_qril(matn):
    matn1 = matn
    if "o'" in matn1:
        matn1 = matn1.replace("o'", "ў")
    if "g'" in matn1:
        matn1 = matn1.replace("g'", "ғ")
    if 'ya' in matn1:
        matn1 = matn1.replace('ya', 'я')
    if 'sh' in matn1:
        matn1 = matn1.replace('sh', 'ш')
    if 'ng' in matn1:
        matn1 = matn1.replace('ng', 'нг')
    if 'ch' in matn1:
        matn1 = matn1.replace('ch', 'ч')

    matn_toza = ' '.join(matn1.split())
    matnre = ''
    for i in matn_toza:
        if i.lower() == 'a':
            matnre += 'а'
        elif i.lower() == 'b':
            matnre += 'б'
        elif i.lower() == 'd':
            matnre += 'д'
        elif i.lower() == 'e':
            matnre += 'е'
        elif i.lower() == 'f':
            matnre += 'ф'
        elif i.lower() == 'g':
            matnre += 'г'
        elif i.lower() == 'h':
            matnre += 'ҳ'
        elif i.lower() == 'i':
            matnre += 'и'
        elif i.lower() == 'j':
            matnre += 'ж'
        elif i.lower() == 'k':
            matnre += 'к'
        elif i.lower() == 'l':
            matnre += 'л'
        elif i.lower() == 'm':
            matnre += 'м'
        elif i.lower() == 'n':
            matnre += 'н'
        elif i.lower() == 'o':
            matnre += 'о'
        elif i.lower() == 'p':
            matnre += 'п'
        elif i.lower() == 'q':
            matnre += 'қ'
        elif i.lower() == 'r':
            matnre += 'р'
        elif i.lower() == 's':
            matnre += 'с'
        elif i.lower() == 't':
            matnre += 'т'
        elif i.lower() == 'u':
            matnre += 'у'
        elif i.lower() == 'v':
            matnre += 'в'
        elif i.lower() == 'x':
            matnre += 'х'
        elif i.lower() == 'y':
            matnre += 'й'
        elif i.lower() == 'z':
            matnre += 'з'
    return matnre
