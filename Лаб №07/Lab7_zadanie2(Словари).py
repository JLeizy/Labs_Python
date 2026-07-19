"""Турист собирается в поход. Он сможет нести N кг вещей. Но вещей, которые он
запланировал уложить в рюкзак, оказалось намного больше. Нужно определить,
какие вещи от наиболее тяжелых к самым легким поместятся в рюкзак."""

items_dict = {
    "палатка": 5,
    "спальный мешок": 3,
    "удочка": 3,
    "гитара": 1.5,
    "термос": 1,
    "лодка": 5,
    "еда и вода": 8,
    "салфетки": 0.33
}

N = float(input("Введите грузоподъемность рюкзака: "))

sorted_items = sorted(items_dict.items(), key=lambda x: x[1], reverse=True)
select_items = []
current_weight = 0

for item_name, item_weight in sorted_items:
    if current_weight + item_weight <= N:
        select_items.append(item_name)
        current_weight += item_weight

for item in select_items:
    print(item)