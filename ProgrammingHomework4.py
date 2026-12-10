# 1
m=int(input("Enter distance in meters: "))
km = m/ 1000
miles = m / 1609.344
ft = m * 3.28084
print(f"{m} m = {km:.3f} km, {miles:.3f} miles, {ft:.3f} ft")

# 2
total_minutes=int(input("Enter total minutes: "))
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} min = {hours} h {minutes} min")

# 3
kg=int(input("Enter kilograms: "))
pounds = kg * 2.20462
ounces = (pounds - int(pounds)) * 16
print(f"{kg} кг = {int(pounds)} pounds {ounces:.1f} ounces")

# 4
num = 2 ** 64
print(f"{num:,}")
print(f"{num:e}")

# 5
limit_gb = float(input("Enter monthly GB limit : "))
used_mb_per_day = float(input("Enter used MB per day: "))

limit_mb = limit_gb * 1024
days_until_limit = int(limit_mb // used_mb_per_day)
mb_left = limit_mb - used_mb_per_day
percent_left = (mb_left / limit_mb) * 100

print(f"Days until the limit: {days_until_limit}")
print(f"MB left over after 1 day: {mb_left:.2f} MB ({percent_left:.2f}%)")

# 6
birth_year=int(input("Enter birth year: "))
current_year = 2026
age_years = current_year - birth_year
seconds = age_years * 365.25 * 24 * 60 * 60
print(f"Age in seconds: {seconds:,.0f}")
print(f"Age in seconds with e-notation: {seconds:e}")

# 7
grams_for_4=int(input("Enter  grams for 4: "))
desired_servings= int(input("Enter a number of desired servings: "))

grams_for_1 = grams_for_4 / 4
total_grams = grams_for_1 * desired_servings
rounded_grams = round(total_grams / 5) * 5
print(f"For {desired_servings} servings you need {rounded_grams} g.")

#8
print("Categories: 1 -length, 2 - data, 3 - time")

category = input("Choose category (1/2/3): ")
value = float(input("Enter the value: "))

if category == '1':
    names = ['Метры', 'Километры', 'Сантиметры', 'Миллиметры', 'Мили', 'Ярды', 'Футы', 'Дюймы']
    multipliers = [1, 0.001, 100, 1000, 0.000621371, 1.09361, 3.28084, 39.3701]

elif category == '2':
    names = ['Байты', 'Килобайты', 'Мегабайты', 'Гигабайты', 'Терабайты', 'Петабайты', 'Биты', 'Килобиты']
    multipliers = [1048576, 1024, 1, 0.0009765625, 0.000000953674, 0.000000000931323, 8388608, 8192]

elif category == '3':
    names = ['Секунды', 'Минуты', 'Часы', 'Дни', 'Недели', 'Месяцы', 'Годы', 'Миллисекунды']
    multipliers = [1, 1/60, 1/3600, 1/86400, 1/604800, 1/2629746, 1/31556952, 1000]

else:
    names = []
    multipliers = []
    print("wrong category")

print("-" * 40)

i = 0
while i < len(names):
    result = value * multipliers[i]
    print(names[i], "=", result)
    i = i + 1


