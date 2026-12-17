# Kitob nomi: narxi, dollarda
kitoblar = {"Kecha va kunduz": 9}

# Admin paroli
parol = "admin123"

# Parol kiritish uchun urinishlar soni
urinish = 3

# Parol to'g'ri kiritilganda True bo'ladi
togrimi = False


def parol_tekshirish():
    """Parolni so'raydi va tekshiradi. To'g'ri bo'lsa togrimi = True,
    noto'g'ri bo'lsa urinishni 1 taga kamaytirib, nechta qolganini chiqaradi."""


def menu_korsatish():
    """Menyuni chiqaradi: 1. Kitoblar, 2. Kitob qo'shish, 3. Narxni o'zgartirish,
    4. Kitobni o'chirish, 5. Chiqish."""


def kitoblarni_korsatish():
    """Har bir kitob nomini va narxini dollarda chiqaradi.
    Kitob qolmagan bo'lsa "Do'konda kitob yo'q" deydi."""


def kitob_qoshish():
    """Yangi kitob nomini va narxini so'raydi. Kitobni ro'yxatga qo'shadi
    va "Kitob qo'shildi!" deydi. Kitob oldindan bor bo'lsa "Bu kitob bor" deydi."""


def narx_ozgartirish():
    """Kitob nomini va yangi narxini so'raydi. Kitob bor bo'lsa narxini yangilaydi
    va "Narx o'zgardi!" deydi, yo'q bo'lsa "Bunday kitob yo'q" deydi."""


def kitob_ochirish():
    """Kitob nomini so'raydi. Kitob bor bo'lsa uni ro'yxatdan o'chiradi
    va "Kitob o'chirildi!" deydi, yo'q bo'lsa "Bunday kitob yo'q" deydi."""


# Asosiy dastur (funksiyasiz, shu yerda yoziladi)
# 1. urinish > 0 va togrimi == False ekan (while), parol_tekshirish() ni chaqiring
# 2. Urinish tugasa "Kirish bloklandi" deb chiqaring
# 3. togrimi == True ekan (while), menyuni takrorlang
# 4. menu_korsatish() ni chaqirib, tanlovni so'rang
# 5. 1 — kitoblarni_korsatish(), 2 — kitob_qoshish() ni chaqiring
# 6. 3 — narx_ozgartirish(), 4 — kitob_ochirish() ni chaqiring
# 7. 5 tanlansa "Xayr!" deb chiqaring va togrimi = False qiling
# 8. Boshqa raqam kiritilsa "Bunday amal yo'q" deb chiqaring
