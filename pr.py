# 1

# def format_phone_number(raqam: str) -> str:
#     return f"{raqam[:4]} ({raqam[4:6]}) {raqam[6:9]}-{raqam[9:11]}-{raqam[11:13]}"

# print(format_phone_number("+998957021166"))

# 2

def calculate_difference_percentage(foyd1: set, foyd2: set):
    if not foyd1 and not foyd2:
        return 0

    farq = foyd1.symmetric_difference(foyd2)
    umumiy = foyd1.union(foyd2)

    return (len(farq) / len(umumiy)) * 100


foyd1 = {"Titanic", "Avatar", "Inception", "Matrix"}
foyd2 = {"Avatar", "Inception", "IronMan"}

print(calculate_difference_percentage(foyd1, foyd2))

# 3

# from tabulate import tabulate
# def group_by_average(nums: list[int])->dict:
#     katta = []
#     kichik = []
#     son = sum(nums) / len(nums)
#     for i in nums:
#         if son > i:
#             katta.append(i)
#         else:
#             kichik.append(i)
#     return { "katta":katta,"kichik": kichik}
            
# nums = [2,7,4,9,10,5,3]
# print(tabulate(group_by_average(nums), headers=["Kichik", "Katta"], tablefmt="fancy_grid"))


# # # 4

# import json
# from tabulate import tabulate
# with open("weather.json", "r", encoding="utf-8") as f:
#     data = json.load(f)
# best_cities = []
# for i in data:
#     if 20 <= i["temperature"] <= 35 and i["humidity"] < 40:
#         best_cities.append([i["city"], i["temperature"], i["humidity"]])

# print("🧳 Eng yaxshi sayohat shaharlari ")
# print(tabulate(best_cities, headers=["Shahar", "Harorat", "Namlik"], tablefmt="fancy_grid"))
# issiq = []
# ortacha = []
# sovuq = []
# for i in data:
#     t = i["temperature"]
#     if t > 32:
#         issiq.append([i["city"], t])
#     elif 27 <= t <= 32:
#         ortacha.append([i["city"], t])
#     else:
#         sovuq.append([i["city"], t])

# print("🔥 Issiq shaharlari")
# print(tabulate(issiq, headers=["Shahar", "Harorat"], tablefmt="fancy_grid"))

# print("O‘rtacha shaharlari")
# print(tabulate(ortacha, headers=["Shahar", "Harorat"], tablefmt="fancy_grid"))

# print("❄️ Sovuq shaharlari")
# print(tabulate(sovuq, headers=["Shahar", "Harorat"], tablefmt="fancy_grid"))
# noqulay = []
# for i in data:
#     if i["temperature"] >= 33 and i["humidity"] <= 35:
#         noqulay.append([i["city"], i["temperature"], i["humidity"]])

# print("⚠️ Noqulay shaharlar")
# print(tabulate(noqulay, headers=["Shahar", "Harorat", "Namlik"], tablefmt="fancy_grid"))
