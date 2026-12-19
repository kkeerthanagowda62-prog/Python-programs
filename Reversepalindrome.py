num= 121
original = num
sum=0
reverse =0
while num>0:
   digit=num%10
   sum=sum+digit
   reverse =reverse*10+digit
   num=num//10
if original == reverse:
       print ("its a palindrom");
else:
        print("its not");
print("reverse number is:" ,reverse);
print("sum of number is",sum);
