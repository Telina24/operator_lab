def bouncer(age):
    if age >=18:
        print("Welcome in")
    else:
        years_left = 18-age
        print("Come back in", years_left, "years!")

bouncer(20)
bouncer(15)