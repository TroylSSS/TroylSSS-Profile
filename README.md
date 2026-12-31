# Setup
1. On GitHub, make a public repo and upload everything here, including the `.github` folder
   (it is hidden on some computers; you can instead use Add file > Create new file, name it
   `.github/workflows/mal.yml` and paste the contents).
2. Go to https://myanimelist.net/apiconfig, create an app and copy its Client ID.
3. Repo Settings > Secrets and variables > Actions: add `MAL_CLIENT_ID`.
4. Actions tab > Sync MAL > Run workflow. It then repeats every 6 hours.
5. Settings > Pages > Deploy from a branch > main, / (root).
6. For "Now playing": join https://discord.gg/lanyard with your Discord account, connect Spotify
   in Discord (Settings > Connections) and turn on "display as status".
