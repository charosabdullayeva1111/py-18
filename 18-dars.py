# #16.12.24
# #mavzu:Mustahkamlash
# # #dict turdagi o'zgaruvchi
# # ism = input()
# # # yoshi = int(input())
# # data = {"ism": "Alibek", "sinf": 8, "oqiydimi": True}
# # data.pop("ism") # kalit bo'yicha o'chirish
# # #ULARNI ORASIDAN ISMNI OCHIRADI VA FAQAT SHU BOYICHA KALITI QOLADI!
# # data.update({"yoshi": 14}) #yangi element qo'shish yoki mavjudini yangilash
# # data.update({"ism": "azizbek"})
# # data.update({"ism":"Madina"})
# # #hamasiga kalit qoshadi
# { }

# data.clear() #barcha kalit va qiymatlarni o'chirish
# # barcha yozgan yangi qiymatlarimizni tozalaydi
# x = data.get("sinf") #kalit bo'yicha qiymatni olish
# print(x)
# print(data)
#     # 8


# # # set turdagi o'zgaruvchi
# # setData = {"Azizbek", "Alibek"}
# # setData2 = {"Azizbek", "dunyo"}
# # setData.update(setData2) # 2ta set o'zgaruvchisi malumotlarni birlashtirish
# # setData.add("Azizbek") # agar element mavjud bo'lmasa qo'shadi
# # setData.remove("salom") #elementni o'chirish agar mavjud bo'lmasa dastur to'xtaydi
# # setData.discard("salom") #elementni o'chirish
# # print(setData)
       
       
       
#topshiriq:
computer = {"model": "s20", "brend": "samsung", "narxi": 500}
computer.update({"model":"16"})
computer.update({"brend": "Iphone"})
narxi = computer.get("narxi")
computer.pop("narxi")
print(narxi)
print(computer)
