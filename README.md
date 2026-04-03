# 📧 Bulk Email Scraper

> **English** | **Bosanski** — Scroll down for Bosnian version

---

## 🇬🇧 English

### What is this?
This is a Python tool that automatically visits websites and collects email addresses from them. You give it a list of websites, and it does the work for you — checking the main page, the contact page, and the about page of each site.

It's useful for researchers, marketers, and developers who need to gather contact emails from many websites at once.

---

### Features
- Finds emails from the homepage and subpages (contact/about)
- Logs everything it does so you can see what happened and catch any errors
- Saves all found emails into a CSV file (which you can open in Excel)
- Handles broken or invalid links without crashing
- Crawls websites politely — doesn't overload servers with too many requests

---

### Requirements
Before you start, make sure you have the following installed on your computer:
- [Python 3.x](https://www.python.org/downloads/) — the programming language this tool runs on
- pip — Python's package manager (usually comes with Python)

---

### Installation

**Step 1** — Download the project to your computer:
```bash
git clone https://github.com/n1no01/email-scraper.git
```

**Step 2** — Go into the project folder:
```bash
cd bulk-email-scraper
```

**Step 3** — Install the required packages:
```bash
pip install -r requirements.txt
```

---

### How to Use

**Step 1** — Create your input file

Make a file called `input.csv` and fill it with the websites you want to scan, one per row:
```
domain
example.com
mywebsite.org
anothersite.net
```
*Make sure to have "domain" written in the first row. It won't work without it!

**Step 2** — Run the tool:
```bash
python email_scraper_new.py
```

**Step 3** — Check the results

When it's done, open `output.csv` — it will contain all the email addresses that were found.

> 💡 **Tip:** You can open `.csv` files directly in Microsoft Excel or Google Sheets.

---

### License
This project is licensed under the **MIT License** — you are free to use, modify, and share it.

---

## 🇧🇦 Bosanski

### Šta je ovo?
Ovo je Python alat koji automatski posjećuje web stranice i prikuplja email adrese s njih. Vi mu date listu web stranica, a on obavlja posao umjesto vas — provjerava početnu stranicu, stranicu za kontakt i ostale podstranice.

---

### Mogućnosti
- Pronalazi emailove na početnoj stranici i podstranicama (kontakt/o nama)
- Bilježi sve što radi, tako da možete vidjeti šta se desilo i uhvatiti eventualne greške
- Sprema sve pronađene emailove u CSV fajl (koji možete otvoriti u Excelu)
- Nastavlja raditi čak i ako naiđe na pokvarene ili neispravne linkove
- Pristupa web stranicama "ljubazno" — ne preopterećuje servere previše zahtjevima

---

### Preduvjeti
Prije nego počnete, provjerite da li imate instalirano sljedeće na vašem računaru:
- [Python 3.x](https://www.python.org/downloads/) — programski jezik na kojem ovaj alat radi
- pip — Pythonov menadžer paketa (obično dolazi zajedno sa Pythonom)

---

### Instalacija

**Korak 1** — Preuzmite projekat na vaš računar:
```bash
git clone https://github.com/n1no01/email-scraper.git
```

**Korak 2** — Uđite u folder projekta:
```bash
cd bulk-email-scraper
```

**Korak 3** — Instalirajte potrebne pakete:
```bash
pip install -r requirements.txt
```

---

### Kako koristiti

**Korak 1** — Napravite ulazni fajl

Napravite fajl koji se zove `input.csv` i u njega unesite web stranice koje želite skenirati, jednu po redu:
```
domain
example.com
mojsajt.ba
drugiwebsite.net
```
*Prvi red u ovom fajlu mora da ima "domain". Bez ovog neće raditi!

**Korak 2** — Pokrenite alat:
```bash
python email_scraper_new.py
```

**Korak 3** — Pogledajte rezultate

Kad završi, otvorite `output.csv` — u njemu će se nalaziti sve email adrese koje su pronađene.

> 💡 **Savjet:** Fajlove s nastavkom `.csv` možete direktno otvoriti u Microsoft Excelu ili Google Sheets-u.

---

### Licenca
Ovaj projekat je licenciran pod **MIT licencom** — slobodni ste ga koristiti, modificirati i dijeliti.

---

## Keywords
email scraper, web scraping, Python, BeautifulSoup, data extraction, automated scraping, contact information, email extraction, public repository, open source, domain scraping.