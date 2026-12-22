import random,csv,datetime
r=random.Random(42)
with open("retail.csv","w",newline="") as f:
 w=csv.writer(f); w.writerow(["order_id","customer_id","order_date","quantity","unit_price"])
 for i in range(50000):
  w.writerow([i+1,r.choices(range(1,1001),weights=range(1,1001))[0],datetime.date(2024,1,1)+datetime.timedelta(days=r.randrange(731)),r.randint(1,5),r.randint(5,99)])
