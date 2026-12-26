# Pen Wars

Flick a pen across a classroom floor and keep at least the tip inside the boundary. The last pen standing wins.

## Play locally

Open index.html in a WebGL browser for solo or shared-device games with 2–8 pens. This version also works on static hosting such as GitHub Pages.

## Host a room

Install Node.js 22 or newer and run `node server.mjs` from this folder. No npm dependencies are needed. Use the printed address on devices connected to the same trusted Wi-Fi network. Choose Host Game, copy the invitation and start once your friends join. The server includes its own multiplayer game page.

Stop with Ctrl+C. Rooms are kept in memory and expire after four hours without a change. Restarting clears them. This server is intended for trusted local networks and listens on port 8787. GitHub Pages cannot run the room server.

## Edit the classroom

Open PenWars_Blender.py in Blender's Scripting workspace and run it to build an editable scene. Save the scene as a .blend file.
