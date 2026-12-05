
#parking manager
from datetime import datetime
import json

try:
    with open("parking_data.json", "r") as file:
        cars=json.load(file)
        cars={int(k):v for k,v in cars.items()}
        for i in cars:
            cars[i]["entry_time"]=datetime.strptime(cars[i]["entry_time"], "%Y-%m-%d %H:%M:%S.%f")
except FileNotFoundError:
    cars={}

car_id=max(cars.keys(), default=0)+1

def l():
   print("--------------------------------------")

def convert(p):
    p=p.replace("۰","0")
    p=p.replace("۱","1")
    p=p.replace("۲","2")
    p=p.replace("۳","3")
    p=p.replace("۴","4")
    p=p.replace("۵","5")
    p=p.replace("۶","6")
    p=p.replace("۷","7")
    p=p.replace("۸","8")
    p=p.replace("۹","9")
    p=p.replace(" ","")
    return p

def check(p):
    if len(p) != 8:
        return False

    if not p[0:2].isdigit():
        return False
    
    if p[2] not in "ابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی":
       return False

    if not p[3:8].isdigit():
        return False

    return True

while 1 :
    start=input("Register a new vehicle entry = 1 , Exit of a vehicle = 2 , Show 3 , Exit 4 ,  : ")
    if start not in ['1','2','3','4']:
       print("Please enter a valid number!")
       l()
       continue
    if start =='1':
       l()
       p=input(("Please neter plate :"))
       p=convert(p)
       if check(p)==False:
          print("Invalid plate!")
          continue
       if len (p) !=8:
          print("Invalid plate!")
          continue
       entry_time = datetime.now()
       cars[car_id]={"plate" : p , "entry_time" : entry_time}
       print(f"car number:{car_id} registered")
       print(f"Car with plate {p} entered at {entry_time.strftime('%H:%M')}")
       l()
       car_id+=1

    if start == '2':
       if len(cars) == 0:
          print("Parking is empty!")
          l()
       else:
          for i in cars:
             print(f"car number:{i} _ Plate:{cars[i]['plate']}")

          d = int(input("Enter the vehicle ID to delete:"))

          if d in cars:
             exit_time = datetime.now()
             duration = exit_time - cars[d]["entry_time"]
             minutes = duration.total_seconds() / 60
             cost = minutes / 60 * 10000

             print(f"Parking cost: {cost:.0f} Toman - car:{d} deleted")
             cars.pop(d)
             l()
          else:
             print("Vehicle ID not found!")
             l()

    if start=='3':
       if len(cars)==0:
          print("Parking is empty")
          l()
       else:
          for i in cars:
             duration = datetime.now() - cars[i]["entry_time"]
             minutes = duration.total_seconds() / 60
             print(f"car : {i} - Plate : {cars[i]['plate']} - entry_time:{cars[i]['entry_time'].strftime('%H:%M')} - parked for :{minutes:.0f} minutes")
          l()

    if start=='4':
       l()
       break

    with open("parking_data.json", "w") as file:
       json.dump({i:{"plate":cars[i]["plate"],"entry_time":cars[i]["entry_time"].strftime("%Y-%m-%d %H:%M:%S.%f")} for i in cars}, file, indent=4)
