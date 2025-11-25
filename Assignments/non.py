def print_table(n):
    print("======START========")
    for i in range(1, 11):
        print(f"{n} * {i} = {n * i}")
    print("======END========")

list1 = [1, 2, 3, 4, 5, 'abc', "a", "b", 'fr', 't', 'jkdslj', True, True, False, True, False, None]

list_str = []
str_count = 0
true_count = 0
false_count = 0
single_dict = {}
double_dict = {}

for item in list1:
    if type(item) == int:
        print_table(item)
    elif type(item) == str:
        str_count += 1
        list_str.append(item)
        length = len(item)
        if length == 1:
            single_dict.setdefault(length, []).append(item)
        elif length > 1:
            double_dict.setdefault(length, []).append(item)
    elif type(item) == bool:
        if item:
            true_count += 1
        else:
            false_count += 1
    elif item is None:
        pass

print(f"True Count: {true_count}")
print(f"False Count: {false_count}")
print(f"String Count: {str_count}")
print(f"Single Dict: {single_dict}")
print(f"Double Dict: {double_dict}")
print(f"List of Strings: {list_str}")
