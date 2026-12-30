*[Nederlands](#privacybeleid-van-2wakeonlan)*

# 2WakeOnLan privacy policy

There are no accounts, ads or trackers, and the developer cannot see your
devices. Only the optional help per model uses our server; what that keeps is
described below. Without that help the developer gets no data.

- The devices you add (name, MAC address and any addresses), and how long they
  took to start the last five times, and your groups, are saved on your iPhone or iPad. With iCloud sync on, they are also in your own iCloud
  account. You can turn sync off in the app's settings.
- The app sends wake-up signals to the network you are on and to the addresses
  you enter, and connects to those addresses to see whether a device is on.
- If you let your own computer at home send the signal (Home Assistant, a
  Raspberry Pi, a NAS or a webhook), the app keeps its address and the token,
  password or key in your keychain. With iCloud sync on in the app they are
  also in iCloud Keychain, if you use that; it is encrypted end to end, so
  neither Apple nor we can read them. To wake a device, it sends the MAC address to that computer, and to a
  webhook also the name. Disconnect in the app's settings to delete them.
- If you install the 2WakeOnLan Helper on a computer to turn it off, the app
  keeps its key in your keychain in the same way. The app and the helper talk to
  each other directly, on your own network or VPN. The helper sends nothing about
  you or your computer. Once a day it asks GitHub, where its files are, for a
  new version; GitHub then sees your IP address. You can turn that off in the
  menu of its icon.
- While a device starts, its name can be on your Lock Screen and in the Dynamic
  Island. You can turn that off in Settings → 2WakeOnLan → Live Activities. What you
  let the app open after waking is saved with the device; the app or website that
  opens gets the address you filled in.
- If you scan the addresses of a computer with the camera, your iPhone or iPad
  reads the text or code itself. No picture is kept or sent.
- You delete your devices by deleting them in the app.

## Help per model

The app only connects to our server (wolapi.joostiphone.nl) when you use the
help per model. The connection goes through Cloudflare. The server gets no
name or email address, and nothing about the devices in your app. It keeps:

- a public key that your iPhone or iPad made for this, and Apple's proof
  (App Attest) that it is in the real app;
- the transaction number of a purchase, how many credits it has, which models
  you opened with it and when, which of these keys used it, and whether it was
  refunded;
- how many times a day such a key searched, opened a model, asked for the
  balance or sent a report, for 30 days;
- if you report whether it worked: your answer, the firmware version, the model
  and the purchase.

We use this only to give you what you bought and to stop misuse. We do not
sell it or use it for advertising. The words you search for are not kept. Your
IP address is only in the memory of our server, for at most a minute;
Cloudflare handles it to pass on the connection. Backups are kept for 14 days.

Apple handles the payment; we do not see your payment details. The app keeps
your purchases in your keychain, and in iCloud Keychain if you use that. The
steps themselves are not kept on your device.

We keep the data of a purchase as long as its credits can be used. Do you want
it deleted, or do you have a question? Write to **hello@2secret.app** with the
order number from Apple. After deletion the credits are gone.

# Privacybeleid van 2WakeOnLan

Er zijn geen accounts, advertenties of trackers, en de ontwikkelaar kan je
apparaten niet zien. Alleen de optionele hulp per model gebruikt onze server;
hieronder staat wat die bewaart. Zonder die hulp krijgt de ontwikkelaar geen
gegevens.

- De apparaten die je toevoegt (naam, MAC-adres en eventuele adressen), en
  hoelang ze de laatste vijf keer nodig hadden om te starten, en je groepen worden bewaard op je iPhone of iPad. Als iCloud-synchronisatie aanstaat, staan ze ook
  in je eigen iCloud-account. Je kunt synchronisatie uitzetten in de instellingen
  van de app.
- De app stuurt weksignalen naar het netwerk waarop je zit en naar de adressen
  die je zelf invoert, en maakt verbinding met die adressen om te zien of een
  apparaat aanstaat.
- Laat je een eigen computer thuis het signaal versturen (Home Assistant, een
  Raspberry Pi, een NAS of een webhook), dan bewaart de app het adres en het
  token, wachtwoord of de sleutel in je sleutelhanger. Als synchronisatie in de
  app aanstaat, staan ze ook in iCloud-sleutelhanger, als je die gebruikt. Die
  is end-to-end versleuteld, dus Apple en wij kunnen ze niet lezen. Om een apparaat te wekken stuurt de app het
  MAC-adres naar die computer, en naar een webhook ook de naam. Je wist ze door
  in de instellingen van de app de verbinding te verbreken.
- Installeer je de 2WakeOnLan Helper op een computer om hem uit te zetten, dan
  bewaart de app de sleutel daarvan op dezelfde manier in je sleutelhanger. De app
  en het hulpprogramma praten rechtstreeks met elkaar, op je eigen netwerk of VPN.
  Het hulpprogramma verstuurt niets over jou of je computer. Eén keer per dag
  vraagt het GitHub, waar de bestanden staan, om een nieuwe versie; GitHub ziet
  dan je IP-adres. Je zet dat uit in het menu van het pictogram.
- Terwijl een apparaat opstart, kan de naam op je toegangsscherm en in het Dynamic
  Island staan. Dat kun je uitzetten bij Instellingen → 2WakeOnLan → Live activiteiten.
  Wat de app na het wekken opent, wordt bij het apparaat bewaard; de app of website
  die opent, krijgt het adres dat je hebt ingevuld.
- Scan je de adressen van een computer met de camera, dan leest je iPhone of iPad
  de tekst zelf. Er wordt geen foto bewaard of verstuurd.
- Je verwijdert je apparaten door ze in de app te verwijderen.

## Hulp per model

De app maakt alleen verbinding met onze server (wolapi.joostiphone.nl) als je de
hulp per model gebruikt. De verbinding loopt via Cloudflare. De server krijgt
geen naam of e-mailadres, en niets over de apparaten in je app. Hij bewaart:

- een openbare sleutel die je iPhone of iPad hiervoor heeft gemaakt, en het
  bewijs van Apple (App Attest) dat die in de echte app zit;
- het transactienummer van een aankoop, hoeveel credits die heeft, welke
  modellen je ermee hebt geopend en wanneer, welke van deze sleutels de aankoop
  gebruikten, en of je je geld terugkreeg;
- hoe vaak per dag zo'n sleutel zocht, een model opende, het tegoed opvroeg of
  een melding stuurde, 30 dagen lang;
- als je meldt of het is gelukt: je antwoord, de firmwareversie, het model en de
  aankoop.

We gebruiken dit alleen om je te geven wat je hebt gekocht en om misbruik tegen
te gaan. We verkopen het niet en gebruiken het niet voor reclame. De woorden
waarop je zoekt, worden niet bewaard. Je IP-adres staat hooguit een minuut in
het geheugen van onze server; Cloudflare verwerkt het om de verbinding door te
geven. Reservekopieën bewaren we 14 dagen.

Apple regelt de betaling; wij zien je betaalgegevens niet. De app bewaart je
aankopen in je sleutelhanger, en in iCloud-sleutelhanger als je die gebruikt. De
stappen zelf worden niet op je toestel bewaard.

We bewaren de gegevens van een aankoop zolang de credits te gebruiken zijn. Wil
je ze laten verwijderen of heb je een vraag? Mail naar **hello@2secret.app** met
het bestelnummer van Apple. Na het verwijderen zijn de credits weg.
