def higher_order_function(my_func):
    def wrapper():
        print("add some numbers or smting")
        my_func()
        print("end of the wrapper function")
    return wrapper


@higher_order_function
def lower_order_function():
    print("This is from the lower order function")


lower_order_function()
