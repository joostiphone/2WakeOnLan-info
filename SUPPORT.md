*[Nederlands](#2wakeonlan-hulp)*

# 2WakeOnLan: support

Questions, problems or ideas? Send an email to **hello@2secret.app** with
"2WakeOnLan" in the subject. Mention your device, the iOS version and the
device you want to wake.

**My device does not wake up.**
Turn on Wake-on-LAN in the BIOS and in the operating system. The app explains
how on the Help tab. Use a network cable, and make
sure your iPhone or iPad is on the same network.

**The app is not allowed to send on my network.**
Turn on 2WakeOnLan in Settings → Privacy & Security → Local Network.

**It says "Not reachable", but the device is on.**
Check the address. A firewall can block the check; in that case set "Port for
the Status" to a port that is open.

**Can I wake devices away from home?**
Yes, with a computer at home that is always on: Home Assistant, a Raspberry Pi,
a NAS, or a webhook in Homey or Node-RED. Set it up under Settings → Wake From
Anywhere. For a Raspberry Pi there is also a [small helper program](helper/README.md).

**Can I also turn a computer off?**
Yes. Install the free [2WakeOnLan Helper](off.html) on that PC, Mac or Linux
computer and scan its code with the app. It works at home and through a VPN.
With Turn Off Later the computer does it by itself after the time you choose.
That needs version 1.3.0 or later of the helper, which updates itself.

**Can the computer turn off at the same time every day?**
Yes, also on days of the week or on a day of the month. Click the icon of the
helper on the computer and choose Turn Off at a Fixed Time. On Linux without a
desktop: `sudo 2wakeonlan-helper schedule shutdown daily 23:00`. Five minutes
before, you get a notice and can cancel it for that time. That needs version
1.4.0 or later of the helper.

**Can I wake several devices at once?**
Yes. Tap + and choose Group. You wake a group with one tap, and also with a
widget, in Control Center and with Siri.

**The Dynamic Island or Lock Screen says to open the app.**
iOS lets an app check for only a short while in the background. Open 2WakeOnLan
to see at once whether the device is on.

**How do I open Moonlight, Plex or another app after waking?**
Make a shortcut with the action Open App in Apple's Shortcuts app. Then edit the
device in 2WakeOnLan, choose Shortcut under After Waking and enter its name. For
a web page or Remote Desktop you need no shortcut.

**How does the help per model work?**
Open the Help tab, tap Help for Your Model and search
for your motherboard, PC, NUC or server. Searching is free. Opening the steps of
a model costs 1 credit; one purchase has 5. A model you opened stays free with
that purchase. Is your model not there? Then do not buy; the general explanation
is free.

**My credits are gone.**
Open Help for Your Model → My Models and tap Restore Purchases. Use the same
Apple Account as when you bought them. Still gone? Write to us with the order
number from Apple. Apple handles refunds: <https://reportaproblem.apple.com>.

# 2WakeOnLan: hulp

Vragen, problemen of ideeën? Mail naar **hello@2secret.app** met "2WakeOnLan" in
het onderwerp. Vermeld je toestel, de iOS-versie en het apparaat dat je wilt
wekken.

**Mijn apparaat wordt niet wakker.**
Zet Wake-on-LAN aan in het BIOS en in het besturingssysteem. De app legt dat
uit op het tabblad Hulp. Gebruik een netwerkkabel,
en zorg dat je iPhone of iPad op hetzelfde netwerk zit.

**De app mag niet verzenden op mijn netwerk.**
Zet 2WakeOnLan aan bij Instellingen → Privacy en beveiliging → Lokaal netwerk.

**Er staat "Niet bereikbaar", maar het apparaat staat aan.**
Controleer het adres. Een firewall kan de controle tegenhouden; stel dan bij
"Poort voor de status" een poort in die openstaat.

**Kan ik apparaten ook buitenshuis wekken?**
Ja, met een computer thuis die altijd aanstaat: Home Assistant, een Raspberry
Pi, een NAS, of een webhook in Homey of Node-RED. Stel dat in bij Instellingen →
Overal vandaan wekken. Voor een Raspberry Pi is er ook een
[klein hulpprogramma](helper/README.md).

**Kan ik een computer ook uitzetten?**
Ja. Installeer de gratis [2WakeOnLan Helper](off.html) op die pc, Mac of
Linux-computer en scan de code met de app. Het werkt thuis en via een VPN.
Met Zet later uit doet de computer het vanzelf na de tijd die je kiest. Daarvoor
is versie 1.3.0 of later van het hulpprogramma nodig; dat werkt zichzelf bij.

**Kan de computer elke dag op dezelfde tijd uitgaan?**
Ja, en ook op dagen van de week of op een dag van de maand. Klik op de computer
op het pictogram van het hulpprogramma en kies Zet uit op een vaste tijd. Op
Linux zonder bureaublad: `sudo 2wakeonlan-helper schedule shutdown daily 23:00`.
Vijf minuten van tevoren krijg je een melding en kun je het voor die keer
annuleren. Daarvoor is versie 1.4.0 of later van het hulpprogramma nodig.

**Kan ik meerdere apparaten tegelijk wekken?**
Ja. Tik op + en kies Groep. Een groep wek je met één tik, en ook met een widget,
in het bedieningspaneel en met Siri.

**In het Dynamic Island of op het toegangsscherm staat dat ik de app moet openen.**
iOS laat een app op de achtergrond maar kort controleren. Open 2WakeOnLan om
meteen te zien of het apparaat aan is.

**Hoe open ik Moonlight, Plex of een andere app na het wekken?**
Maak in de app Opdrachten van Apple een opdracht met de taak Open app. Wijzig
daarna het apparaat in 2WakeOnLan, kies bij Na het wekken voor Opdracht en vul
de naam in. Voor een webpagina of extern bureaublad heb je geen opdracht nodig.

**Hoe werkt de hulp per model?**
Open het tabblad Hulp, tik op Hulp voor jouw model en zoek
je moederbord, pc, NUC of server. Zoeken is gratis. De stappen van een model
openen kost 1 credit; één aankoop heeft er 5. Een model dat je hebt geopend,
blijft gratis met die aankoop. Staat je model er niet bij? Koop dan niets; de
algemene uitleg is gratis.

**Mijn credits zijn weg.**
Open Hulp voor jouw model → Mijn modellen en tik op Herstel aankopen. Gebruik
dezelfde Apple Account als bij de aankoop. Nog steeds weg? Mail ons met het
bestelnummer van Apple. Terugbetalingen regelt Apple:
<https://reportaproblem.apple.com>.
