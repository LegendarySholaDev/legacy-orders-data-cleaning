import csv
with open("Legacy_order_raw.csv", mode="r",newline="",encoding="utf-8") as infile :

   cleaned_legacy=[]
   seen_legacy=set()
   total_revenue =0
   nigeria_revenue= 0
   for legend in legacy_orders:
    legends = legend.split("|")
    if not len(legends) == 5:
        continue 
    legend4 = legends[4].upper().strip()
    if  not  legend4=="COMPLETED" :
         continue
    legend2 =int((legends[2].upper()).replace("NGN","").replace(",","").replace(" ",""))
    if legend2 <= 0:
        continue     
    legend3 = legends[3].upper().strip()
    legend1= " ".join(legends[1].split()).title()
    legend0 = legends[0].upper().strip()
    if legend0 in seen_legacy:
        continue    
    if legend3 == "NIGERIA":
        nigeria_revenue += legend2
    
    seen_legacy.add((legend0))
    total_revenue += legend2
    cleaned_legacy.append({"Transaction ID":legend0,"Customer Name":legend1, "Amount (NGN)":legend2,"Country":legend3})
with open("master_orders_cleans.csv",mode="w",newline="",encoding="UTF-8")as file :
    columns=["Transaction ID","Customer Name","Amount (NGN)","Country"]
    writes = csv.DictWriter(file,fieldnames=columns)
    writes.writeheader()
    writes.writerows(cleaned_legacy)
    print ("successful!, file has been saved as  master_orders_cleans.csv")
print (os.getcwd())  
print("Total Unique Completed Orders:",len(cleaned_legacy))
print("Total Revenue:", total_revenue)
print ("Nigeria Revenue:", nigeria_revenue)