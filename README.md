# Saucedemo, inloggningstester med Selenium (Del 2)

Det här repot innehåller automatiserade UI-tester för inloggningsformuläret på
[saucedemo.com](https://www.saucedemo.com/), en demosida för e-handel som ofta
används för att öva på end-to-end-testning. Syftet med testsviten är att
verifiera att inloggningsflödet fungerar korrekt både när användaren anger
giltiga uppgifter och när något i inmatningen är felaktigt.

Testerna är skrivna i Python och använder **Selenium WebDriver** för att styra
en riktig Chrome-webbläsare, samt **pytest** som testramverk. Varje test
startar från en ren webbläsarsession, navigerar till inloggningssidan, fyller
i formuläret, skickar in det och kontrollerar därefter vad användaren ser
efteråt, antingen produktsidan vid lyckad inloggning eller ett felmeddelande
vid misslyckad. ChromeDriver installeras och hanteras automatiskt av
`webdriver-manager`, så ingen manuell driverkonfiguration krävs.

Tre scenarier täcks. Det första är den lyckade vägen för **G-nivån**, det vill
säga inloggning med de giltiga standarduppgifterna (`standard_user` /
`secret_sauce`) där testet bekräftar att webbläsaren omdirigeras till
`/inventory.html` och att rubriken "Products" visas. De återstående två
testerna täcker kraven för **VG-nivån** genom att skicka in felaktigt
användarnamn respektive felaktigt lösenord, och verifiera att sidan visar
felmeddelandet "Username and password do not match" samtidigt som användaren
stannar kvar på inloggningssidan.

## Krav

- Python 3.10 eller senare
- Google Chrome installerat lokalt

## Kom igång

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
pytest
```
