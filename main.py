costprice= int(input("enter the cp:"))
sellingprice= int(input("enter the sp:"))

if(sellingprice>costprice):
    print("Profit")
    print(sellingprice-costprice)
else:
    print("loss")