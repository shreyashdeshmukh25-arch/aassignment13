# ar of rectangle

def ar_rect(len,bret):
    return len*bret


def main():
    len=int(input("enter the length :"))
    bret=int(input("enter thee width"))
    ret=ar_rect(len,bret)
    print("area of reactangle is :",ret,"cm^2")

if __name__=="__main__":
    main()    