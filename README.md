# CarpDash

Logboek voor karpervangsten met automatisch weer, voorspelling, montages en vrienden. Live: https://jeroenteam.github.io/CarpDash/

De vangsten zelf staan niet in deze repository. Zonder Firebase staan ze op het toestel van de gebruiker, met Firebase in een database die alleen na inloggen bereikbaar is.

## Beveiliging

- Zet nooit wachtwoorden, private keys of geheime API-sleutels in deze repository. Bewaar ze in een `.env`-bestand (staat in `.gitignore`) of, bij GitHub Actions, onder **Settings > Secrets and variables**.
- `package.json` is een lijst van de gebruikte bibliotheken, zodat Dependabot kan waarschuwen bij een bekend lek. Bijwerken moet ook in de app zelf gebeuren.
- De `apiKey` van Firebase in `config.js` is een openbaar projectkenmerk en geen geheim. Wie bij de gegevens mag, bepaalt `firestore.rules`.
