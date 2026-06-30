# ar of circle

def ar_circle(radius):
    return 3.14*radius*radius


def main():
    rad=int(input("enter the radius :"))
    ret=ar_circle(rad)
    print("area of circle is :",ret,"cm^2")

if __name__=="__main__":
    main()    