# Kanek Soft AR Arcade — demo

A standalone demo of the Kanek Sports Arcade games in "soft AR". You point your phone camera at the QR code on the back of a Kanek business card, and a game appears in a box standing on the code and follows the card. You play one round (5 shots), see your score and a top 3, then get the prize for your score range.

**This is a demo, not the Kanek platform.** No real prizes, no sessions, no accounts. It never connects to the Kanek Sports Arcade or the Kanek portal. The only thing it stores is a practice top 3 in the phone's own browser storage.

## Using it

Open the site on a phone (Safari on iPhone, Chrome on Android), tap **READY**, allow the camera, and point it at any QR code. A Kanek business card is the intended target.

- **Demo settings** on the start screen stand in for what an admin would set on a short code in the Kanek portal: one fixed game or *Player chooses*, male or female player, jersey color. The page link updates, so a link can carry a setup, for example `?game=golf&player=f&jersey=gold`.
- **On the card:** the box stands on the code and follows it as the card moves.
- **Holding still:** from the moment a shot is taken until it lands, the box stops moving.
- **Card lost:** after about a second without the code, the box moves to the middle of the screen and the round carries on; it goes back to the card when the code is seen again.
- **PIN** keeps the box in the middle of the screen. **No card? Play on screen** appears after 8 seconds of searching.
- Prize ranges: 99–100 Kanek Cash, 93–98 Free Bet, 85–92 Match Play, 75–84 BOGO, 60–74 Free Drink, below 60 no prize. These are the starting ranges from the integration spec.

## How it works

- `index.html`: the camera view, QR tracking, the game box, score and prize screens.
- `qr-worker.js` + `vendor/jsQR.js`: finds the code in camera frames where the browser has no built-in QR detector (iPhone). Android Chrome uses its built-in `BarcodeDetector`.
- `arcade/`: a copy of the Sports Arcade front end. It runs in the arcade's own offline mode (games are played and scored on the phone; no sign-in, no server). An embed block (`tools/embed.html`) opens one game or a picker of games, hides menus and replay buttons, sets the player look, and tells the demo page when a round starts, when each shot starts and ends, and the final score.

To refresh the arcade copy after the live arcade changes:

```
python3 tools/build_arcade.py /path/to/kanek-sports-arcade
```

## Ownership and licenses

The Kanek Sports Arcade code and art in `arcade/` and `assets/` are © Verascan, Inc. d/b/a Kanek, all rights reserved. Being in a public repository grants no right to copy or reuse them.

Third-party pieces: jsQR (Apache License 2.0, `vendor/jsQR-LICENSE.txt`); the Bungee and Press Start 2P fonts (SIL Open Font License).
