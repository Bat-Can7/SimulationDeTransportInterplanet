import random
import time

tab_voyel2 = ["a", "i", "o"]
tab_voyel = ["a", "e", "y", "u", "i", "o"]
tab_consone = ["z", "r", "t", "p", "q", "s", "d", "f", "g", "h", "j", "k", "l", "m", "w", "x", "c", "v", "b", "n"]
tab_consone2 = ["t", "p", "d", "f", "j", "k", "l", "m", "v", "b"]

class Humain:
    """Classe définissant un Humain.
    Attributs:
        nom : son nom
        sex : son sexe
        chance : sa chance de survie
        mort : si il est mort
        dateMort : la date de son décèe
    Méthodes:
        affiche_humain permet d'afficher le profil de l'humain
        ajout_info permet d'jouter les infos de la mort de l'humain
    """
    def __init__(self, nom, sex, chance, mort = False, jMort = 0):
        self.nom = nom
        self.sex = sex
        self.chance = chance
        self.mort = mort
        self.dateMort = jMort
    def affiche_humain(self):
        print("_______________________________________________________________")
        print("Nom : ", self.nom)
        print("Sexe : ", self.sex)
        print("Chance de survie de cet individue : ", self.chance, " %")
        if (self.mort == True):
            print("Cette personne est décédée le ", self.dateMort[0], "mois de la ",self.dateMort[1], " année(s)")
        print("_______________________________________________________________")

    def ajout_info(self, mois, annee):
        self.mort = True
        self.dateMort = [mois, annee]


class Planete:
    """Classe définissant une Planète.
    Attributs:
        nom : son nom
        qualiVies : sa qualite de vie
        habitatn : son nombre d'habitant
        garage : son nombre de vaisseau
        placeGarage : son nombre de vaisseau max
        id : son numero qui represente sa place
        etat : son état de vie par rapport au nombre d'habitant
    Méthodes:
        get_vaissau permet d'envoyer un vaisseau du garage
        get_nom permet d'envoyer son nom
        get_etat permet d'envoyer son état
        get_nombre_habitant permet d'envoyer son nombre d'habitant
        get_quali permet d'envoyer sa qualité de vie
        get_hab permet d'envoyer les habitants
        afficher_planete permet d'afficher son profil
        ajouter_Humain permet d'ajouter des haumain aux habitants
        renvoy_humain permet d'enlever des habitants
        prend_vaissau permet de prendre un vaisseau du garage
        ajout_vaissau permet d'ajouter un vaisseau du garage
        niveau_population permet de rajuster l'état
        """

    def __init__(self, nom, qualiVie, num):
        self.nom = nom
        self.qualiVie = qualiVie
        self.habitant = []
        self.garage = []
        self.placeGarage = random.randint(3, 5)
        self.id = num
        self.etat = ""

    def get_vaissau(self, n):
        return self.garage[n]

    def get_nom(self):
        return self.nom

    def get_etat(self):
        return self.etat

    def get_nombre_habitant(self):
        return len(self.habitant)

    def get_quali(self):
        return self.qualiVie

    def get_hab(self):
        return self.habitant

    def afficher_planete(self):
        chGarage = " "
        chNombre = ""
        for i in range(1, self.placeGarage + 1):
            if(i - 1 < len(self.garage)):
                chGarage = chGarage + "|" + self.garage[i - 1].get_nom() + "|"
            else:
                chGarage = chGarage + "| vide |"
            chNombre = chNombre + "  " + str(i) + "     "

        print("_______________________________________________________________")
        print("     ______","           NUMERO DE PLANETE : ",self.id)
        print("  __/      \__", "     Nom : ", self.nom)
        print(" /            \ ", "   Nombre d'habitants : ", len(self.habitant))
        print("|              |", "   Qualité de vie sur la planète :" , self.qualiVie)
        print("|              |", "   Entrepôt des vaissaux :")
        print(" \__        __/", " ", chGarage)
        print("    \______/", "       ", chNombre)
        print("_______________________________________________________________")

    def ajouter_Humain(self, tab):
        for i in range (len(tab)):
            self.habitant.append(tab[i])

    def ajouter_un_humain(self, humain):
        self.habitant.append(humain)

    def renvoy_humain(self, nombrePassager):
        tab = []
        for i in range(nombrePassager):
            safe = self.habitant.pop()
            tab.append(safe)
        return tab

    def prend_vaissau(self, n):
        if n <= len(self.garage):
            v = self.garage.pop(n - 1)
            return v
        else:
            print("il n' y a pas de vaissau dans ce hangar")

    def ajout_vaissau(self, vaissau):
        if (len(self.garage) < self.placeGarage):
            self.garage.append(vaissau)
        else:
            print("Le garage est plein, ce vaissau ne pas aller sur cette planète")

    def niveau_population(self):
        bas = (70 * self.qualiVie) // 10
        haut = (260 * self.qualiVie) // 10
        if( len(self.habitant) < bas):
            self.etat = "souspeuple"
        if( len(self.habitant) > bas) and (len(self.habitant) < haut):
            self.etat = "normal"
        if(len(self.habitant) > haut):
            self.etat = "surpeuple"
        return etat


class Vaissau:
    """Classe définissant un Vaisseau.
    Attributs:
        nom : son nom
        taille : sa taille
        vitesse : sa vitesse
        passager : son nombre de passager à bord
        caburant : le nombre carburant restant
    Méthodes:
        afficher_vaissau_trajet permet d'afficher le profil du vaisseau lors d'un trajet
        afficher_vaissau permet d'afficher le profil du vaisseau
        get_nom permet d'envoyer son nom
        get_vitesse permet d'envoyer sa vitesse
        get_passager permet d'envoyer ses passagers
        get_carburrant permet d'envoyer son carburrant
        place_vaissau permet d'envoyer son nombre de place
        perte_carburant permet de retirer du caburrant
        ajouter_passager permet d'ajouter des passagers
        suprimer_passager permet de retirer des passagers
        vide_vaissau permet de vide tous les passagers du vaisseau
    """

    def __init__(self, nom, taille, vitesse):
        self.nom = nom
        self.taille = taille
        self.vitesse = vitesse
        self.passager = []
        self.carburant = 100

    def afficher_vaissau_trajet(self, t, tRestant, dTrajet, event):
        print("_______________________________________________________________")
        print("       Trajet : ", t, "    nom vaissau : ", self.nom)
        print("  ____________________/|", "    trajet restant : ", tRestant, " / ", dTrajet)
        print(" /_|    ", len(self.passager), " passagers |", "    passagers perdus : ")
        print("/______________________|", "    carburant : ", self.carburant)
        print(event)
        print("_______________________________________________________________")

    def afficher_vaissau(self):
        print("_______________________________________________________________")
        print("             nom vaissau : ", self.nom)
        print("  ____________________/|", "    taille du vaissau : ", self.taille)
        print(" /_|                   |", "    vitesse du vaissau : ", self.vitesse)
        print("/______________________|", "    carburant : ", self.carburant)
        print("_______________________________________________________________")

    def get_nom(self):
        return self.nom

    def get_vitesse(self):
        return self.vitesse

    def get_passager(self):
        return self.passager

    def get_carburrant(self):
        return self.carburant

    def perte_carburant(self, n):
        self.carburant = self.carburant - n

    def place_vaissau(self):
        return self.taille

    def ajouter_passager(self, hab, n):
        for i in range(n):
            self.passager.append(hab[i])

    def suprimer_passager(self, n):
        tab = []
        if len(self.passager) >= n:
            for i in range (n):
                a = self.passager.pop()
                tab.append(a)
        else:
            for i in range(len(self.passager)):
                a = self.passager.pop()
                tab.append(a)
        return tab

    def vide_vaissau(self):
        self.passager = []

def random_nom(nombreMin, nombreMax, tab1, tab2):
    """Cette fonction permet de cree un nom aléatoire
        Entré : nombreMin le nomrbe de caraxtère minimun du nom, nombreMax le nomrbe de caraxtère maximun du nom,
                tab1 un tableau de caractère voyelle, tab2 un tableau de carractère consone
        sortie : chaine de caractère qui represente le nom créer
    """
    n = ""
    for i in range(random.randint(nombreMin, nombreMax)):
        if (i % 2 == 0) :
            k = random.randint(0, len(tab2 )- 1)
            n = n + tab2[k]
        else:
            k = random.randint(0, len(tab1) - 1)
            n = n + tab1[k]
    return n

def cree_humain():
    """Cette fonction permet de créer les attributs pour créer une classe Humain
        sortie : les attributs pour creer une classe Humain
    """
    tab_nom = ["Jammy", "Francois", "Kevin", "Jax", "Marc", "Josef"]
    m = random.randint(0, len(tab_nom) - 1)
    p = tab_nom[m]
    n = random_nom(4, 8, tab_voyel, tab_consone)
    nomPremon = n.upper() + " " + p
    tab_s = ["Homme", "Femme"]
    s = random.choice(tab_s)
    c = random.randint(0, 100)
    return nomPremon, s, c

def ajout_humain(nombreH, n):
    """Cette fonction permet d'ajouter un nombre d'humain a une palnète
        Entré : nombreH nombre entier d'humain que l'on souhaite ajouter, n nombre entier qui représante le numéro de la planète
    """
    global tabPlanete
    for i in range(nombreH):
        b = cree_humain()
        a = Humain(b[0], b[1], b[2])
        tabPlanete[n].ajouter_un_humain(a)

def creer_planete(nombreP):
    """Cette fonction permet de créer un nombre classe Planete
        Entré : nomrbeP nombre entier de planète que l'in veut créer
    """
    global tabPlanete
    for i in range (nombreP):
        a = Planete(random_nom(3, 6, tab_consone, tab_voyel).upper(), random.randint(6, 18), i + 1)
        tabPlanete.append(a)

def creer_vaissau():
    """Cette fonction permet de créer les attributs pour une classe Vaissau et la créer
        Sortie : une classe Vaissau
    """
    n = random_nom(6, 6, tab_voyel2, tab_consone2)
    t = random.randint(12, 26)
    v = random.choice([1, 1, 1, 1, 2 , 2, 3])
    return Vaissau(n, t, v)

def distance(n, planete):
    """Cette fonction permet de créer des distance entre les planètes
        Entré : n nombre entier le nombre de planète, planete tableau contenant les planètes
        sortie : dictionnaire des distance entre planètes
    """
    dico = {}
    r = 0
    for i in range(n):
        for j in range (i+1, n):
            r = r + 1
            dico[r] = [random.randint(6, 10), planete[i], planete[j]]
            print(planete[i].get_nom(), " --> ", planete[j].get_nom())
    return dico

def deplacement(nom1, nom2, nP):
    """Cette fonction permet de trouver la distance entre deux planètes
        Entré : nom1 str nom de la planète de départ, nom2 str nom de la planète d'arriver
        Sortie : int distance entre les deux palanètes, ch str qui indique le trajet
    """
    global tabPlanete
    global dicoDistancePlanete
    ch = str(tabPlanete[nom1 - 1].get_nom()) + " --> " + tabPlanete[nom2 - 1].get_nom()
    print(ch)
    for i in range(1, len(dicoDistancePlanete) + 1):
        if(dicoDistancePlanete[i][1] == tabPlanete[nom1 - 1]) or (dicoDistancePlanete[i][2] == tabPlanete[nom1 - 1]):
            if(dicoDistancePlanete[i][1] == tabPlanete[nom2 - 1]) or (dicoDistancePlanete[i][2] == tabPlanete[nom2 - 1]):
                return dicoDistancePlanete[i][0], ch

def prendre_vaissau_trajet(nP):
    """Cette fonction permet de prendre un vaisseau sur une planète
        Entré : nP nombre entier qui représente le numéro de planète
        Sortie : Le vaisseau voulut
    """
    global tabPlanete
    tabPlanete[nP - 1].afficher_planete()
    n = int(input("Donnez le numéro du vaissau que vous voulez prendre"))
    vaissau = tabPlanete[nP - 1].prend_vaissau(n)

    if (tabPlanete[nP - 1].etat == "normal"):
        nombreMoins = random.randint(0, vaissau.place_vaissau() // 3)
    else:
        nombreMoins = random.randint(3, vaissau.place_vaissau() // 2)

    tabPassager = tabPlanete[nP - 1].renvoy_humain(vaissau.place_vaissau() - nombreMoins)
    vaissau.ajouter_passager(tabPassager, vaissau.place_vaissau() - nombreMoins)
    return vaissau

def evenment_trajet(t, vaissau, nomTrajet):
    """Cette fonction permet traverser les différents événement lors du trajet
        Entré : t nombre intier qui indique le nombre d'étapes du trajet,
                vaissau une classe Vaissau, nomtrajet str qui indique le trajet
        Sortie : le vaisseau, un bool pour savoir si le vaisseau est détruit ou pas
    """
    global tabHuaminMort
    v = False
    t = t // vaissau.get_vitesse()
    i = 0
    while i < t and v == False:
        #evenement
        time.sleep(2)
        vaissau.perte_carburant(4 * vaissau.get_vitesse())
        stock = event()
        tabNombre = [0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3 ,4]
        a = random.choice(tabNombre)
        if(a == 4):
            v = True
        safe = vaissau.suprimer_passager(stock[a][0])
        vaissau.afficher_vaissau_trajet(nomTrajet, i + 1, t, stock[a][1])
        if vaissau.get_carburrant() <= 0:
            print("Le vaisseau est tombé à court de carburrant et il est perdue à jamais")
            v = True
        i = i + 1
        for k in range(len (safe)):
            safe[k].ajout_info(mois, annee)
            tabHuaminMort.append(safe[k])
    return vaissau, v

def arriver_planete(vaissau, planete):
    """Cette fonction permet au vaisseau d'arriver sur la planéte
        Entré : vaisseau classe vaisseau, planete classe Planéte
    """
    planete.ajouter_Humain(vaissau.get_passager())
    vaissau.vide_vaissau()
    planete.ajout_vaissau(vaissau)

def ajout_hab(n):
    """Cette fonction permet d'ajouter des habitants à chacune des palnètes
        Entré: n nombre entier de planètes
    """
    global tabPlanete
    for i in range(n):
        k = 3
        if(tabPlanete[i].get_etat() == "souspeuple"):
            k = 2
        if(tabPlanete[i].get_etat() == "surpeuple"):
            k = 4
        ajout_humain(((tabPlanete[i].get_nombre_habitant() * tabPlanete[i].get_quali()) // 10 )// k, i)
        print("La population de ", tabPlanete[i].get_nom(), " a augmenté de", ((tabPlanete[i].get_nombre_habitant() * tabPlanete[i].get_quali()) // 10 )// k)

def retirer_hab(n):
    """Cette fonction permet de retirer des habitants à chacune des palnètes
        Entré: n nombre entier de planètes
    """
    global tabPlanete
    global tabHuaminMort
    for i in range(n):
        stock = tabPlanete[i].renvoy_humain(tabPlanete[i].get_nombre_habitant() // 30)
        print("La population de ", tabPlanete[i].get_nom(), " a diminué de", tabPlanete[i].get_nombre_habitant() // 30)
        for k in range(len(stock)):
            stock[k].ajout_info(mois, annee)
            tabHuaminMort.append(stock[k])


def event():
    """Cette fonction permet de créer un dictionnaire d'événement
        Sortie : le dictionaire contenant les événement
    """
    dicoEvent = {0 : [0, ""], 1 : [1, "Evénement : Un réglement de compte entre les passagers du vaissau a tué une personne"], 2 : [3, "Evènement : 3 passagers sont morts à bord du vaisseau à cause d'une fumée toxique"], 3 : [6, "Evènement : Un asteroîde a percuté le vaissau"], 4 : [0,"Evènement : Le vaissau a été détruit"] }
    return dicoEvent

def afficher_planete(n):
    """Cette fonction permet d'afficher tous les profils des planètes
        Entré : n nombre entier de planètes
    """
    global tabPlanete
    for l in range(n):
        tabPlanete[l].afficher_planete()

tabHuaminMort = []
temps = 3
fin = False
vaissauTrajet = ""
annee = 0
mois = 0
tabPlanete = []
#nombre de planètes
nombreDePlanete = random.randint(3, 5)

#création des planètes
for i in range(nombreDePlanete):
    creer_planete(nombreDePlanete)
    ajout_humain(random.randint(80, 120), i)
    tabPlanete[i].ajout_vaissau(creer_vaissau())


dicoDistancePlanete = distance(nombreDePlanete, tabPlanete)



while fin == False:
    ok = False
    #action pour chaque mois
    print("¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤")
    mois = mois + 1
    if(mois == 13):
        mois = 1
        annee = annee + 1
    print("l'année(s) ", annee," du mois ", mois)
    retirer_hab(nombreDePlanete)
    time.sleep(2)
    temps = temps - 1
    if(temps == 0):
        temps = 3
        ajout_hab(nombreDePlanete)
    print("Il reste ", temps, "mois avant l'arrivée d'huamains")
    afficher_planete(nombreDePlanete)
    time.sleep(10)

    while ok == False :
        action = int(input("choisissez l'action que vous voulez faire en donnant le numéro de l'action : \n 1- Voyage entre deux planètes \n 2- Construire un vaissau \n 3- Voir le profil d'un humain \n 4- Voir le profil d'un vaissau \n 5- Pour finir la partie"))
        if(action == 1):
            time.sleep(2)
            depart = int(input("Indiquez par son numéro, la planète de départ"))
            arriver = int(input("Indiquez par son numéro, la planète d'arrivée"))
            stockTrajet = deplacement(depart, arriver, nombreDePlanete)
            vaissauTrajet = prendre_vaissau_trajet(depart)
            vaissauTrajet.afficher_vaissau()
            v = evenment_trajet(stockTrajet[0], vaissauTrajet, stockTrajet[1])
            if v[1] == True:
                arriver_planete(vaissauTrajet, tabPlanete[arriver - 1])
            time.sleep(2)
            ok = True

        if(action == 2):
            z = int(input("Indiquez le numéro de la planète sur laquelle arrivera le nouveau vaissau"))
            tabPlanete[z - 1].ajout_vaissau(creer_vaissau())
            temps = temps + 2
            time.sleep(2)
            ok = True

        if(action == 3):
            w = int(input("choisissez l'action que vous voulez faire en donnant le numéro de l'action : \n 1- Humain sur une planete \n 2- Humain mort"))
            if(w == 1):
                z = int(input("Indiquez le numéro de la planète, sur laquelle vous souhaitez voir le profil d'un humain"))
                tabPlanete[z - 1].afficher_planete()
                y = int(input("Indiquez le rang de l'humain dont vous souhaitez voir le profil"))
                tabPlanete[z - 1].get_hab()[y - 1].affiche_humain()
            if(w == 2):
                print(len(tabHuaminMort))
                z = int(input("Indiquez le rang de l'humain dont vous souhaitez voir le profil"))
                tabHuaminMort[z - 1].affiche_humain()
            time.sleep(2)

        if(action == 4):
            z = int(input("Indiquez le numéro de la planète sur laquelle vous voulez voir le vaisseau"))
            tabPlanete[z - 1].afficher_planete()
            y = int(input("Indiquez le numéro du vaissau dont vous souhaitez voir le profil"))
            tabPlanete[z - 1].get_vaissau(y - 1).afficher_vaissau()
            time.sleep(2)

        if(action == 5):
            ok = True
            fin = True
    print("¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤")

#nombre d'habitant au totale sur tous les planètes
point = 0
for o in range(nombreDePlanete):
    point = point + tabPlanete[o].get_nombre_habitant()
print(point)



