oleander = {
    "name": "Nerium oleander",
    "toxicity": "شديد السمية",
    "symptoms": "الغثيان والقيء والدوخة واضطرابات ضربات القلب",
    "sources": "الشوارع والحدائق في جميع أنحاء العراق",
    "plant_symptoms": "تحتوي الأوراق والأزهار والسيقان على مركبات سامة."
}

castor = {
    "name": "Castor Bean",
    "toxicity": "شديد السمية للغاية",
    "symptoms": "أعراض مرضية شديدة واضطرابات في الجهاز الهضمي",
    "sources": "المناطق القريبة من الأنهار والمزارع في العراق",
    "plant_symptoms": "يحتوي النبات على مركبات سامة."
}

colocynth = {
    "name": "Colocynth",
    "toxicity": "سام",
    "symptoms": "تهيج شديد في الجهاز الهضمي",
    "sources": "المناطق الصحراوية والريفية في العراق",
    "plant_symptoms": "قد تسبب أجزاء النبات تأثيرات ضارة."
}

datura = {
    "name": "Datura",
    "toxicity": "شديد السمية",
    "symptoms": "تأثيرات على الجهاز العصبي",
    "sources": "الأراضي غير المزروعة والمزارع في العراق",
    "plant_symptoms": "جميع أجزاء النبات قد تكون سامة."
}

mint = {
    "name": "Mint",
    "toxicity": "آمن عموماً عند استخدامه بكميات غذائية معتادة",
    "symptoms": "لا يُتوقع ظهور أعراض تسمم عند استخدامه غذائياً بصورة معتادة",
    "sources": "المنازل والمزارع في جميع أنحاء العراق",
    "plant_symptoms": "تُستخدم الأوراق عادةً في الأغذية."
}

myrtus = {
    "name": "Myrtus communis",
    "toxicity": "منخفض السمية عند الاستخدام المعتاد",
    "symptoms": "قد يسبب الزيت المركز تهيجاً أو أعراضاً مرضية",
    "sources": "الحدائق والمنازل والمتنزهات في العراق",
    "plant_symptoms": "نبات دائم الخضرة ذو أوراق عطرية وثمار صغيرة."
}



def search_plant_name(name):

    name = name.strip().lower()

    if "oleander" in name or "nerium" in name:
        plant = oleander

    elif "castor" in name:
        plant = castor

    elif "colocynth" in name:
        plant = colocynth

    elif "datura" in name:
        plant = datura

    elif "mint" in name:
        plant = mint

    elif "myrtus" in name or "communis" in name:
        plant = myrtus

    else:
        return "Plant not found!"

    return (
        "Plant Name: " + plant["name"] + "\n\n"
        + "Toxicity: " + plant["toxicity"] + "\n\n"
        + "Symptoms: " + plant["symptoms"] + "\n\n"
        + "Sources: " + plant["sources"] + "\n\n"
        + "Plant Information: " + plant["plant_symptoms"]
    )