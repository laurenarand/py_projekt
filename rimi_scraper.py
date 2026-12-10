
import requests
from bs4 import BeautifulSoup
import json
import re
import time
from datetime import datetime
from pathlib import Path


# Rimi e-poe toodete otsingu aadress.
RIMI_URL = "https://www.rimi.ee/epood/ee/otsing"


# Need on koostisosad, mille hindu meie projekt vajab.
# Iga koostisosa juures on otsingus kasutatav sõna.
koostisosad = {
    "muna": "muna",
    "juust": "juust",
    "kurk": "kurk",
    "tomat": "tomat",
    "lehtsalat": "lehtsalat",
    "piim": "piim",
    "toidukoor": "toidukoor",
    "makaronid": "makaronid",
    "riis": "riis",
    "kartul": "kartul",
    "tatar": "tatar",
    "hakkliha": "hakkliha",
    "kana": "värske kanafilee",
    "kodujuust": "kodujuust",
    "leib": "leib",
    "sai": "sai",
    "või": "või",
    "merevaik": "merevaik",
    "sibul": "sibul"
}

# Otsingumustrid, mille abil kontrollime, kas toode vastab koostisosale.
# Kasutame täpsemaid mustreid, et vältida sarnase nimega valesid tooteid.

otsingu_mustrid = {
    "muna": r"kanamunad?|munad?",
    "juust": r"juust",
    "kurk": r"\bkurk\b|\bkurgid\b",
    "tomat": r"\btomat\b|\btomatid\b",
    "lehtsalat": r"lehtsalat",
    "piim": r"\bpiim\b",
    "toidukoor": r"toidukoor",
    "makaronid": r"makaronid?",
    "riis": r"\briis\b",
    "kartul": r"\bkartul\b|\bkartulid\b",
    "tatar": r"\btatar\b",
    "hakkliha": r"hakkliha",
    "kana": r"kanafilee|kanarind|kanaliha|kanakoib",
    "kodujuust": r"kodujuust",
    "leib": r"leib",
    "sai": r"\bsai\b",
    "või": r"\bvõi\b",
    "merevaik": r"merevaik",
    "sibul": r"sibul"
}

# Sõnad, mille esinemisel lükkame toote tagasi.
keelatud_sonad = {
    "kurk": [
        "kurkum"
    ],
    "hakkliha": [
        "maitseaine",
        "maitseainesegu"
    ],
    "kana": [
    "kassitoit",
    "kassieine",
    "kiisueine",
    "felix",
    "kassi",
    "koeratoit",
    "lemmikloom",
    "püree",
    "beebitoit",
    "imikutoit",
    "puljong",
    "pihv",
    "pihvid",
    "šnitsel",
    "nugget",
    "nagits",
    "nagitsad",
    "paneeritud",
    "kotlet",
    "sink",
    "fileesink",
    "suits",
    "võileib",
    "võileivad",
    "salat",
    "wrap",
    "tortilla",
    "burger",
    "valmistoit",
    "snäkk"
    ],
    "või": [
        "croissant",
        "küpsis",
        "kook"
    ],
    "kartul": [
        "laastud",
        "krõpsud",
        "chips",
        "friikartulid"
    ],
    "tomat": [
        "tükeldatud",
        "purustatud",
        "konserv",
        "tomatipasta",
        "tomatikaste",
        "passata",
        "ketšup"
    ]
}

# Määrame veebilehele saadetava päringu päised.
# User-Agent aitab veebilehel tuvastada päringu tegija.
päring_päised = {
    "User-Agent": "Mozilla/5.0"
}

def leia_pakendi_kogus(toote_nimi):
    # Kõigepealt kontrollime, kas pakendis on mitu ühesugust ühikut.
    # Näiteks 4x100g tähendab kokku 400 grammi.
    muster_kordne = r"(\d+)\s*[x×]\s*(\d+(?:[,.]\d+)?)\s*(kg|g|ml|l|tk)\b"
    vaste = re.search(muster_kordne, toote_nimi.lower())

    if vaste:
        kordaja = int(vaste.group(1))
        kogus = float(vaste.group(2).replace(",", "."))
        uhik = vaste.group(3)

        return kordaja * kogus, uhik

    # Kui mitme ühikuga pakendit ei leitud, otsime tavalist kogust.
    muster = r"(\d+(?:[,.]\d+)?)\s*(kg|g|ml|l|tk)\b"
    vaste = re.search(muster, toote_nimi.lower())

    if vaste:
        kogus = float(vaste.group(1).replace(",", "."))
        uhik = vaste.group(2)
        return kogus, uhik

    # Kilogrammi kaupa müüdava toote koguseks arvestame 1 kg.
    if re.search(r"\bkg\b", toote_nimi.lower()):
        return 1, "kg"

    return None, None

def otsi_tooteid(otsingusona):
    # Koostame otsingu aadressi koos otsitava koostisosaga.
    parameetrid = {"query": otsingusona}

    # Saadame Rimi veebilehele päringu.
    vastus = requests.get(
        RIMI_URL,
        params=parameetrid,
        headers=päring_päised,
        timeout=20
    )

    # Kontrollime, kas päring õnnestus.
    vastus.raise_for_status()

    # Muudame veebilehe HTML-koodi BeautifulSoup'i abil loetavaks.
    soup = BeautifulSoup(vastus.text, "html.parser")

    # Siia kogume leitud tooted.
    tooted = []

    # Otsime veebilehelt tootepilte, mille alt-tekst sisaldab toote nime.
    for pilt in soup.find_all("img", alt=True):
        toote_nimi = pilt.get("alt", "").strip()

        # Jätame tühja nimega pildid vahele.
        if not toote_nimi:
            continue

        # Liigume pildi vanemate elementide poole,
        # kuni leiame elemendi, mille tekstis on hind.
        element = pilt

        for i in range(8):
            if element.parent is None:
                break

            element = element.parent
            tekst = element.get_text(" ", strip=True)

            # Otsime tekstist hinda, näiteks 1.29 €.
            hind = re.search(
                r"(\d+[,.]\d{2})\s*€",
                tekst
            )

            # Kui hinnani jõudsime, kontrollime saadavust.
            if hind:
                if "ei ole saadaval" in tekst.lower():
                    break

                # Muudame hinna tekstist arvuks.
                hind = float(hind.group(1).replace(",", "."))

                # Leiame toote pakendi koguse ja ühiku.
                kogus, uhik = leia_pakendi_kogus(toote_nimi)

                # Salvestame toote nime, hinna, koguse ja ühiku.
                tooted.append({
                    "nimi": toote_nimi,
                    "hind": hind,
                    "kogus": kogus,
                    "uhik": uhik
                })
                break

    # Eemaldame võimalikud korduvad tooted.
    unikaalsed = {}

    for toode in tooted:
        unikaalsed[toode["nimi"]] = toode

    return list(unikaalsed.values())


def leia_odavaim(koostisosa, tooted):
    sobivad = []

    # Võtame koostisosale vastava otsingumustri.
    muster = otsingu_mustrid[koostisosa]

    # Võtame koostisosale kehtivad keelatud sõnad.
    keelatud = keelatud_sonad.get(koostisosa, [])

    for toode in tooted:
        nimi = toode["nimi"].lower()

        # Kontrollime, kas toote nimi vastab otsingumustrile.
        if not re.search(muster, nimi, re.IGNORECASE):
            continue

        # Kontrollime, ega toote nimes pole keelatud sõnu.
        if any(sona in nimi for sona in keelatud):
            continue

        sobivad.append(toode)

    # Kui sobivaid tooteid ei leitud, tagastame None.
    if not sobivad:
        return None

    # Tagastame sobivatest toodetest kõige odavama.
    return min(sobivad, key=lambda toode: toode["hind"])

def uuenda_hinnad():
    # Siia salvestame leitud hinnad ja toodete nimed.
    hinnad = {}
    tooted = {}

    # Käime läbi kõik projekti koostisosad.
    for koostisosa, otsingusona in koostisosad.items():
        try:
            print(f"Otsin: {koostisosa}")

            # Otsime Rimi e-poest vastava koostisosa tooteid.
            leitud_tooted = otsi_tooteid(otsingusona)

            # Leiame sobivate toodete seast odavaima.
            odavaim = leia_odavaim(
                koostisosa,
                leitud_tooted
            )

            if odavaim is not None:
                hinnad[koostisosa] = odavaim["hind"]

                # Võtame leitud toote koguse ja ühiku.
                kogus = odavaim["kogus"]
                uhik = odavaim["uhik"]

                # Kui lehtsalati kogust ei leitud, arvestame ühe potiga.
                if koostisosa == "lehtsalat" and kogus is None:
                    kogus = 1
                    uhik = "tk"

                # Salvestame toote andmed.
                tooted[koostisosa] = {
                    "nimi": odavaim["nimi"],
                    "hind": odavaim["hind"],
                    "kogus": kogus,
                    "uhik": uhik
                }

                print(
                    f"{koostisosa}: {odavaim['nimi']} "
                    f"- {odavaim['hind']:.2f} €"
                )
            else:
                print(f"{koostisosa}: sobivat toodet ei leitud.")

            # Jätame päringute vahele väikese pausi.
            time.sleep(1)

        except requests.RequestException as viga:
            print(f"{koostisosa}: veebilehega tekkis viga: {viga}")

    # Koostame andmed, mis salvestatakse JSON-faili.
    andmed = {
        "uuendatud": datetime.now().strftime("%d.%m.%Y %H:%M"),
        "hinnad": hinnad,
        "tooted": tooted
    }

    # Salvestame hinnad main.py failiga samasse kausta.
    json_fail = Path(__file__).with_name("hinnad.json")

    with open(json_fail, "w", encoding="utf-8") as fail:
        json.dump(andmed, fail, ensure_ascii=False, indent=4)

    print("\nHindade uuendamine lõpetatud!")
    print(f"Leiti {len(hinnad)} koostisosa hinda.")


# Käivitame hinnakoguja.
if __name__ == "__main__":
    uuenda_hinnad()
