# program to check weather the given nno is perfect or not

def chk_not_perfect(num):
    for char in num:
        if char==".":
            return 'not prefect no'
            
        





def main():
    no=input("enter the number :")
    ret=chk_not_perfect(no)
    if ret=='not prefect no':
        print("the entered nuber is not perfect.............")
    else:
        print("the entered nuber is perfect..........")    

if __name__=="__main__":
    main()   