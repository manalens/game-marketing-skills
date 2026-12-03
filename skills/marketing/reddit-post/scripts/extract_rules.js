// Subreddit rules extractor for references/subreddits.csv. Run in the DevTools console on https://www.reddit.com while signed in.
// Reads public rules and sidebar info only. Posts nothing. About 2.5 seconds per subreddit.
(async () => {
  const SUBS = ["indiegames", "IndieGaming", "IndieDev", "CozyGamers", "cozygames", "CosyGames", "ComfortGamers", "playmygame", "gamedev", "Games", "incremental_games", "gaming", "webdev", "gamedevscreens", "gameDevPromotion", "gamecapsule", "SoloDevelopment", "WebGames", "itchio", "freegames", "WholesomeGames", "roguelikes", "roguelites", "metroidvania", "HorrorGames", "visualnovels", "pixelart", "lowpoly", "godot", "Unity3D", "unrealengine", "gamemaker", "threejs", "DestroyMyGame", "playtesters", "screenshotsaturday", "pcgaming", "pcmasterrace", "truegaming", "patientgamers", "gamingsuggestions", "ShouldIbuythisgame", "gamingnews", "gamingvids", "GirlGamers", "retrogaming", "indiegamereviews", "Steam", "IndieGameWishlist", "LetsPlayMyGame", "betatests", "GameTesting", "GameDevelopment", "gamedesign", "GameDevs", "IndieGameDevs", "sologamedev", "SoloDev", "devblogs", "TheMakingOfGames", "truegamedev", "leveldesign", "gamejams", "proceduralgeneration", "roguelikedev", "VoxelGameDev", "vrdev", "retrogamedev", "gameassets", "TechnicalArtist", "shaders", "unity", "Unity2D", "UnrealEngine5", "defold", "bevy", "love2d", "pico8", "RPGMaker", "RenPy", "twinegames", "construct", "phaser", "gdevelop", "monogame", "raylib", "gbstudio", "tic80", "fantasyconsoles", "blender", "3Dmodeling", "gameart", "conceptart", "aseprite", "low_poly", "PS1Graphics", "VoxelArt", "voxel", "MagicaVoxel", "GameAudio", "GameMusicComposition", "gamemusic", "chiptunes", "sounddesign", "4Xgaming", "grandstrategy", "StrategyGames", "RealTimeStrategy", "rts", "TowerDefense", "CityBuilders", "BaseBuildingGames", "tycoon", "automationgames", "factorygames", "survivalgaming", "survivalhorror", "HorrorGaming", "soulslikes", "DungeonCrawler", "HackAndSlash", "ARPG", "CRPG", "JRPG", "rpg_gamers", "MMORPG", "MMO", "MonsterTamers", "creaturecollectors", "otomegames", "DatingSims", "interactivefiction", "adventuregames", "pointandclick", "HiddenObjectGames", "NarrativeGames", "walkingsimulators", "openworldgames", "ImmersiveSim", "stealthgames", "boomershooters", "FPS", "shmups", "Fighters", "fightinggames", "rhythmgames", "racinggames", "simracing", "flightsim", "deckbuildinggames", "cardgames", "AutoBattler", "puzzlevideogames", "Platformers", "wordgames", "EducationalGames", "localmultiplayergames", "couchcoop", "CoOpGaming", "linux_gaming", "macgaming", "SteamDeck", "NintendoSwitch", "Switch", "switch2", "playstation", "xbox", "AndroidGaming", "iosgaming", "MobileGaming", "AppHookup", "virtualreality", "VRGaming", "OculusQuest", "SteamVR", "SBCGaming", "Handhelds", "RetroHandhelds", "gbdev", "gbadev", "NESdev", "n64homebrew", "homebrew", "emulation", "GameDeals", "IndieGameDeals", "FreeGameFindings", "FreeGamesOnSteam", "steamdeals", "kickstarter", "letsplay", "GamerPals", "germangamers", "zocken", "jeuxvideo", "gamedevfr", "videojuegos", "gamedevES", "gamesEcultura", "jogatina", "gamedevbr", "IndianGaming", "gameDevMarketing"];
  const PAUSE_MS = 1200;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const get = async (url) => {
    for (let attempt = 0; attempt < 4; attempt++) {
      const res = await fetch(url, { credentials: "include", headers: { accept: "application/json" } });
      if (res.status === 429) { console.log("Rate limited. Waiting 60 s..."); await wait(60000); continue; }
      if (!res.ok) return { error: res.status };
      try { return await res.json(); } catch (e) { return { error: "not json" }; }
    }
    return { error: 429 };
  };
  const out = { extractedAt: new Date().toISOString(), count: SUBS.length, subs: {} };
  for (let i = 0; i < SUBS.length; i++) {
    const s = SUBS[i];
    const rules = await get(`/r/${s}/about/rules.json`);
    await wait(PAUSE_MS);
    const about = await get(`/r/${s}/about.json`);
    await wait(PAUSE_MS);
    const a = (about && about.data) || {};
    out.subs[s] = {
      error: rules.error || about.error || null,
      name: a.display_name || s,
      type: a.subreddit_type || null,
      subscribers: a.subscribers ?? null,
      submissionType: a.submission_type || null,
      allowImages: a.allow_images ?? null,
      allowVideos: a.allow_videos ?? null,
      publicDescription: a.public_description || "",
      sidebar: (a.description || "").slice(0, 8000),
      rules: (rules.rules || []).map((r) => ({ name: r.short_name || "", appliesTo: r.kind || "", text: r.description || "" })),
    };
    const row = out.subs[s];
    console.log(`${i + 1}/${SUBS.length} r/${s}: ${row.rules.length} rules${row.error ? " (error " + row.error + ")" : ""}`);
  }
  const blob = new Blob([JSON.stringify(out, null, 1)], { type: "application/json" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = `subreddit-rules-${new Date().toISOString().slice(0, 10)}.json`;
  document.body.appendChild(link);
  link.click();
  link.remove();
  console.log("Done. The file is in your Downloads folder.");
})();
