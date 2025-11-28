# helpers.py - вспомогательные функции для t12_1
def validate_input(data):
    return isinstance(data, (int, float, str))

def logger(message):
    print(f"LOG: {message}")
    return message
