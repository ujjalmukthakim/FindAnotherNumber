# class 10 chapter - 5 , 17 no


def solution(sum_of_number,swap_value):

    result=((10*sum_of_number)+swap_value-sum_of_number)/18
    first=result
    second=sum_of_number-result
    r=10*first+second
    return r
    







sum_of_number=int(input("Enter the total sum of two number -  "))
swap_value=int(input("Enter the value after swaping position and difference from main value -  "))

result=solution(sum_of_number,swap_value)
print(result)