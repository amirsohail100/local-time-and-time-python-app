o = int(input("enter the local time page 1, enter the time page 2 :"))
input("press the Enter key :")
if(o == 1):
    print("Welcome to the local time App")
    import time
    timestamp1oo = (time.strftime('%H:%M:%S'))
    print("Your time is", timestamp1oo)
    timestamp10 = int(time.strftime('%H'))
    v = int(timestamp10)
    if(v == 5 or v == 6 or v == 7 or v == 8 or v == 9 or v == 10 or v == 11 or v == 12):
        print("Ok your time is a Morning")
    if(v == 13 or v == 14 or v == 15 or v == 16 or v == 17 or v == 18 or v == 19 or v == 20):
        print("Ok your time is a Evening")
    if(v == 1 or v == 2 or v == 3 or v == 4 or v == 24 or v == 23 or v == 22 or v == 21):
        print("Ok your time is a Night")
if(o == 2):
    import time
    timestamp1 = (time.strftime('%M'))
    timestamp2 = (time.strftime('%S'))
    timestamp = int(time.strftime('%H'))
    b = int(timestamp)
    b1 = int(timestamp)
    x = b1-12
    if(b == 1 or b == 2 or b == 3 or b == 4 or b == 5 or b == 6 or b == 7 or b == 8 or b == 9 or b == 10 or b == 11 or b == 12):
        print(f"{b}:{timestamp1}:{timestamp2}:am ✅")
    if(b == 13 or b == 14 or b == 15 or b == 16 or b == 17 or b == 18 or b == 19 or b == 20 or b == 21 or b == 22 or b == 23 or b == 24):
        print(f"{x}:{timestamp1}:{timestamp2}:pm ✅")