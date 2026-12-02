"""Розрахунки грошей для «Бізнес-набору». Гроші рахує код, а не модель.

Чистий Python 3 без залежностей. Кожна функція повертає словник:
    {"вхід": {...}, "формула": "текст", "результат": {...}}

Частки (частка кліків, конверсії, податок) передаються десятковим дробом:
2 % = 0.02. Суми — у гривнях.

Формули фінансової моделі збігаються з вкладкою «8 Фінансова модель» зошита:
    Заробіток з продажу = ціна − витрати на одиницю
    Заробіток після податку = заробіток з продажу − ціна × податок
    Точка беззбитковості = округлення вгору(постійні витрати / заробіток після податку)
    Прибуток за місяць = продажі × заробіток після податку − постійні витрати
    Накопичений результат = −стартові вкладення + сума прибутків з першого місяця

Запуск прикладу:  python3 spilne/rozrakhunok.py
"""

import math


def _okrugl(x, znakiv=2):
    return None if x is None else round(x, znakiv)


def _dilennia(a, b):
    return None if not b else a / b


def kanal(cpm, biudzhet, ctr, konv_storinky, konv_v_pokupku,
          vynahoroda_na_zamovlennia, tsina, sobivartist):
    """Маркетинговий розрахунок одного каналу: від показів до чистого заробітку з замовлення.

    Вхід:
        cpm — ціна тисячі показів, грн;
        biudzhet — бюджет на канал, грн;
        ctr — частка кліків, дріб (0.01 = 1 %);
        konv_storinky — конверсія сторінки в заявку, дріб;
        konv_v_pokupku — конверсія заявки в покупку, дріб;
        vynahoroda_na_zamovlennia — винагорода менеджера та інших, хто виконує замовлення, грн на одне замовлення;
        tsina — ціна продажу, грн;
        sobivartist — собівартість одного замовлення, грн.

    Результат: покази, переходи, ціна переходу, заявки, ціна заявки, покупки,
    вартість залучення клієнта, повна вартість клієнта, чистий заробіток з замовлення.
    Якщо ділення на нуль, відповідне значення — None.
    """
    pokazy = biudzhet / cpm * 1000 if cpm else 0
    perekhody = pokazy * ctr
    zaiavky = perekhody * konv_storinky
    pokupky = zaiavky * konv_v_pokupku
    tsina_perekhodu = _dilennia(biudzhet, perekhody)
    tsina_zaiavky = _dilennia(biudzhet, zaiavky)
    vartist_zaluchennia = _dilennia(biudzhet, pokupky)
    povna_vartist = None if vartist_zaluchennia is None else vartist_zaluchennia + vynahoroda_na_zamovlennia
    chystyi = None if povna_vartist is None else tsina - sobivartist - povna_vartist
    return {
        "вхід": {"ціна тисячі показів": cpm, "бюджет": biudzhet, "частка кліків": ctr,
                 "конверсія сторінки в заявку": konv_storinky,
                 "конверсія заявки в покупку": konv_v_pokupku,
                 "винагорода на замовлення": vynahoroda_na_zamovlennia,
                 "ціна": tsina, "собівартість": sobivartist},
        "формула": ("покази = бюджет / ціна тисячі показів × 1000; "
                    "переходи = покази × частка кліків; "
                    "ціна переходу = бюджет / переходи; "
                    "заявки = переходи × конверсія сторінки в заявку; "
                    "ціна заявки = бюджет / заявки; "
                    "покупки = заявки × конверсія заявки в покупку; "
                    "вартість залучення клієнта = бюджет / покупки; "
                    "повна вартість клієнта = вартість залучення клієнта + винагорода на замовлення; "
                    "чистий заробіток з замовлення = ціна − собівартість − повна вартість клієнта"),
        "результат": {"покази": _okrugl(pokazy, 0), "переходи": _okrugl(perekhody, 1),
                      "ціна переходу": _okrugl(tsina_perekhodu),
                      "заявки": _okrugl(zaiavky, 1), "ціна заявки": _okrugl(tsina_zaiavky),
                      "покупки": _okrugl(pokupky, 1),
                      "вартість залучення клієнта": _okrugl(vartist_zaluchennia),
                      "повна вартість клієнта": _okrugl(povna_vartist),
                      "чистий заробіток з замовлення": _okrugl(chystyi)},
    }


def zarobitok_z_prodazhu(tsina, zminni_vytraty, podatok_vidsotok):
    """Заробіток з одного продажу, як у вкладці «8 Фінансова модель».

    Вхід:
        tsina — ціна за одиницю, грн;
        zminni_vytraty — витрати на одиницю (собівартість), грн;
        podatok_vidsotok — податок, дріб від виручки (0.05 = 5 %).

    Результат: заробіток з продажу, податок з одиниці, заробіток після податку, маржа (дріб).
    """
    zarobitok = tsina - zminni_vytraty
    podatok = tsina * podatok_vidsotok
    pislia = zarobitok - podatok
    return {
        "вхід": {"ціна": tsina, "собівартість": zminni_vytraty, "податок": podatok_vidsotok},
        "формула": ("заробіток з продажу = ціна − собівартість; "
                    "податок з одиниці = ціна × податок; "
                    "заробіток після податку = заробіток з продажу − податок з одиниці; "
                    "маржа = заробіток після податку / ціна"),
        "результат": {"заробіток з продажу": _okrugl(zarobitok),
                      "податок з одиниці": _okrugl(podatok),
                      "заробіток після податку": _okrugl(pislia),
                      "маржа": _okrugl(_dilennia(pislia, tsina), 4)},
    }


def tochka_bezzbytkovosti(postiini_vytraty_na_misiats, zarobitok_z_prodazhu):
    """Скільки продажів на місяць покривають постійні витрати.

    Вхід:
        postiini_vytraty_na_misiats — постійні витрати на місяць, грн;
        zarobitok_z_prodazhu — заробіток після податку з одного продажу, грн.

    Результат: продажів на місяць (округлено вгору) і на робочий день (22 дні на місяць).
    Якщо заробіток з продажу не додатний, точки беззбитковості немає: None.
    """
    if zarobitok_z_prodazhu <= 0:
        na_misiats = None
    else:
        na_misiats = math.ceil(postiini_vytraty_na_misiats / zarobitok_z_prodazhu)
    na_den = None if na_misiats is None else math.ceil(na_misiats / 22)
    return {
        "вхід": {"постійні витрати на місяць": postiini_vytraty_na_misiats,
                 "заробіток з продажу": zarobitok_z_prodazhu},
        "формула": ("продажів на місяць = округлення вгору(постійні витрати / заробіток з продажу); "
                    "на робочий день = округлення вгору(продажів на місяць / 22)"),
        "результат": {"продажів на місяць": na_misiats, "продажів на робочий день": na_den},
    }


def model_12_misiatsiv(prodazhi_po_misiatsiakh, zarobitok_z_prodazhu,
                       postiini_vytraty, startovi_vkladennia):
    """Результат по місяцях, накопичений результат і місяць окупності.

    Вхід:
        prodazhi_po_misiatsiakh — список продажів у штуках, по одному числу на місяць (зазвичай 12);
        zarobitok_z_prodazhu — заробіток після податку з одного продажу, грн;
        postiini_vytraty — постійні витрати на місяць, грн;
        startovi_vkladennia — стартові вкладення, грн.

    Результат: помісячні рядки (продажі, заробіток з продажів, постійні витрати, прибуток,
    накопичений результат), прибуток за весь строк і перший місяць, коли накопичений
    результат не відʼємний. Якщо такого місяця немає — None.
    """
    nakopychenyi = -startovi_vkladennia
    misiatsi = []
    misiats_okupnosti = None
    for nomer, prodazhi in enumerate(prodazhi_po_misiatsiakh, start=1):
        zarobitok = prodazhi * zarobitok_z_prodazhu
        prybutok = zarobitok - postiini_vytraty
        nakopychenyi += prybutok
        if misiats_okupnosti is None and nakopychenyi >= 0:
            misiats_okupnosti = nomer
        misiatsi.append({"місяць": nomer, "продажі": prodazhi,
                         "заробіток з продажів": _okrugl(zarobitok),
                         "постійні витрати": _okrugl(postiini_vytraty),
                         "прибуток за місяць": _okrugl(prybutok),
                         "накопичений результат": _okrugl(nakopychenyi)})
    return {
        "вхід": {"продажі по місяцях": list(prodazhi_po_misiatsiakh),
                 "заробіток з продажу": zarobitok_z_prodazhu,
                 "постійні витрати": postiini_vytraty,
                 "стартові вкладення": startovi_vkladennia},
        "формула": ("прибуток за місяць = продажі × заробіток з продажу − постійні витрати; "
                    "накопичений результат = −стартові вкладення + сума прибутків до цього місяця; "
                    "місяць окупності = перший місяць, коли накопичений результат ≥ 0"),
        "результат": {"по місяцях": misiatsi,
                      "прибуток за весь строк": _okrugl(sum(m["прибуток за місяць"] for m in misiatsi)),
                      "накопичений результат наприкінці": _okrugl(nakopychenyi),
                      "місяць окупності": misiats_okupnosti},
    }


def stsenarii(prodazhi_po_misiatsiakh, zarobitok_z_prodazhu, postiini_vytraty,
              startovi_vkladennia, mnozhnyky=None):
    """Три сценарії результату за множниками продажів.

    Вхід: ті самі, що в model_12_misiatsiv, плюс
        mnozhnyky — словник {назва сценарію: множник продажів}.
    За замовчуванням: песимістичний 0.5 (як у зошиті: «продажі удвічі менші»),
    базовий 1.0, оптимістичний 1.5. [ПОТРІБНЕ УТОЧНЕННЯ: зошит задає лише
    песимістичний множник; оптимістичний 1.5 — значення за замовчуванням, власник його змінює.]

    Результат: для кожного сценарію — прибуток за весь строк, накопичений результат
    наприкінці і місяць окупності.
    """
    if mnozhnyky is None:
        mnozhnyky = {"песимістичний": 0.5, "базовий": 1.0, "оптимістичний": 1.5}
    rezultat = {}
    for nazva, m in mnozhnyky.items():
        prodazhi = [p * m for p in prodazhi_po_misiatsiakh]
        r = model_12_misiatsiv(prodazhi, zarobitok_z_prodazhu, postiini_vytraty,
                               startovi_vkladennia)["результат"]
        rezultat[nazva] = {"множник продажів": m,
                           "прибуток за весь строк": r["прибуток за весь строк"],
                           "накопичений результат наприкінці": r["накопичений результат наприкінці"],
                           "місяць окупності": r["місяць окупності"]}
    return {
        "вхід": {"продажі по місяцях": list(prodazhi_po_misiatsiakh),
                 "заробіток з продажу": zarobitok_z_prodazhu,
                 "постійні витрати": postiini_vytraty,
                 "стартові вкладення": startovi_vkladennia,
                 "множники": mnozhnyky},
        "формула": "продажі сценарію = продажі по місяцях × множник; далі як у model_12_misiatsiv",
        "результат": rezultat,
    }


if __name__ == "__main__":
    import json

    def pokazaty(nazva, dani):
        print(f"\n== {nazva} ==")
        print(json.dumps(dani, ensure_ascii=False, indent=2))

    pokazaty("Канал", kanal(cpm=120, biudzhet=6000, ctr=0.012, konv_storinky=0.05,
                            konv_v_pokupku=0.3, vynahoroda_na_zamovlennia=100,
                            tsina=1500, sobivartist=600))
    z = zarobitok_z_prodazhu(tsina=500, zminni_vytraty=200, podatok_vidsotok=0.05)
    pokazaty("Заробіток з продажу", z)
    na_odynytsiu = z["результат"]["заробіток після податку"]
    pokazaty("Точка беззбитковості", tochka_bezzbytkovosti(30000, na_odynytsiu))
    prodazhi = [40, 60, 80, 100, 110, 120, 130, 130, 140, 150, 150, 160]
    m = model_12_misiatsiv(prodazhi, na_odynytsiu, postiini_vytraty=30000,
                           startovi_vkladennia=80000)
    pokazaty("Підсумок 12 місяців", {k: v for k, v in m["результат"].items() if k != "по місяцях"})
    pokazaty("Три сценарії", stsenarii(prodazhi, na_odynytsiu, 30000, 80000)["результат"])
