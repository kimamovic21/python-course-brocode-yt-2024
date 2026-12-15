def func1():
    x = 10
    print("Inside func1, x =", x)


def func2():
    x = 20
    print("Inside func2, x =", x)


def func3():
    print("Inside func3, x =", x)


def func4():
    global x
    x = 200


def outer():
    x = 10

    def inner():
        print("Inside inner, x =", x)

    inner()


func1()
func2()

x = 100
func3()
func4()
print("After func4, global x =", x)

outer()
