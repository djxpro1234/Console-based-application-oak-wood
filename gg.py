import mysql.connector
import pyautogui
import random
import time
db=mysql.connector.connect(host='localhost',user='root',password='password',database='pc')
cr=db.cursor()

flag=False
nj=True
print('''                         Oak Wood Computers

                    SIGN UP / LOGIN TO CONTINUE                         ''')
while nj==True:
    gg=input("Enter login or signup-->")
    if gg=="login":
        gm=input("enter username-->")
        print("Enter your password,a window has been apeared write password in it--!")
        pas=pyautogui.password("Enter password")
        q1="SELECT * from log"
        cr.execute(q1)
        t=cr.fetchall()
        for i in t:
            if i[0]==gm and i[1]==pas:
                print("loging in...")
                flag=True
                nj=False
                break              
        if flag==False:
                print("Incorrect password or username !!!")
                l=input("Tryagain yes or no-->")
                if l=="yes":
                    nj=True
                elif l=="no":
                    nj=False
                    print("Exiting!")
    elif gg=="signup":
        gm=input("Enter Username-->")
        print("Create your password,a window has been apeared write password in it--!")
        pas=pyautogui.password("Create password")
        q2="insert into log values('{0}','{1}')".format(gm,pas)
        cr.execute(q2)
        db.commit()
        print("sign up successfully")
        flag=True
        nj=False
    else:
        print("Please choose the right option!!!")
        nj=True
        flag=False

def buy():
    print("""           OAK WOOD COMPUTERS
          1.Monitors  
          2.Cabinets
          3.CPU
          4.GPU
          5.RAM
          6.Storage Accessories
          7.Power Supply
          8.Motherboard
          """)
    chr = int(input("Enter your choice-->:"))
    return chr

def bill(ad,x):
    en = int(input("Enter quantity of the product-->"))
    add = input("Enter your address-->")
    pay = input("Enter your payment method-->card,netbanking,upi-->")
    ph = int(input("Enter your mobile number--"))
    dj=("select * from" + " " +f"{x}"+ " " + "where id={}".format(ad))
    cr.execute(dj)
    ad=cr.fetchall()
    ds=ad[0][2]
    pr = ds*en
    if pay=="upi" or pay=="card" or pay=="netbanking":
        print("REDIRECTING TO PAYMENT WINDOW......................................")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print("Checking for payment.............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print("Payment successfull.............")
        print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->{ad[0][1]}
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{pr}
          order placed
          """)
    else:
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->{ad[0][1]}
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{pr}
          order placed
          """)
    h=input("do you want to continue shopping yes or no-->")
    if h == "yes":
        return True
    elif h == "no":
        return False
    else:
        print("Invalid input,exiting.....")
        return False
        
def sell():
    d=None
    print("""           OAK WOOD COMPUTERS
          1.Monitors
          2.Cabinets
          3.CPU
          4.GPU
          5.RAM
          6.Storage Accessories
          7.PowerSupply
          8.Motherboard""")
    chl=int(input("what do you want to sell(number)-->"))
    kl=input("enter model of your product-->")
    chk=int(input("Estimated value of the product(minimum ammountD)-->"))
    chj=int(input("Estimated value of the product(maximum ammount)-->"))
    chi=random.randint(chk,chj)
    print(f"Product-->{kl}")
    print(f"Estimated price-->{chi}")
    okl=input("do you want to sell yes or no?-->")
    if okl=="yes":
        d=bill2(kl,chi)
        return d
    elif okl=='no':
         print("thank you for using----:)")
         h=input("do you want to continue shopping yes or no-->")
         if h == "yes":
            return True
         elif h == "no":
            return False

def bill2(ad,lk):
    en = int(input("Enter quantity of the product-->"))
    add = input("Enter your pickup address-->")
    ph = int(input("Enter your mobile number--"))
    pay = input("Enter your payment acceptance method-->card,cod,upi-->")
    q2="insert into p_items values('{0}',{1},{2})".format(ad,lk,en)
    cr.execute(q2)
    db.commit()
    ol=en*lk
    if pay=="upi" or pay=="card" or pay=="netbanking":
        print("REDIRECTING TO PAYMENT WINDOW......................................")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print("Checking for payment.............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)  
        print("Payment successfull.............")
        print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->{ad}
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{ol}
          Pickup scheduled
          """)
    else:
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->{ad}
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{ol}
          Pickup scheduled
          """)
    h=input("do you want to continue shopping yes or no-->")
    if h == "yes":
        return True
    elif h == "no":
        return False
    else:
        print("Invalid input,exiting.....")
        return False
        
def own():
    g=None
    print("""           OAK WOOD COMPUTERS
        Build your dream computer:
        There will be options of components you can choose from(use numbers of the corresponding product..)
        """)
    n = input("Press yes to continue otherwise no-->")
    if n == "yes":
        chh = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8']

        for j in chh:
            if j == "a1":
                pl1 = "monitor_prices"
                d = part_menu("monitor_prices")
                q1 = int(input("Enter quantity-->"))
                dj = f"select * from {pl1} where id={d}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a2":
                pl2 = "pc_cabinets"
                d2 = part_menu("pc_cabinets")        
                dj = f"select * from {pl2} where id={d2}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a3":
                pl3 = "cpu_prices"
                d3 = part_menu("cpu_prices")
                dj = f"select * from {pl3} where id={d3}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a4":
                pl4 = "gpu_prices"
                d4 = part_menu("gpu_prices")         
                q2 = int(input("Enter quantity-->"))
                dj = f"select * from {pl4} where id={d4}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a5":
                pl5 = "ram_prices"
                d5 = part_menu("ram_prices")
                q3 = int(input("Enter quantity-->"))
                dj = f"select * from {pl5} where id={d5}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a6":
                pl6 = "storage_models"
                d6 = part_menu("storage_models")
                q4 = int(input("Enter quantity-->"))
                dj = f"select * from {pl6} where id={d6}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a7":
                pl7 = "psu_models"
                d7 = part_menu("psu_models")
                dj = f"select * from {pl7} where id={d7}"
                cr.execute(dj)
                ad = cr.fetchall()
            elif j == "a8":
                pl8 = "motherboard_models"
                d8 = part_menu("motherboard_models")
                dj = f"select * from {pl8} where id={d8}"
                cr.execute(dj)
                ad = cr.fetchall()
        g=pc(d, d2, d3, d4, d5, d6, d7, d8, q1, q2, q3, q4, pl1, pl2, pl3, pl4, pl5, pl6, pl7, pl8)
    return g

def pc(d, d2, d3, d4, d5, d6, d7, d8, q1, q2, q3, q4, pl1, pl2, pl3, pl4, pl5, pl6, pl7, pl8):
    dj=("select * from" + " " +f"{pl1}"+ " " + "where id={}".format(d))
    cr.execute(dj)
    ad=cr.fetchall()
    pr=(ad[0][1],ad[0][2],q1)
    p1=int(ad[0][2])*q1

    dj=("select * from" + " " +f"{pl2}"+ " " + "where id={}".format(d2))
    cr.execute(dj)
    ad2=cr.fetchall()
    pr2=(ad2[0][1],ad2[0][2])
    p2=int(ad2[0][3])
    
    dj=("select * from" + " " +f"{pl3}"+ " " + "where id={}".format(d3))
    cr.execute(dj)
    ad3=cr.fetchall()
    pr3=(ad3[0][1],ad3[0][2])
    p3=int(ad3[0][2])
    
    dj=("select * from" + " " +f"{pl4}"+ " " + "where id={}".format(d4))
    cr.execute(dj)
    ad=cr.fetchall()
    pr4=(ad[0][1],ad[0][2],q2)
    p4=int(ad[0][2])*q2

    dj=("select * from" + " " +f"{pl5}"+ " " + "where id={}".format(d5))
    cr.execute(dj)
    ad=cr.fetchall()
    pr5=(ad[0][1],ad[0][2],q3)
    p5=int(ad[0][2])*q3

    dj=("select * from" + " " +f"{pl6}"+ " " + "where id={}".format(d6))
    cr.execute(dj)
    ad=cr.fetchall()
    pr6=(ad[0][1],ad[0][2],q4)
    p6=int(ad[0][2])*q4

    dj=("select * from" + " " +f"{pl7}"+ " " + "where id={}".format(d7))
    cr.execute(dj)
    ad4=cr.fetchall()
    pr7=(ad4[0][1],ad4[0][2])
    p7=int(ad4[0][2])
    
    dj=("select * from" + " " +f"{pl8}"+ " " + "where id={}".format(d8))
    cr.execute(dj)
    ad5=cr.fetchall()
    pr8=(ad5[0][1],ad5[0][2])
    p8=int(ad5[0][2])
    
    pro=(f"""Product     Price    quantity
                  {pr}
                  {pr2}
                  {pr3}
                  {pr4}
                  {pr5}
                  {pr6}
                  {pr7}
                  {pr8}
    """)
    en = int(input("Enter quantity of the computer-->"))
    add = input("Enter your address-->")
    pay = input("Enter your payment method-->card,cod,netbanking,upi-->")
    ph = int(input("Enter your mobile number--"))
    kj = en*(p1+p2+p3+p4+p5+p6+p7+p8)
    print("REDIRECTING......................................")
    if pay=="upi" or pay=="card" or pay=="netbanking":
        print("REDIRECTING TO PAYMENT WINDOW......................................")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print("Checking for payment.............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print("Payment successfull.............")
        print(f"""          OAK WOOD COMPUTERS
      bill:
      Products-->{pro}
      quantity-->{en}
      payment-->{pay}
      address-->{add}
      phone no.-->{ph}
      total price-->{kj}
      Order Placed
      """)
    else:
        time.sleep(1)
        print(".............")
        time.sleep(1)
        print(".............")
        print(f"""          OAK WOOD COMPUTERS
      bill:
      Products-->{pro}
      quantity-->{en}
      payment-->{pay}
      address-->{add}
      phone no.-->{ph}
      total price-->{kj}
      Order Placed
      """)
    h=input("do you want to continue shopping yes or no-->")
    if h == "yes":
        return True
    elif h == "no":
        return False
    else:
        print("Invalid input,exiting.....")
        return False

def pre():
    l=None
    print("            OAK WOOD COMPUTERS")
    print("""Pre-built Computers:
    1.high end pc
    2.mid end pc
    3.low end pc
    """)
    ch = int(input("Enter your choice(Numbers)-->:")) 
    if ch==1:
        print("             OAK WOOD COMPUTERS")
        print("""
High end pc:
CPU-	Intel Core i9-13900K / AMD Ryzen 9 7950X
GPU-	NVIDIA GeForce RTX 4090 / AMD Radeon RX 7900 XTX
RAM-	64GB DDR5 (5200MHz+)
Storage-	2TB NVMe SSD + 4TB HDD
Motherboard-	High-end Z790 (Intel) or X670E (AMD)
Cooling-	360mm AIO Liquid Cooler
PSU-	1000W 80+ Platinum
Case-	Full tower with excellent airflow
Extras-	Wi-Fi 6E, Bluetooth 5.2, RGB lighting

Price-2,94,468rs
    """)
        okl=input("do you want to buy yes or no?-->")
        l=bill3(ch)
    elif ch==2:
        print("             OAK WOOD COMPUTERS")
        print("""
Mid end pc:
CPU-	Intel Core i5-13600K / AMD Ryzen 5 7600X
GPU-	NVIDIA GeForce RTX 4070 / AMD Radeon RX 7800 XT
RAM-	32GB DDR5 (5200MHz)
Storage-	1TB NVMe SSD + 2TB HDD
Motherboard-	Mid-range Z790 (Intel) or B650 (AMD)
Cooling-	High-performance air cooler or 240mm AIO
PSU-	750W 80+ Gold
Case-	Mid tower with good airflow
Extras-	Wi-Fi 6, Bluetooth 5.1

price-1,68,267
""")
        okl=input("do you want to buy yes or no?-->")
        l=bill3(ch)
    elif ch==3:
        print("             OAK WOOD COMPUTERS")
        print("""
low end pc:
CPU-	Intel Core i3-12100 / AMD Ryzen 5 5600G
GPU-	NVIDIA GeForce GTX 1660 Super / AMD Radeon RX 6500 XT
RAM-	16GB DDR4 (3200MHz)
Storage-	512GB NVMe SSD
Motherboard-	B660 (Intel) or B450 (AMD)
Cooling-	Stock cooler
PSU-	550W 80+ Bronze
Case-	Compact tower case with basic airflow
Extras-	Basic Wi-Fi adapter (optional)
        
Price-67,307        """)
        okl=input("do you want to buy yes or no?-->")
        l=bill3(ch)
    return l

def bill3(y):
    if y==1:
        p=294468
        int(p)
        en = int(input("Enter quantity of the product-->"))
        add = input("Enter your address-->")
        pay = input("Enter your payment method-->card,cod,netbanking,upi-->")
        ph = int(input("Enter your mobile number--"))
        kj = en*p
        print("REDIRECTING......................................")
        if pay=="upi" or pay=="card" or pay=="netbanking":
            print("REDIRECTING TO PAYMENT WINDOW......................................")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Checking for payment.............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Payment successfull.............")
            print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->High end pc(OAK WOOD)
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{kj}
          Order placed
          """)
        else:
           time.sleep(1)
           print(".............")
           time.sleep(1)
           print(".............")
           print(f"""          OAK WOOD COMPUTERS
             bill:
             Products-->High end pc(OAK WOOD)
             quantity-->{en}
             payment-->{pay}
             address-->{add}
             phone no.-->{ph}
             total price-->{kj}
             Order placed
             """)
    elif y==2:
        p=168267
        en = int(input("Enter quantity of the product-->"))
        add = input("Enter your address-->")
        pay = input("Enter your payment method-->card,cod,netbanking,upi-->")
        ph = int(input("Enter your mobile number--"))
        kj = en*p
        print("REDIRECTING......................................")
        if pay=="upi" or pay=="card" or pay=="netbanking":
            print("REDIRECTING TO PAYMENT WINDOW......................................")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Checking for payment.............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Payment successfull.............")
            print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->Mid end pc(OAK WOOD)
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{kj}
        Order placed
          """)
        else:
           time.sleep(1)
           print(".............")
           time.sleep(1)
           print(".............")
           print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->Mid end pc(OAK WOOD)
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{kj}
          Order placed
          """)
    elif y==3:
        p=67307
        int(p)
        en = int(input("Enter quantity of the product-->"))
        add = input("Enter your address-->")
        pay = input("Enter your payment method-->card,cod,netbanking,upi-->")
        ph = int(input("Enter your mobile number--"))
        kj = en*p
        print("REDIRECTING......................................")
        if pay=="upi" or pay=="card" or pay=="netbanking":
            print("REDIRECTING TO PAYMENT WINDOW......................................")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Checking for payment.............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print(".............")
            time.sleep(1)
            print("Payment successfull.............")
            print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->Low end pc(OAK WOOD)
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{kj}
          Order placed
          """)
        else:
           time.sleep(1)
           print(".............")
           time.sleep(1)
           print(".............")
           print(f"""          OAK WOOD COMPUTERS
          bill:
          Products-->Low end pc(OAK WOOD)
          quantity-->{en}
          payment-->{pay}
          address-->{add}
          phone no.-->{ph}
          total price-->{kj}
          Order placed
          """)
    h=input("do you want to continue shopping yes or no-->")
    if h == "yes":
        return True
    elif h == "no":
        return False
    else:
        print("Invalid input,exiting.....")
        return False

def part_menu(x):
    dj=("select * from" + " " +f"{x}")
    cr.execute(dj)
    ad=cr.fetchall()
    if x=="psu_models":
        print("            OAK WOOD COMPUTERS")
        print("Power Supply Units:")
        print("Number  Model  Price(rs)")
    elif x=="motherboard_models":
        print("            OAK WOOD COMPUTERS")
        print("Motherboards:")
        print("Number  Model  Price(rs)")
    elif x=="cpu_prices":
        print("            OAK WOOD COMPUTERS")
        print("CPUs:")
        print("Number  Model  Price(rs)")
    elif x=="gpu_prices":
        print("            OAK WOOD COMPUTERS")
        print("GPUs:")
        print("Number  Model  Price(rs)")
    elif x=="ram_prices":
        print("            OAK WOOD COMPUTERS")
        print("RAMs:")
        print("Number  Model  Price(rs)")
    elif x=="storage_models":
        print("            OAK WOOD COMPUTERS")
        print("Storage Devices:")
        print("Number  Model  Price(rs)")
    elif x=="pc_cabinets":
        print("            OAK WOOD COMPUTERS")
        print("PC Cabinets:")
        print("Number  Model  Price(rs)")
    elif x=="monitor_prices":
        print("            OAK WOOD COMPUTERS")
        print("Monitors:")
        print("Number  Model  Price(rs)\n")

    if x=="pc_cabinets":
        for i in ad:
            print(i[0], i[1],i[3])
    else:
        for i in ad:
            print(i[0], i[1],i[2])
    ch= int(input("Enter your choice(Numbers)-->:"))
    return ch

while(flag==True):
  print('''                                   Oak Wood Computers                                                                           
                            1.Buy Computer Components                                                                                 
                            2.Sell Computer Components                                       
                            3.Pre-Built Computers                                                             
                            4.build you own pc                             
                            5.exit                                                                                                                                                       
                                                                                      ''')
  try:
    choice =int(input("Enter your choice(Numbers)-->:"))
    if choice == 1:
        ch=buy()
        if ch == 1:
            d=part_menu("monitor_prices")
            f=bill(d,"monitor_prices")
            flag=f
        elif ch == 2:
            d=part_menu("pc_cabinets")
            f=bill(d,"pc_cabinets")
            flag=f
        elif ch == 3:
            d=part_menu("cpu_prices")
            f=bill(d,"cpu_prices")
            flag=f
        elif ch == 4:
            d=part_menu("gpu_prices")
            f=bill(d,"gpu_prices")
            flag=f
        elif ch == 5:
            d=part_menu("ram_prices")
            f=bill(d,"ram_prices")
            flag=f
        elif ch == 6:
            d=part_menu("storage_models")
            f=bill(d,"storage_models")
            flag=f
        elif ch == 7:
            d=part_menu("psu_models")
            f=bill(d,"psu_models")
            flag=f
        elif ch == 8:
            d=part_menu("motherboard_models")
            f=bill(d,"motherboard_models")
            flag=f
    if choice == 2:
        d=sell()
        flag=d
    if choice == 3:
        d=pre()
        flag=d
    if choice == 4:
        d=own()
        flag=d
    if choice == 5:
        print("Exiting.....")
        break
  except ValueError:
    print("Please enter Integer!")

db.close()