# PROGRAM which takes no. and given binary equivalent


def binay_eq(num):
    remlist=[]         #empty list for main answer
    while num!=0 :
         rem=num%2
         remlist.append(rem)   # adding answers in list
         num=num/2          
         num=str(num)            
         for char in num:
                 if char==".":           
                     list1=[]
                     for char in num:
                         list1.append(char)
                     ele=None
                     count=0
                     list2=[]
                     while ele!=".":
                          ele=list1.pop(0)
                          list2.append(ele)
                          count=count+1
                     list2.pop()
                     strr=""
                     for i in list2:
                          i=str(i)
                          strr=strr+i
                     num=int(strr)

    ans=""
    for i in remlist:
         i=str(i)
         ans=ans+i
    ans=ans[::-1]
    ans=int(ans)
    return ans     


         
def main():
    no=int(input("enter the number :"))  
    ret=binay_eq(no)
    print("the binary equivalent of given no. is :",ret)

if __name__=="__main__":
    main()   

