import random,csv,datetime,math
r=random.Random(42)
with open("bike_share.csv","w",newline="") as f:
 w=csv.writer(f);w.writerow(["date","riders","price_per_ride","cost_per_ride"])
 for i in range(731):
  d=datetime.date(2024,1,1)+datetime.timedelta(days=i)
  riders=max(0,round((300+80*math.sin(2*math.pi*(d.timetuple().tm_yday-90)/365))*(1.18 if d.year==2025 else 1)+r.gauss(0,20)))
  w.writerow([d,riders,3,1.2])
