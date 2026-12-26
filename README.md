# Pen Wars

Flick a pen across a classroom floor and keep at least the tip inside the boundary. The last pen standing wins.

## Play online

[Host Game](https://vddcdffc.github.io/PenWars/#host) or [Join Game](https://vddcdffc.github.io/PenWars/#join). Enter your name. Guests enter the code and press Submit. The host shares the eight-character code or the invite link and starts the match. Keep the host tab open. A disconnect returns the group to the lobby.

Online play uses PeerJS Cloud for signaling and direct WebRTC data connections. Play with trusted friends because peers may learn your IP address. Some restricted networks block these connections. No separate server installation is needed for browser play.

## Four tiles and the Gulag

Every match uses a 2×2 classroom arena. For 4–8 players, the first elimination sends each player to the Gulag once per match. The first two arrivals duel, and each new arrival watches from behind the cage until their turn. Classroom and duel shots alternate. After ten shots the closer pen to the center wins, with ties continuing until broken.

Beat all queued opponents to glide back with a larger clutch window and more ultimate charge for each clutch. A lone waiting player cannot return without a duel. Reboot credits still work for subsequent ordinary ring-outs.

## Play locally

Open index.html in a WebGL browser for solo or shared-device games with 2–8 pens. This version also works on static hosting such as GitHub Pages.

## Legacy LAN server (earlier rules, no Gulag)

Install Node.js 22 or newer and run `node server.mjs` from this folder. No npm dependencies are needed. Use the printed address on devices connected to the same trusted Wi-Fi network. Choose Host Game, copy the invitation and start once your friends join. The server includes its own multiplayer game page.

Stop with Ctrl+C. Rooms are kept in memory and expire after four hours without a change. Restarting clears them. This server is intended for trusted local networks and listens on port 8787. GitHub Pages cannot run the room server.

## Edit the classroom

Open PenWars_Blender.py in Blender's Scripting workspace and run it to build an editable scene. Save the scene as a .blend file.
