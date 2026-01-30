# задача 1
def get_sum(a, b):
    result = a + b
    return result

# задача 2
def count_capital_letters(text):
    count = 0
    for letter in text:
        if letter.isupper():
           count = count + 1
    return count

# задача 3
def decode_string(text):
    text_lower = text.lower()
    result = ""
    
    for i in range(len(text)):
        char = text[i]
        char_lower = text_lower[i]
        
        how_many = text_lower.count(char_lower)
        
        if how_many > 1:
            result = result + ")"
        else:
            result = result + "("
    
    return result

# задача 4
def get_odd_count(numbers_string):
    count = 0
    
    for char in numbers_string:
        number = int(char)
        
        if number % 2 == 0 and number != 0:
            count = count + 1
    
    return count

# задача 5
def check_access(has_keycard, has_fingerprint, is_alarm, is_daylight):
    if is_alarm:
        return False
    
    if has_fingerprint:
        return True
    
    if has_keycard:
        if is_daylight:
            return True
        else:
            return False
    
    return False