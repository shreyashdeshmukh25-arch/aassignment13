# result calculation

def result(marks):
    if marks>=75:
        return  marks ,"...Distinction...."
    elif marks>=60:
        return  marks, "...Firt class...."
    elif marks>=50:
        return  marks ,"...second classs..."
    else:
        return "failll"   
    
            
        





def main():
    no=float(input("enter the number :"))
    ret=result(no)
    print("the result is :",ret)
        

if __name__=="__main__":
    main()   