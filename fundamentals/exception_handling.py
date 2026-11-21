class InvalidAgeError(Exception):
    pass

def divide_num(num1:int, num2:int, age)->float:
    try:
        if(age<0):
            raise InvalidAgeError("Age cannot be negative")
        
        num1=int(num1)
        num2=int(num2)

        result=num1/num2     
        
    except ValueError:
        print("Invalid Value exception")

    except ZeroDivisionError:
        print("Number cannot be 0")

    else:
        print("division successful. Result:",result)

    finally:
        print("cleanup process completed")

def main():
    try:
        divide_num(415,4,-5)
    except InvalidAgeError as e:
        print("exception propogated from child service age field", e)
    finally:
            print("main cleanup process completed")

main()