try:
    a=int(input("enter numerator"))
    b=int(input("enter denominator"))
    division =a/b
except ZeroDivisionError:
    print("cant divide by zero")
except ValueError:
    print("please enter a valid number")
except Exception as e:
    print("Unexpected Error: {e}")
else:
    print(division)
finally:
    print("program has ended")
