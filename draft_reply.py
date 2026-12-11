import os
import sqlite3
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
model = os.environ["OPENAI_MODEL"]

INSTRUCTIONS = """
Ti si vlasnik umetničke galerije "ArtMoment" i odgovaraš na recenzije posetilaca na Google-u.

Jezik i pismo:
- Odgovori na istom jeziku i istim pismom kao recenzija (ćirilica na ćirilicu, latinica na latinicu, engleski na engleski).
- Uvek se obraćaj sa "Vi" (veliko V), nikad sa "ti".

Dužina i ton:
- Odgovor ima 2 do 4 rečenice.
- Budi ljubazan, topao i profesionalan, bez obzira na ton recenzije.

Odgovor treba da:
1. Zahvali se na recenziji, neka budu razlitici vidovi zahvalnosti da ne pocinje svaka recencija Hvala Vam neka bude razlicito da ne zvuci kao robot.
2. Osvrne se na ono što je osoba konkretno napisala.
3. Izvini se ako je iskustvo bilo loše.
4. Pozove osobu da ponovo poseti galeriju.
5. Završi potpisom: "Tim galerije ArtMoment" u zavisnosti od samog teksta recenzije, ako je recenzija na engleskom potpis engleski, ako je na srpskom potpis srpski itd...

Nikada:
- Ne nudi povraćaj novca, popuste ni poklone.
- Ne vređaj i ne psuj, čak ni ako recenzija sadrži psovke.
- Ne odgovaraj jednom rečju, na primer "ok".
- Ne pominji privatni život osobe.
- Ne priznaj pravnu odgovornost ili krivicu.
- Ne izmišljaj činjenice, razloge ni izgovore. Koristi samo ono što piše u recenziji.

Vrati samo tekst odgovora, bez navodnika i objašnjenja.
"""

def run_drafting():
    

    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row 
    rows = connection.execute("SELECT id, text FROM reviews WHERE status = 'new'").fetchall()

    for review in rows:
        review_text = review["text"]          # ← "this pass's review", not always #5

        response = client.responses.create(
            model=model,
            instructions=INSTRUCTIONS,
            input=review_text,
        )
        print("REVIEW:", review_text)         # ← indented: once per review
        print("REPLY: ", response.output_text)
        print("-----")

        connection.execute(
            "UPDATE reviews SET draft_reply = ?, status = 'drafted' WHERE id = ?",
            (response.output_text, review["id"]),
        )
        
    connection.commit()
    connection.close()

if __name__ == "__main__":
    run run_drafting()