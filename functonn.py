def function(fun):
    def wrapper():
        print("starting")
        fun()
        print("ending")
    return wrapper

@function
def hello():
    print("hello lakshit")

hello()