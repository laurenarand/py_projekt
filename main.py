
"""
Projekt: Tudengi retseptiabi
Autorid: Lauren Arand ja Betti Kallus
Kirjeldus: Retseptide soovitamine olemasolevate
koostisosade ja eelarve põhjal.

Hinnad on ligikaudsed ja võivad muutuda olenevalt poest.
"""

import tkinter as tk
from tkinter import messagebox


hinnad = { #hinnad Coop poest
    "muna": 1.90,
    "juust": 1.80,
    "kurk": 1.38,
    "tomat": 2.00,
    "lehtsalat": 1.80,
    "piim": 0.60,
    "toidukoor": 1.50,
    "makaronid": 0.90,
    "riis": 1.50,
    "kartul": 0.79,
    "tatar": 1.20,
    "hakkliha": 2.00,
    "kana": 3.50,
    "kodujuust": 1.40,
    "leib": 0.60,
    "sai": 0.70,
    "või": 1.35,
    "merevaik": 2.00,
    "sibul": 0.50
}

retseptid = {
    "Juustuomlett": {
        "koostisosad": {
            "muna": (2, "tk"),
            "juust": (40, "g"),
            "piim": (30, "ml")
        },
        "aeg": 10
    },
    "Makaronid juustuga": {
        "koostisosad": {
            "makaronid": (100, "g"),
            "juust": (40, "g"),
            "piim": (30, "ml")
        },
        "aeg": 15
    },
    "Tomati-munapuder": {
        "koostisosad": {
            "muna": (2, "tk"),
            "tomat": (100, "g"),
            "sibul": (30, "g")
        },
        "aeg": 10
    },
    "Praekartulid": {
        "koostisosad": {
            "kartul": (250, "g"),
            "sibul": (30, "g")
        },
        "aeg": 25
    },
    "Kana riisiga": {
        "koostisosad": {
            "kana": (120, "g"),
            "riis": (75, "g")
        },
        "aeg": 25
    },
    "Koorene hakklihapasta": {
        "koostisosad": {
            "hakkliha": (100, "g"),
            "makaronid": (100, "g"),
            "sibul": (30, "g"),
            "toidukoor": (50, "ml")
        },
        "aeg": 20
    },
    "Kartulipuder": {
        "koostisosad": {
            "kartul": (250, "g"),
            "piim": (50, "ml"),
            "või": (10, "g")
        },
        "aeg": 25
    },
    "Praemuna võileib": {
        "koostisosad": {
            "muna": (1, "tk"),
            "leib": (1, "tk"),
            "või": (5, "g")
        },
        "aeg": 10
    },
    "Tomati-juustuvõileib": {
        "koostisosad": {
            "leib": (1, "tk"),
            "tomat": (50, "g"),
            "juust": (30, "g"),
            "või": (5, "g")
        },
        "aeg": 5
    },
    "Koorene kanapasta": {
        "koostisosad": {
            "kana": (120, "g"),
            "makaronid": (100, "g"),
            "toidukoor": (50, "ml")
        },
        "aeg": 20
    },
    "Hakklihakaste kartuliga": {
        "koostisosad": {
            "hakkliha": (100, "g"),
            "kartul": (250, "g"),
            "sibul": (30, "g"),
            "toidukoor": (50, "ml")
        },
        "aeg": 30
    },
    "Riis munaga": {
        "koostisosad": {
            "riis": (75, "g"),
            "muna": (1, "tk"),
            "sibul": (30, "g")
        },
        "aeg": 15
    },
    "Juustuga ahjukartulid": {
        "koostisosad": {
            "kartul": (250, "g"),
            "juust": (40, "g"),
            "või": (10, "g")
        },
        "aeg": 35
    },
    "Kodujuustusalat": {
        "koostisosad": {
            "kodujuust": (100, "g"),
            "kurk": (75, "g"),
            "tomat": (75, "g")
        },
        "aeg": 5
    },
    "Tatar hakklihaga": {
        "koostisosad": {
            "tatar": (75, "g"),
            "hakkliha": (100, "g"),
            "sibul": (30, "g")
        },
        "aeg": 25
    },
    "Kana koorekastmes": {
        "koostisosad": {
            "kana": (120, "g"),
            "toidukoor": (50, "ml"),
            "riis": (75, "g")
        },
        "aeg": 25
    },
    "Makaronid tomatikastmega": {
        "koostisosad": {
            "makaronid": (100, "g"),
            "tomat": (100, "g"),
            "sibul": (30, "g")
        },
        "aeg": 20
    },
    "Kurgi-munavõileib": {
        "koostisosad": {
            "sai": (1, "tk"),
            "muna": (1, "tk"),
            "kurk": (50, "g"),
            "või": (5, "g")
        },
        "aeg": 10
    },
    "Kartuli-munaroog": {
        "koostisosad": {
            "kartul": (200, "g"),
            "muna": (1, "tk"),
            "sibul": (30, "g")
        },
        "aeg": 20
    },
    "Tatar võiga": {
        "koostisosad": {
            "tatar": (75, "g"),
            "või": (10, "g")
        },
        "aeg": 15
    },
    "Kanasalat": {
        "koostisosad": {
            "kana": (120, "g"),
            "lehtsalat": (50, "g"),
            "kurk": (50, "g"),
            "tomat": (50, "g")
        },
        "aeg": 10
    },
    "Täidetud juustusai": {
        "koostisosad": {
            "sai": (2, "tk"),
            "juust": (30, "g"),
            "merevaik": (10, "g"),
            "kana": (50, "g")
        },
        "aeg": 15
    }
}

def leia_retseptid():
    try:
        eelarve = float(eelarve_sisend.get().replace(",", "."))

        if eelarve < 0:
            messagebox.showerror("Viga", "Vale väärtus on sisestatud")
            return

    except ValueError:
        messagebox.showerror("Viga", "Vale väärtus on sisestatud")
        return

    # Loome uue akna retseptide kuvamiseks
    uus_aken = tk.Toplevel(aken)
    uus_aken.title("Retseptid")
    uus_aken.geometry("650x550")
    uus_aken.configure(bg="#f5f5f5")

    tk.Label(
        uus_aken,
        text="Retseptid",
        font=("Segoe UI", 17, "bold"),
        bg="#f5f5f5"
    ).pack(pady=10)

    raam = tk.Frame(uus_aken)
    raam.pack(fill="both", expand=True, padx=10, pady=10)

    canvas = tk.Canvas(raam, bg="#f5f5f5")
    scrollbar = tk.Scrollbar(
        raam,
        orient="vertical",
        command=canvas.yview
    )

    sisu = tk.Frame(canvas, bg="#f5f5f5")

    sisu.grid_columnconfigure(0, weight=1) #jagab retseptikastide ala kahe veeru vahel võrdselt
    sisu.grid_columnconfigure(1, weight=1)

    sisu.bind( #bind seob sisemise frame-ga ennast kui configure muutus toimub
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all") #bbox("all") abil arvutatakse sisu piirid uuesti
        )
    )

    canvas.create_window(
        (0, 0),
        window=sisu,
        anchor="nw"
    )

    canvas.configure(yscrollcommand=scrollbar.set) #näitab kerimisnuppu liikumist

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    leitud = 0

    # Otsime sobivaid retsepte
    for nimi in retseptid:
        puuduvad = []
        maksumus = 0

        for koostisosa, kogus_info in retseptid[nimi]["koostisosad"].items():

            kogus, uhik = kogus_info

            if not valikud[koostisosa].get():
                puuduvad.append((koostisosa, kogus, uhik))

                #arvestame terve toiduaine hinna
                maksumus += hinnad[koostisosa]

        if maksumus <= eelarve:
            leitud += 1

            #iga retsept eraldi kastis
            retsepti_raam = tk.Frame(
                sisu,
                bg="white",
                bd=1,
                relief="solid"
            )

            retsepti_raam.grid(
                row=(leitud - 1) // 2,
                column=(leitud - 1) % 2,
                padx=7,
                pady=7,
                sticky="nsew" #retseptikast venib oma lahtris võimalikult kaugele igas suunas
            )

            #retsepti nimi
            tk.Label(
                retsepti_raam,
                text=nimi,
                font=("Segoe UI", 13, "bold"),
                bg="white",
                wraplength=250
            ).pack(anchor="w", padx=10, pady=5)

            # Valmistamisaeg
            aeg = retseptid[nimi]["aeg"]

            tk.Label(
                retsepti_raam,
                text=f"Valmistamisaeg: {aeg} min",
                font=("Segoe UI", 10),
                bg="white"
            ).pack(anchor="w", padx=10)

            # Kõik retseptis vajalikud koostisosad
            tk.Label(
                retsepti_raam,
                text="Vajalikud koostisosad:",
                font=("Segoe UI", 10, "bold"),
                bg="white"
            ).pack(anchor="w", padx=10, pady=5)

            for koostisosa, kogus_info in retseptid[nimi]["koostisosad"].items():

                kogus, uhik = kogus_info

                tk.Label(
                    retsepti_raam,
                    text=f"{koostisosa.capitalize()} - {kogus} {uhik}",
                    font=("Segoe UI", 10),
                    bg="white"
                ).pack(anchor="w", padx=15)

            #puuduvad koostisosad
            tk.Label(
                retsepti_raam,
                text="Osta juurde:",
                font=("Segoe UI", 10, "bold"),
                bg="white"
            ).pack(anchor="w", padx=10, pady=5)

            if not puuduvad:
                tk.Label(
                    retsepti_raam,
                    text="Mitte midagi",
                    font=("Segoe UI", 10),
                    bg="white"
                ).pack(anchor="w", padx=15)

            else:
                for asi, kogus, uhik in puuduvad:
                    tk.Label(
                        retsepti_raam,
                        text=asi.capitalize(),
                        font=("Segoe UI", 10),
                        bg="white"
                    ).pack(anchor="w", padx=15)

            #juurde ostmise maksumus
            tk.Label(
                retsepti_raam,
                text=f"Juurde ostmise maksumus: {maksumus:.2f} €",
                font=("Segoe UI", 10, "bold"),
                bg="white"
            ).pack(anchor="w", padx=10, pady=8)

    #kui ühtegi sobivat retsepti ei leitud
    if leitud == 0:
        tk.Label(
            sisu,
            text="Sobivaid retsepte ei leitud.",
            font=("Segoe UI", 12),
            bg="#f5f5f5"
        ).grid(row=0, column=0, columnspan=2, pady=20)

def main():
    #Loob rakenduse graafilise kasutajaliidese ja käivitab rakenduse.
    global eelarve_sisend, valikud, aken

    aken = tk.Tk() #programmi põhiaken
    aken.title("Vaese tudengi retseptid")

    akna_laius = 550
    akna_korgus = 650

    ekraani_laius = aken.winfo_screenwidth() #meetod, mis võimaldab leida vastava ekraani laiuse ja pikkuse, et aken avaneks alati keskel
    ekraani_korgus = aken.winfo_screenheight()

    x = int((ekraani_laius - akna_laius) / 2)
    y = int((ekraani_korgus - akna_korgus) / 2)

    aken.geometry(f"{akna_laius}x{akna_korgus}+{x}+{y}") #akna suurus ja asukoht ekraanil
    aken.configure(bg="#f5f5f5")

    tk.Label( #tkinteri Label klass, et teha tekstikasti aknasse
        aken,
        text="Vaese tudengi retseptid",
        font=("Segoe UI", 20, "bold"),
        bg="#f5f5f5"
    ).pack(pady=15) #pady=15 jätab 15 pikslit ruumi üleval ja all

    tk.Label(
        aken,
        text="Vali koostisosad, mis sul on kodus olemas:",
        font=("Segoe UI", 12),
        bg="#f5f5f5"
    ).pack(pady=5)

    valikud = {}  #koostisosad, mis on valitud/valimata

    raam = tk.Frame(aken, bg="#f5f5f5")  #loome akna sisse eraldi ala, et paigutada koostisosad
    raam.pack()

    rida = 0
    veerg = 0

    for koostisosa in hinnad:
        muutuja = tk.BooleanVar() #jätab meelde, kas märkeruut on valitud või mitte
        valikud[koostisosa] = muutuja #siis salvestatakse märkeruudu olek

        tk.Checkbutton(
            raam,
            text=koostisosa.capitalize(),
            variable=muutuja,
            bg="#f5f5f5"
        ).grid(row=rida, column=veerg, sticky="w", padx=30, pady=3)  #grid paigutab märkeruudud ridadesse ja veergudesse

        rida = rida + 1

        if rida == 10: #programm paneb koostisosad järgmisesse veergu, kui täis on saanud 10 koostisosa
            rida = 0
            veerg = 1

    tk.Label(
        aken,
        text="Eelarve, palju maksaksid juurde (€):",
        font=("Segoe UI", 12),
        bg="#f5f5f5"
    ).pack(pady=10)

    eelarve_sisend = tk.Entry(aken, font=("Segoe UI", 12)) #eelarve sisestamine
    eelarve_sisend.pack()
    
    tk.Button( #leiab retseptid
        aken,
        text="Leia retseptid",
        command=leia_retseptid,  #nupp kasutab seda funktsiooni
        bg="#4CAF50", #taustavärv
        fg="white", #tekstivärv
        font=("Segoe UI", 12, "bold"),
        padx=20, #ruum teksti kõrvale
        pady=8 #ruum üles-alla
    ).pack(pady=15)

    aken.mainloop() #käivitab tkinteri sündmuste tsükli


if __name__ == "__main__":
    main()
