def print_multiplication_table(n):
    print("======START========")
    for i in range(1, 11):
        print(f"{n} * {i} = {n * i}")
    print("======END========")

list1 = [1, 2, 3, 4, 5, 'abc', True, True, False, True, False, None]
# list1 = [1, 2, 3, 4, 5, 'abc', 'a', 'de', 'fr' ,True, True, False, True, False, None]
# data_dict["str"] =['abc', "a", "b", 'fr', 't', 'jkdslj']
# data_dict["str"] = 'abc'

string_count = 0
true_count = 0
false_count = 0
data_dictt = {}
data_listt = []

for item in list1:
    if type(item) == int:
        print_multiplication_table(item)
    elif type(item) == str:
        string_count += 1
        if string_count == 1:
            data_dictt["str"] = item
            data_listt.append(item)
        if string_count > 1:
            data_listt.append(item)
            data_dictt["str"] = [item for item in data_listt]
    elif type(item) == bool:
        if item:
            true_count += 1
        else:
            false_count += 1
    elif type(item) == type(None):
        print("No Operation")

print(f"True Count: {true_count}")
print(f"False Count: {false_count}")
print(f"String Count: {string_count}")
print(f"Data Dictt: {data_dictt}")

