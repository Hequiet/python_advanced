## Исследование продаж телефонов
1. В первом задании необходимо было выяснить какого цвета телефоны больше всего покупали.
Для начала собираем данные с таблиц, с пересчетом индексов и цветов
```python
def data_collection(cursor):
    result_dict = dict()
    for numb in range(1, 10):
        cursor.execute(f"SELECT COUNT(phone_id) FROM 'table_checkout' tc WHERE phone_id = {numb}")
        result_dict[numb] = cursor.fetchall()[0][0]
    return result_dict


def telephone_connection(cursor):
    phone_dict = dict()
    cursor.execute("SELECT id, name FROM table_phones tp")
    result = cursor.fetchall()
    for numb in range(0, 9):
        phone_dict[result[numb][0]] = result[numb][1]
    return phone_dict


def sort_color(cursor, phone, data):
    sorted_dict = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))
    max_sale = next(iter(sorted_dict))
    phone_name = phone[max_sale]
    cursor.execute(f"SELECT colour FROM table_phones tp WHERE name = '{phone_name}'")
    result = cursor.fetchall()[0][0]
    print(f'1. Больше всего покупали телефон с цветом: {result}')
```
2. Во втором задании необходимо было узнать красные или синие телефоны покупают больше.
```python
def red_search(cursor, phone):
    cursor.execute("SELECT name FROM table_phones tp WHERE colour = 'красный'")
    phone_list = list()
    id_phone_list = list()
    for numb in cursor:
        phone_list.append(numb[0])
    for key, value in phone.items():
        if value in phone_list:
            id_phone_list.append(key)
    return id_phone_list


def blue_search(cursor, phone):
    cursor.execute("SELECT name FROM table_phones tp WHERE colour = 'синий'")
    phone_list = [numb[0] for numb in cursor]
    id_phone_list = [key for key, value in phone.items() if value in phone_list]
    return id_phone_list


def red_or_blue(cursor, phone, data):
    red = red_search(cursor, phone)
    blue = blue_search(cursor, phone)
    count_red = 0
    count_blue = 0
    for numb in red:
        count_red += data[numb]
    for numb in blue:
        count_blue += data[numb]
    if count_red > count_blue:
        print('2. Красных телефонов продали больше чем синих')
    else:
        print('2. Синих телефонов продали больше чем красных')
```
3. В третьем задании необходимо вывести самый не популярный цвет телефона.
```python
def count_sale(cursor, color_dict, data):
    count_color_dict = dict()
    for key, values in color_dict.items():
        count = 0
        for numb in values:
            count += data[numb]
        count_color_dict[key] = count
    return f'3. Самый не популярный цвет телефона: {sorted(count_color_dict.items(), key=lambda x: x[1])[0][0]}'


def unpopular_color(cursor, phone, data):
    cursor.execute("SELECT colour FROM table_phones tp")
    res = cursor.fetchall()
    color_list = list()
    color_dict = dict()
    for color in res:
        color_list.append(color[0])
    set(color_list)

    for color in set(color_list):
        cursor.execute(f"SELECT name FROM table_phones tp WHERE colour = '{color}'")
        phone_list = [numb[0] for numb in cursor]
        id_phone_list = [key for key, value in phone.items() if value in phone_list]
        color_dict[color] = id_phone_list
    res = count_sale(cursor, color_dict, data)
    print(res)
```
4. Результат:
```text
1. Больше всего покупали телефон с цветом: синий
2. Синих телефонов продали больше чем красных
3. Самый не популярный цвет телефона: золотой
```