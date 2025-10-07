import random
"""
1. generálj 10 db véletlen számot 20 és 100 között! A generált azámok írjuk ki a képernyőre.
"""

def veletlen():
    i=1
    while (i<=10):
        """ez a ciklus 10x fog lefutni"""
        #vel=random.random()*81+20 #0 és 1 között generál számokat
        vel=random.randint(20,100)
        """0-t le tudja generálni, de az 1-et sose
                        [0,1) +20
                        [20, 21)
                        [0,1)*100
                        [0, 100)
                        [0,1)*81 + 20
                        [20, 101)
                        """
        print(vel)
        i+=1
    print(i)

#veletlen()

""" generálj 20db érme dobást! írd ki egymás mellé az értékeket. Hány fejet és írást kaptál?"""

def erme():
    e=1
    fej_db=0
    iras_db=0
    while (e<=20):
        dobas=random.randint(0,1)
        if (dobas==0):
            print("fej",end=(", "))
            fej_db+=1
        else:
            print("írás",end=(", "))
            iras_db+=1
        
        e+=1
        print("", end="\n")
        print(f"fejek száma: {fej_db}")
        print(f"írások száma: {iras_db}")

#erme()
      
""" téli napi hőmérséklet adatokat generálj, 88 nap van, -60, 15 fok között. Hány nap volt fagypont felett a hőmérséklet? mekkora volt az átlagos hőmérséklet télen? melyik volt az a nap amikor a legnagyobb volt a hőingás """

def homerseklet():
    h=0
    ossz=0
    fagypont_felett=0
    while (h<88):
        fok=random.randint(-60,15)
        print(fok,end=(", "))
        if (fok>0):
            fagypont_felett+=1
    h+=1
    ossz+=fok #mindig hozzáadjuk az aktuális összeghez az újonnan generált hőm. értéket

    print("",end="\n")
    print(f"fagypont feletti napok száma: {fagypont_felett}")
    print(f"Átlaghőmérséklet: {ossz/88}")

homerseklet()
