
# 1
# import random
# juft_sonlar = random.random(1, 100)

# print(juft_sonlar)

# if juft_sonlar % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")
# kod = str(random.randint(1000, 9999))

# taxmin = input("4 xonalik kodni kriting: ")

# if len(taxmin) !=4 or not taxmin.isdigit():
#     print("Noto'g'ri format")
# elif taxmin == kod:
#     print("Tabriklaymiz qodni topdingiz")
# else:
#     togri = 0

#     if taxmin[0] == kod[0]:
#         togri += 1
#     if taxmin[1] == kod[1]:
#         togri += 1
#     if taxmin[2] == kod[2]:
#         togri += 1
#     if taxmin[3] == kod[3]:
#             togri += 1           

#     print("To'g'ri joylashgan raqamlar:", togri)
#     print("Haqiqiy kod:", kod)
# # 2
# import random
# kod = str(random.randint(1, 3))
# print("======= 1-CHAP 2-ORTA 3-ONG =======")

# taxmin = input("1 dan 3 gacha son kiriting: ")

# if len(taxmin) != 1 or not taxmin.isdigit() or taxmin not in ["1", "2", "3"]:
#     print("Noto'g'ri format!")
# elif taxmin == kod:
#     print("Tabriklaymiz! Kodni topdingiz ")
#     print("Kompyuter ham shu tomonni tanladi!")
# else:
#     print("Afsus, topolmadingiz!")
#     print("Kompyuter tanlagan tomon:", kod)

# if taxmin == "1" and taxmin == kod:
#     print("Chapga tepdi ")
# elif taxmin == "2" and taxmin == kod:
#     print("O'rtaga tepdi ")
# elif taxmin == "3" and taxmin == kod:
#     print("O'ngga tepdi ")

# 3
# import random
# parol = input("Parol kiriting: ")
# if len(parol) >= 8:
#     print("Parol Mofaqiyatlik kritildai👌🏻")
# else:
#     print("Parol juda qisqa!")

# 4
# import random
# print("          YOSH TEKSHIRISH")
# yosh = int(input("Yoshingizni kiriting: "))
# if yosh >= 18:
#     print("Siz voyaga yetgansiz! ")
# elif yosh >= 13:
#     print("Siz o'smirsiz! ")
# else:
#     print("Siz hali bolasiz! ")

# 5
# import random
# print("        BAHO TEKSHIRISH")
# baho = int(input("Bahoingizni kiriting (1-5): "))
# if baho == 5:
#     print("A'lo! ")
# elif baho == 4:
#     print("Yaxshi! ")
# elif baho == 3:
#     print("Qoniqarli! ")
# elif baho == 2:
#     print("Yomon! ")
# elif baho == 1:
#     print("Juda yomon! ")
# else:
#     print("Bunday baho mavjud emas! ")

# 6
# import random
# print("     favqulota qong'izoq nomerlari")
# qon = input("Qanday favquloda nomer kerak (melisa/doktor/yong'n):")
# if qon == "melisa":
#     print("nomer:102")
# elif qon == "doktor":
#     print("nomer:103")
# elif qon == "yong'n":
#     print("nomer:104")

# 7
# import random
# print("  KARRA AQLINGIZNI SINAB KORING")
# a = int(input("2 x 2 = "))
# print(a == 4)
# b = int(input("3 x 5 = "))
# print(b == 15)
# c = int(input("4 x 5 = "))
# print(c == 20)
# d = int(input("5 x 5 = "))
# print(d == 25)

#  8
# import random
# print("        MY TAXI")
# yosh = int(input("Yoshingiz nechida?: "))
# if yosh >= 18:
#     print("1. Toshkent - 20 000 so'm")
#     print("2. Samarqand - 30 000 so'm")
#     print("3. Buxoro - 50 000 so'm")
#     a = int(input("Qayerga borasiz?: "))
#     if a == 1:
#         print("Toshkent tanlandi! Nomer:(+998)99-056-73-42")
#     elif a == 2:
#         print("Samarqand tanlandi! Nomer:(+77)91-077-32-12")
#     elif a == 3:
#         print("Buxoro tanlandi! Nomer:(+998)91-012-99-02")
#     elif a > 3:
#         print("Bunday manzil yo'q! Nomer:(+77)90-017-92-15")
#     else:
#         print("Noto'g'ri tanlov! Nomer:(+998)77-007-12-02")
# else:
#     print("Yosh yetarli emas! ")

# 9
# import random
# print("  PYTHON SAVOLLAR AQLINGIZNI SINAB KORING")
# a = (input("Input nima?:"))
# print(a == "foydalanuvchidan malumot olish")
# b = (input("f string formatting nima:"))
# print(b == "matini formatlash")
# c = (input("string methods:"))
# print(c == "matni o'zgartrsh")

# 10
# print("KIMNI PULI KO'P")
# a = float(input("Ali puli: "))
# b = float(input("Vali puli: "))
# if a > b :
#     print("Ali boyroq")
# elif a < b:
#     print("Vali boyroq")
# else :
#     print("Ikkalasi puli Teng")

# 11
# pul = int(input("Pulingiz qancha? "))
# narx = int(input("Telefon narxi: "))
# if pul >= narx:
#     print(" TELEFON SOTIB OLINDI!")
# elif pul < narx:
#     print("PUL YETMADI!")

# 12
# print("===== SON TEKSHIRISH =====")
# a = int(input("Son kiriting: "))
# if a >= 10 and 99 >=a:
#     print("Ikki xonalik son!")
# elif a > 99 :
#     print("uch xonalik son!")
# else:
#     print("Bir xonalik son!")

# 13

# print("         OB-HAVO ")
# a = input("Ob-havo necha gradus? (1/3):  ")
# if a == "3":
#     print("Havo issiq! ")
# elif a == "2":
#     print("Soyabon oling! ")
# elif a == "1":
#     print("Havo sovuq! ")
# else:
#     print("Bunday ob-havo yo'q!")

# 14
# a = int(input("Batareya foizi: "))
# if a >= 80:
#     print("Batareya yaxshi! ")
# elif a >= 30:
#     print("Batareya o'rtacha! ")
# else:
#     print("Telefonni quvvatlang! ")

# 15
# ball = int(input("Test balingiz: "))
# yosh = int(input("Yoshingiz: "))
# if ball >= 150 and yosh >= 17:
#     print("Tabriklaymiz! O'qishga kirdingiz! ")
# elif ball < 150:
#     print("Ball yetarli emas!")
# elif yosh < 17:
#     print("Yosh yetarli emas!")

# 16
# print("TEST ANIQLASH")
# a = int(input("Ali balli: "))
# b = int(input("Vali balli: "))
# c = int(input("Sami balli: "))
# if a > b and a > c:
#     print("Ali g'olib! ")
# elif b > a and b > c:
#     print("Vali g'olib! ")
# elif c > a and c > b:
#     print("Sami g'olib! ")
# else:
#     print("Durang! ")

# 17
# print("         SHIFOXONA          ")
# harorat = float(input("Haroratingiz: "))
# yosh = int(input("Yoshingiz: "))
# if harorat >= 38 and yosh >= 18:
#     print("Shifokor ko'rigidan o'ting!")
# elif harorat >= 38:
#     print("Kattalar yordamida shifokorga murojaat qiling!")
# else:
#     print("Harorat me'yorda!")

# 18
# print("FUDBOOL QLUBGA KIRISH UCHUN")
# yosh = int(input("Yoshingiz: "))
# boy = int(input("Bo'yingiz (sm): "))

# if yosh >= 15 and boy >= 160:
#     print("Jamoaga qabul qilindingiz! 👌🏻")
# else:
#     print("Hozircha talabga mos emassiz!")

# 19
# print("         OSH QILISH UCHUN YOZDAMCHI")
# kg =    int (input("Necha klogram osh qilmoqchzi:"))

# if kg == 1:
#     print("1-kg oshga, 0.5-kg-Sabzi, 4-gram-tuz, 0.6-kg-Piyoz, zira-4chimdim, mayiz-300-gram: Osh Tayor")
# elif kg == 2:
#     print("2-kg oshga, 1-kg-Sabzi, 6-gram-tuz, 1.200-kg-Piyoz, zira-6chimdim, Gruch-2kg, mayiz-400-gram: Osh Tayor")
# else :
#        print("3-kg oshga, 2-kg-Sabzi, 9-gram-tuz, 1.700-kg-Piyoz, zira-10chimdim, Gruch-3kg, mayiz-500-gram: Osh Tayor")

# 20
# print("   AQLINGIZNI SINAB KORING")
# a = int(input("25 + 49 = "))
# print(a == 74)
# b = int(input("75 + 19 = "))
# print(b == 94)
# c = int(input("18 + 66 = "))
# print(c == 84)
# d = int(input("91 + 56  = "))
# print(d == 147)

# 21
# gr = int(input("Gradusni kiriting: "))
# if gr <10:
#     print("sovuq")
# elif gr >=10 and gr <20:
#     print("salqin")
# elif gr >=20 and gr <30:  
#     print("issiq")  
# elif gr >=30 and gr <40:
#     print("juda issiq")

# elif gr >=40 and gr <999999999999:
#     print("topil maydigan ")

# 22
# print("         ISTIMENGIZNI GRADUSIGA QARAB DORI AYTAMIZ")
# q = int(input("Necha Ishtmadasiz kiriting (36/37/38): "))
# if q <37:
#     print("ISTIMA MAVJUD EMAS")
# elif q >=37 and q <38:
#     print("LATTANI SOVUQ SUVDA YUVIB TANANGGIZNI ARTING")
# elif q == 38:  
#     print("PARASTAMOL ICHING")  


# 23
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# if a > b:
#     print("1 2 dan katta")
# elif a < b:
#     print("1 2 dan kichik")
# elif a == b:
#     print("1 2 ga teng")

# 24
# yosh = int(input("Yoshingizni kiriting: "))
# ball = int(input("Imtihon balingizni kiriting: "))
# if yosh >= 18 and ball >= 86:
#     print("Siz grant asosida qabul qilindingiz.")
# elif yosh >= 18 and ball >= 71 and ball < 86:
#     print("Siz kontrakt asosida qabul qilindingiz.")
# elif yosh < 18 and ball >= 90:
#     print("Siz iqtidorli o'quvchisiz.")
# elif ball <= 50:
#     print("Siz imtihondan o'ta olmadingiz.")
# elif ball == 100:
#     print("Mukammal natija!")
# else:
#     print("Natijangiz o'rtacha.")

# 25
# sir = 777
# son = int(input("Kod kiriting: "))
# if son > sir:
#     print(" Kod juda katta")
# if son < sir:
#     print("Kod juda kichik")
# if son == sir:
#     print(" SEYF OCHILDI!")

# 26 
# print(" Maxfiy Klub")
# yosh = int(input("Yoshingizni kiriting: "))
# if yosh > 18:
#     print(" VIP xonaga kirdingiz👌🏻")
# if yosh < 18:
#     print("🚫 Kirish taqiqlanadi!")
# if yosh == 18:
#     print("🎉 Tabriklaymiz! Bugundan klub a'zosisiz!")

# 27
# print("Kelajak Mashinasi")

# ball = int(input("Omad raqamingizni kiriting: "))

# if ball > 50:
#     print(" Siz millioner bo'lish yo'lidasiz!")

# if ball < 50:
#     print(" Siz mashhur dasturchi bo'lasiz!")

# if ball == 50:
#     print(" Siz afsonaviy odamsiz!")

# 28
# print("       CAR RACING")
# name = input("Haydovchi ismi: ")
# speed = int(input("Tezlik: "))
# fuel = int(input("Benzin foizi: "))
# price = int(input("Mashina narxi: "))
# print(f"Haydovchi: {name}")
# print(f"Tezlik: {speed} km/h")
# print(f"Benzin: {fuel}%")
# print(f"Narx: {price} so'm")
# if speed >= 200:
#     print("Tezlik juda yuqori!")
# elif speed < 100:
#     print("Tezlik past!")
# else:
#     print("Tezlik normal!")
# if fuel <= 10:
#     print("Benzin kam!")
# if price > 500000000:
#     print("Premium avtomobil!")
# else:
#     print("Oddiy avtomobil!")  

# 29
# print("   AQLINGIZNI SINAB KORING")
# a = int(input("1 - 1 = "))
# print(a == 0)
# b = int(input("9 - 1 = "))
# print(b == 10)
# c = int(input("1 + 6 = "))
# print(c == 7)
# d = int(input("7 + 2  = "))
# print(d == 9)

# 30
# login = input("Login kiriting: ")
# parol = input("Parol kiriting: ")
# if len(parol) >= 12:
#     print(f"Login: {login}")
#     print("Password: KUCHLI")
# elif len(parol) >= 8:
#     print(f"Login: {login}")
#     print("Password: O'RTACHA")
# else:
#     print(f"Login: {login}")
#     print("Password: ZAIF")
# print("Tekshiruv yakunlandi!")

# 31
# janr = input("Qaysi janr yoqadi? (pop/rap/rock): ")
# kayfiyat = input("Kayfiyatingiz? (sad/happy/chill): ")
# if janr == "pop" and kayfiyat == "happy":
#     print("Sizga: The Weeknd - Blinding Lights")
# elif janr == "rap" and kayfiyat == "chill":
#     print("Sizga: Drake - Passionfruit")
# elif janr == "rock":
#     print("Sizga: Linkin Park - Numb")
# elif kayfiyat == "sad":
#     print("Sizga: Lana Del Rey - Summertime Sadness")
# else:
#     print(f"{janr} janri uchun yangi qo'shiqlar qidirilmoqda!")


# 33
# print("       Xush kelibsiz!")
# print("        Omadingizni Sinab")

# ism = input("Ismingiz: ")
# raqam = int(input("1 dan 100 gacha son kiriting: "))

# if raqam > 50:
#     print(f"🎉 {ism} siz yutuq topdingiz!")

# if raqam < 50:
#     print(f"😅 {ism} yana urinib ko'ring!")

# if raqam == 50:
#     print(f"👑 {ism} SUPER JACKPOT!")

# 34
# s = int(input("Mashina tezligi: "))
# fuel = int(input("Benzin foizi: "))
# t = int(input("Motor harorati: "))
# if s >= 180:
#     print(f"Tezlik {s}: Juda yuqori!")
# elif s <= 0:
#     print("Mashina harakatlanmayapti!")
# if fuel <= 10:
#     print(f"Benzin {fuel}%: Yoqilg'i kam!")
# if t >= 110:
#     print(f"Harorat {t}: Motor qizigan!")
# if s == 0 and fuel != 0:
#     print("Mashina joyida turibdi!")
# print("Diagnostika tugadi!")

# 35
# print("              QO'SHIMCHA DARS ")
# q = (input("Darsingiz nechdaligni kiriting (1:30/3:00/4:30): "))
# if q == "1:30":
#     print("HA YAXSHI BUDAONLA A.ABROROV NOMER: (+998)91-099-12-31")
# elif q == "3:00" :
#     print("HA YAXSHI BUDAONLA X.MANSUROV: (+998)92-009-72-21")
# elif q == "4:30":  
#     print("HA YAXSHI BUDAONLA M.SROJIDINOV: (+998)95-876-21-52")  
