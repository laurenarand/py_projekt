"""
Projekt: Tudengi retseptiabi
Autorid: Lauren Arand ja Betti Kallus
Kirjeldus: Retseptide soovitamine olemasolevate
koostisosade ja eelarve põhjal.

Käivitamine:
Ava fail main.py Thonnys ja vajuta Run. 
Terminalis käivitamiseks kirjuta: python main.py

Allikad:
Koostisosade hinnad kogutakse Rimi e-poest.
Hinnad võivad muutuda ja sõltuvad toodete saadavusest.
"""

import tkinter as tk
from tkinter import messagebox
import json
import math
import runpy
from pathlib import Path


# Käivitame Rimi hinnakoguja iga kord, kui programm avatakse.
scraperi_fail = Path(__file__).with_name("rimi_scraper.py")

try:
    print("Alustan Rimi hindade uuendamist...")
    runpy.run_path(str(scraperi_fail), run_name="__main__")
except Exception as viga:
    print(f"Rimi hindade uuendamine ebaõnnestus: {viga}")

# Loeme scraperi kogutud hinnad ja toodete andmed JSON-failist.
with open(Path(__file__).with_name("hinnad.json"), "r", encoding="utf-8") as fail:
    andmed = json.load(fail)

# Salvestame hinnad ja toodete info eraldi sõnastikesse.
hinnad = andmed["hinnad"]
tooted = andmed["tooted"]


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
            "leib": (70, "g"),
            "või": (5, "g")
        },
        "aeg": 10
    },
    "Tomati-juustuvõileib": {
        "koostisosad": {
            "leib": (70, "g"),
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
            "sai": (70, "g"),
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
    }
}




def leia_retseptid():
    # Võtame kasutaja sisestatud eelarve.
    try:
        eelarve = float(eelarve_sisend.get().replace(",", "."))

        if eelarve < 0:
            messagebox.showerror("Viga", "Eelarve ei saa olla negatiivne")
            return

    except ValueError:
        messagebox.showerror("Viga", "Vale väärtus on sisestatud")
        return

    # Teisendame kogused ühikutesse, mida saame omavahel võrrelda.
    def teisenda_kogus(kogus, uhik):
        if uhik == "kg":
            return kogus * 1000, "g"
        elif uhik == "l":
            return kogus * 1000, "ml"
        return kogus, uhik

    tulemused.delete("1.0", tk.END)
    leitud = 0

    # Kontrollime kõiki retsepte.
    for nimi in retseptid:
        puuduvad = []
        maksumus = 0
        hinnad_saada = True

        for koostisosa, vajalik in retseptid[nimi]["koostisosad"].items():

            # Kui koostisosa on kodus olemas, ei pea seda ostma.
            if valikud[koostisosa].get():
                continue

            vajalik_kogus, vajalik_uhik = vajalik

            # Kontrollime, kas selle koostisosa hind on olemas.
            if koostisosa not in tooted:
                hinnad_saada = False
                break

            toode = tooted[koostisosa]

            pakendi_kogus = toode["kogus"]
            pakendi_uhik = toode["uhik"]

            # Kontrollime, kas pakendi kogus on teada.
            if pakendi_kogus is None or pakendi_kogus <= 0:
                hinnad_saada = False
                break

            # Teisendame mõlemad kogused võrreldavatesse ühikutesse.
            vajalik_kogus, vajalik_uhik = teisenda_kogus(
                vajalik_kogus, vajalik_uhik
            )

            pakendi_kogus, pakendi_uhik = teisenda_kogus(
                pakendi_kogus, pakendi_uhik
            )

            # Kontrollime, kas ühikud sobivad kokku.
            if vajalik_uhik != pakendi_uhik:
                hinnad_saada = False
                break

            # Arvutame, mitu tervet pakendit tuleb osta.
            pakkide_arv = math.ceil(vajalik_kogus / pakendi_kogus)

            # Lisame ostetavate pakendite koguhinna.
            ostuhind = pakkide_arv * toode["hind"]
            maksumus += ostuhind

            puuduvad.append({
                "nimi": koostisosa,
                "kogus": vajalik[0],
                "uhik": vajalik[1],
                "pakke": pakkide_arv,
                "toode": toode["nimi"]
            })

        # Näitame retsepti ainult siis, kui kõik vajalikud hinnad on olemas
        # ja ostmine mahub kasutaja eelarvesse.
        if hinnad_saada and maksumus <= eelarve:
            leitud += 1

            tulemused.insert(tk.END, f"{nimi}\n")

            aeg = retseptid[nimi]["aeg"]
            tulemused.insert(tk.END, f"Valmistamisaeg: {aeg} min\n")

            if not puuduvad:
                tulemused.insert(tk.END, "Osta juurde: Mitte midagi\n")
            else:
                tulemused.insert(tk.END, "Osta juurde:\n")

                for asi in puuduvad:
                    tulemused.insert(
                        tk.END,
                        f"- {asi['nimi'].capitalize()}: "
                        f"{asi['kogus']:g} {asi['uhik']}, "
                        f"{asi['pakke']} "
                        f"{'pakk' if asi['pakke'] == 1 else 'pakki'} "
                        f"({asi['toode']})\n"
                    )

            tulemused.insert(
                tk.END,
                f"Juurde ostmise maksumus: {maksumus:.2f} €\n\n"
            )

    if leitud == 0:
        tulemused.insert(
            tk.END,
            "Sobivaid retsepte ei leitud."
        )



def main():
    # Loob rakenduse graafilise kasutajaliidese ja käivitab rakenduse.
    global eelarve_sisend, valikud, tulemused

    aken = tk.Tk()
    aken.title("Vaese tudengi retseptid")

    akna_laius = 550
    akna_korgus = 650

    ekraani_laius = aken.winfo_screenwidth()
    ekraani_korgus = aken.winfo_screenheight()

    x = int((ekraani_laius - akna_laius) / 2)
    y = int((ekraani_korgus - akna_korgus) / 2)

    aken.geometry(f"{akna_laius}x{akna_korgus}+{x}+{y}")
    aken.configure(bg="#f5f5f5")

    # Loome keritava ala
    canvas = tk.Canvas(
        aken,
        bg="#f5f5f5",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        aken,
        orient="vertical",
        command=canvas.yview
    )

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    canvas.configure(yscrollcommand=scrollbar.set)

    # Raam, mille sisse paigutame kõik elemendid
    sisu = tk.Frame(canvas, bg="#f5f5f5")

    sisu_aken = canvas.create_window(
        (0, 0),
        window=sisu,
        anchor="nw"
    )

    def uuenda_kerimist(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def muuda_laiust(event):
        canvas.itemconfig(sisu_aken, width=event.width)

    sisu.bind("<Configure>", uuenda_kerimist)
    canvas.bind("<Configure>", muuda_laiust)

    # Hiirerattaga kerimine
    def hiireratas(event):
        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    canvas.bind_all("<MouseWheel>", hiireratas)

    tk.Label(
        sisu,
        text="Vaese tudengi retseptid",
        font=("Segoe UI", 20, "bold"),
        bg="#f5f5f5"
    ).pack(pady=15)

    tk.Label(
        sisu,
        text="Vali koostisosad, mis sul on kodus olemas:",
        font=("Segoe UI", 12),
        bg="#f5f5f5"
    ).pack(pady=5)

    valikud = {}

    raam = tk.Frame(sisu, bg="#f5f5f5")
    raam.pack()

    rida = 0
    veerg = 0

    for koostisosa in sorted({
    koostisosa
    for retsept in retseptid.values()
    for koostisosa in retsept["koostisosad"]
}):
        muutuja = tk.BooleanVar()
        valikud[koostisosa] = muutuja

        tk.Checkbutton(
            raam,
            text=koostisosa.capitalize(),
            variable=muutuja,
            bg="#f5f5f5"
        ).grid(
            row=rida,
            column=veerg,
            sticky="w",
            padx=30,
            pady=3
        )

        rida += 1

        if rida == 10:
            rida = 0
            veerg = 1

    tk.Label(
        sisu,
        text="Eelarve, palju maksaksid juurde (€):",
        font=("Segoe UI", 12),
        bg="#f5f5f5"
    ).pack(pady=10)

    eelarve_sisend = tk.Entry(
        sisu,
        font=("Segoe UI", 12)
    )
    eelarve_sisend.pack()

    tk.Button(
        sisu,
        text="Leia retseptid",
        command=leia_retseptid,
        bg="#4CAF50",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        padx=20,
        pady=8
    ).pack(pady=15)

    
    # Raam tulemuste ja kerimisriba jaoks
    tulemuste_raam = tk.Frame(sisu)
    tulemuste_raam.pack(padx=15, pady=5, fill="both", expand=True)

    # Tulemuste kast
    tulemused = tk.Text(
        tulemuste_raam,
        height=15,
        width=55,
        font=("Segoe UI", 10),
        wrap="word"
    )
    tulemused.pack(side="left", fill="both", expand=True)

    # Kerimisriba
    tulemuste_kerimisriba = tk.Scrollbar(
        tulemuste_raam,
        orient="vertical",
        command=tulemused.yview
    )
    tulemuste_kerimisriba.pack(side="right", fill="y")

    tulemused.configure(
        yscrollcommand=tulemuste_kerimisriba.set
    )

    aken.mainloop()


if __name__ == "__main__":
    main()