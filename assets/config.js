/* SMBL · Formular-Dienst. Die einzige Stelle, an der der Formular-Endpoint steht.
   Solange hier der Platzhalter steht, öffnen alle Formulare wie bisher das Mailprogramm (mailto).
   Einrichten in 3 Schritten (Details in GOLIVE.md):
   1. formspree.io: Konto mit info@smblmedia.com anlegen, „New Form“, Name „smblmedia.com“.
   2. Die Form-URL (https://formspree.io/f/abcd1234) unten statt des Platzhalters eintragen.
   3. Speichern, committen, pushen. Testanfrage über /fahrschulen.html schicken und im Postfach prüfen. */
window.SMBL_FORMS = {
  endpoint: 'https://formspree.io/f/DEINE-FORM-ID'
};
