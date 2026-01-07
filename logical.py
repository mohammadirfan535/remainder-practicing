# Logical operator on two persons about their height and weight 
irfan=[5.10,90]
harthik=[5.8,80]
stmt_1=irfan[0]<harthik[1]
stmt_2=irfan[0]<harthik[1]
print(stmt_1)
print(stmt_2)
res=stmt_1 and stmt_2
print("our assumption is : ", res)


irfan=[5.10,80]
salman=[5.10,90]
stmt_1=irfan[0]<salman[1]
stmt_2=irfan[0]>salman[1]
print(stmt_1)
print(stmt_2)
res=stmt_1 and stmt_2
print("our assumtion is : ", res)
