# تمرین دانیال ایزدی
def count_vowels(vorodi):
    tedad = 0
    for x in vorodi:
        if x == 'a' or x == 'e' or x == 'i' or x == 'o' or x == 'u':
            tedad += 1
    return tedad


natije = count_vowels("hello")
print(f'Tedad : {natije}')
