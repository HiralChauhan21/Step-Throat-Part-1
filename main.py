def find_prob(a,b):

    if a == 1:
        prob_a = 0.2
        if b == 1:
            prob_bga = 0.85
        elif b == 2:
            prob_bga = 0.15
        else:
            print("Invalid Choice")
        prob_a_and_b = prob_a * prob_bga
        print("Proability of b given a:", prob_bga)
        print("Probability of both the events occuring:", prob_a_and_b)

    elif a == 2:
        prob_a = 0.8
        if b == 1:
            prob_bga = 0.02
        elif b == 2:
            prob_bga = 0.98
        else:
            print("Invalid Choice")
        prob_a_and_b = prob_a * prob_bga
        print("Proability of b given a:", prob_bga)
        print("Probability of both the events occuring:", prob_a_and_b)

    else:
        print("Invalid Choice")

print("let's calculate probability. Please enter choices for the events- ")

print("Person has a step throat: 1. Yes 2. No")
a = int(input("enter your choice (1/2): "))    
print("Person has tested positive: 1. Yes 2. No")
b = int(input("enter your choice (1/2): "))    

print("probabitlities for event a and b are: ")
find_prob(a,b)