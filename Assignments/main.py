string_count = 0
true_count = 0
false_count = 0
string_list = []
string_dict = {}
data_list = [1, 2, 3, 4, 5, 'abc', 'def', True, True, False, True, False, None]
# data_list = [1, 2, 3, 4, 5, 'abc', True, True, False, True, False, None]


def iterate_data_list(data_list):
    counter = 0
    global string_count, true_count, false_count
    for item in data_list:
        if type(item) == int:
            print_multiplication_table(item)
        
        elif type(item) == str:
            # string_count += 1
            # counter+=1
            string_data_dict(item)
            
        elif type(item) == bool:
            if is_true(item):
                true_count += 1
            else:
                false_count += 1

        else:
            print("Not Operable")

def print_multiplication_table(n):
    print("======START========")
    for i in range(1, 11):
        print(f"{n} * {i} = {n * i}")
    print("======END========")


def string_data_dict(item):
    # global string_list, string_dict
    
    string_list.append(item)
    string_dict["str"] = string_list if len(string_list) > 1 else item
    # string_dict["str"] = item

def is_true(number):
    return number

iterate_data_list(data_list)

# print("String count:", string_count)
print("True count:", true_count)
print("False count:", false_count)
print(f"Data Dictt: {string_dict}")
