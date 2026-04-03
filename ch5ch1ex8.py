def countdown(n: int) -> None:
    while n > 0:

        if n % 3 == 0:
         n -= 1
         continue
        print(n, end=" ")
        n -= 1
    print("LIFTOFF!")

countdown(10)