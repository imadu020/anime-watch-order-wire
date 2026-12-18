#!/usr/bin/env python3
"""Anime Watch-Order Wire — static blog generator. Run: python3 build.py
Colour: hard deep violet-indigo #4527A0 on pure white.
Editorial voice: the Wire desk. Legal streaming links only — no episode
streaming, no copied artwork, no pirated-site links. Original text only.
Host (planned): anime-watch-order-wire.pages.dev
"""
import json, os

BASE = "https://anime-watch-order-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 Dec 2026"
CHECKED_ISO = "2026-12-05"
INDEXNOW_KEY = "a4b87f93d533f57085a80fa86d766999"
ACCENT = "#4527A0"
SITE = "Anime Watch-Order Wire"

LOGO = ('<svg width="22" height="22" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M16 20 L16 44 L33 32 Z" fill="#fff"/>'
        '<rect x="39" y="21" width="12" height="7" rx="3.5" fill="#fff"/>'
        '<rect x="39" y="36" width="12" height="7" rx="3.5" fill="#fff"/></svg>')

CATEGORIES = {
    "watch-orders": ("Watch Orders", "The correct sequence for long franchises — series, seasons, films and specials placed in story order."),
    "filler-guides": ("Filler Guides", "Which episodes are anime-original, which are mixed, and which filler arcs are honestly worth your time."),
    "where-to-watch": ("Where to Watch", "Legal streaming for South-Asian viewers — availability in Pakistan, India and the UAE, and Hindi-dub status, checked honestly."),
}

NAV = [("/", "Home"), ("/category/watch-orders/", "Watch Orders"),
       ("/category/filler-guides/", "Filler Guides"), ("/category/where-to-watch/", "Where to Watch"),
       ("/saved/", "Saved"), ("/about/", "About")]

POSTS = []

POSTS.append(dict(
 slug="one-piece-watch-order-filler-skip",
 title="One Piece Watch Order + the Filler Episodes You Can Skip",
 desc="One Piece in order: the saga-by-saga route through 1,180+ episodes, the roughly 94 pure-filler episodes you can skip, and the one filler arc fans say to keep.",
 cats=["watch-orders", "filler-guides"], franchise="One Piece",
 lede="One Piece looks impossible from the outside — more than 1,180 episodes and counting. The Wire desk route is simpler than it looks: watch in broadcast order, skip a small, well-mapped set of filler, and keep exactly one filler arc.",
 body="""
<h2>The short answer</h2>
<p>Watch One Piece in plain broadcast order, episode 1 onwards. There are no prequels to place, no parallel timelines, and — unlike Naruto or Bleach — no film you must slot between arcs to understand the story. The films are side stories. The only real decision in a One Piece watch order is filler: which anime-original episodes to skip, and which one famous filler arc to keep anyway.</p>
<p>By the Anime Filler List classification, checked by the Wire desk on 5 Dec 2026, One Piece has about 94 pure-filler episodes out of more than 1,180 aired — roughly 8 percent. Some guides quote a figure near 100 because they fold a few mixed or special episodes into the count. Either way, the headline is the opposite of the show's reputation: One Piece is one of the most manga-faithful long-runners ever made. Skipping every pure-filler episode saves you roughly a day and a half of viewing, not months.</p>
<h2>The order, saga by saga</h2>
<p><strong>East Blue (episodes 1–61).</strong> Luffy gathers the first Straw Hats. Almost everything here is story; only episodes 54–60, the Warship Island detour, are pure filler, and episode 61 is mixed, so watch it.</p>
<p><strong>Alabasta (62–135).</strong> The first great saga, ending in the desert kingdom. Skip 98–99 and 102 inside the arc, then 131–143 after it — the Post-Alabasta, Goat Island and Ruluka Island episodes are anime-original breathing space the manga never had.</p>
<p><strong>Skypiea and Water 7 (144–325).</strong> Here sits the exception to every skip list: the G-8 arc, episodes 196–206. It is filler by the book — and it is also the most praised filler arc in shonen, a tight, funny fortress-escape story that plays like a good film. The Wire desk verdict: keep G-8 on a first watch. Skip Ocean's Dream and the Foxy return episodes at 220–225, the recap block at 279–283, and the Boss Luffy specials at 291–292 and 303.</p>
<p><strong>Thriller Bark to Marineford (326–516).</strong> Filler thins out sharply. The Ice Hunter arc (326–336) and Spa Island (382–384) are skippable; the run from Sabaody through Marineford is essentially all story, which is why this stretch is where most new viewers become lifers.</p>
<p><strong>Fish-Man Island to Dressrosa (517–746).</strong> Skip Z's Ambition (575–578) unless you plan to watch the film <em>Film Z</em>, and the Caesar Retrieval episodes (626–627). The crossover specials at 492 and 590 are skippable novelties.</p>
<p><strong>Whole Cake Island to Wano (747–1085).</strong> Modern One Piece barely makes filler at all. The Silver Mine (747–750) and Marine Rookie (780–782) mini-arcs and the Cidre Guild episodes (895–896, a <em>Stampede</em> tie-in) are the main skips. Episodes 1029–1030 give Uta's backstory before <em>Film Red</em> — watch them only if the film is on your list.</p>
<p><strong>Egghead and beyond (1086 onwards).</strong> Watch everything. The anime has since moved towards a seasonal pace with far less padding, and the current arc assumes you know the whole board.</p>
<h2>The complete pure-filler skip list</h2>
<p>54–60 · 98–99 · 102 · 131–143 · 196–206 (G-8 — keep it, honestly) · 220–225 · 279–283 · 291–292 · 303 · 317–319 · 326–336 · 382–384 · 406–407 · 426–429 · 457–458 · 492 · 542 · 575–578 · 590 · 626–627 · 747–750 · 780–782 · 895–896 · 907 · 1029–1030.</p>
<p>Do not skip the mixed canon/filler episodes — ranges such as 45–47, 61, 101, 226, 881–885 and 988–991 mix anime-original scenes with manga material, and skipping them will genuinely confuse you later. When a streaming service's season splits differ from episode numbers — and One Piece is split differently almost everywhere — navigate by episode number, never by season.</p>
<h2>Where do the films fit?</h2>
<p>Nowhere essential. The One Piece films are self-contained adventures released alongside the TV run. If you want them, the natural slots are: <em>Strong World</em> after Thriller Bark, <em>Film Z</em> after Fish-Man Island (with the 575–578 lead-in), <em>Film Gold</em> after Dressrosa, <em>Stampede</em> after Whole Cake Island, and <em>Film Red</em> after Wano, ideally right after episodes 1029–1030. None of them changes the TV story, and the TV story never requires them.</p>
<h2>Watching from Pakistan, India or the UAE</h2>
<p>One Piece streams legally on Crunchyroll in Pakistan and India with English subtitles, with new episodes arriving as simulcast; catalogue depth and dub availability vary by country, so check your local listing before subscribing. Netflix carries portions of the series in several South-Asian and Gulf catalogues, usually older arcs rather than the simulcast. There is no complete legal Hindi dub of the full TV run — Hindi-dubbed batches exist for early material on some services, but a full catch-up in Hindi is not currently a legal option, and any site promising one is not licensed. For airing charts and countdowns while you catch up, our sister site <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> tracks the season; for older classics you can watch free and legally, see <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a>.</p>
<p class="src">Sources: Anime Filler List, One Piece episode classification, checked 5 Dec 2026; broadcast total 1,180+ episodes as of late 2026. Filler classifications are community-maintained, not official Toei rulings. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="naruto-shippuden-boruto-complete-order",
 title="Naruto → Shippuden → Boruto: The Complete Order, Movies Placed",
 desc="The full Naruto franchise order: Naruto (220), Shippuden (500) and Boruto (293), with every film placed between arcs and the filler that actually matters.",
 cats=["watch-orders", "filler-guides"], franchise="Naruto",
 lede="Three series, 1,013 TV episodes and a shelf of films. The Wire desk lays out the one order that works, where each movie belongs, and how much of it you can honestly skip.",
 body="""
<h2>The order in one line</h2>
<p><em>Naruto</em> (220 episodes) → <em>Naruto Shippuden</em> (500 episodes) → <em>Boruto: Naruto Next Generations</em> (293 episodes). That is the spine, and nothing else is required. Everything below is refinement: where the films slot in, which filler to skip, and the one film that is genuinely part of the story.</p>
<h2>Part 1: Naruto (2002–2007) — 220 episodes</h2>
<p>The original series covers Naruto's academy days through the Sasuke Retrieval mission. Its filler problem is famous and oddly convenient: almost all of it sits at the end. Per Anime Filler List, about 90 of the 220 episodes are filler (41 percent), and the pure-filler ranges are 26, 97, 101–106, 136–140 and the enormous block at 143–219.</p>
<p>The Wire desk route: watch 1–135 as broadcast (keeping mixed episodes, which carry story), enjoy episode 101 — the Kakashi's-face episode is filler and also one of the most beloved in the franchise — then jump from 142 straight to 220, the mixed finale that hands over to Shippuden. You will have skipped roughly 80 episodes and missed no plot at all.</p>
<p><strong>Films in Part 1:</strong> <em>Ninja Clash in the Land of Snow</em> fits after episode 101, <em>Legend of the Stone of Gelel</em> after episode 160's point in the story (watch it after the retrieval arc if you are skipping filler), and <em>Guardians of the Crescent Moon Kingdom</em> after episode 196's story position — in practice, watch all three after episode 135 if you want them, since the filler block makes strict placement meaningless. All three are side stories.</p>
<h2>Part 2: Naruto Shippuden (2007–2017) — 500 episodes</h2>
<p>Shippuden resumes after a two-and-a-half-year time skip. Anime Filler List counts 203 pure-filler episodes out of 500 (41 percent), with about 64 more mixed episodes you should watch. The big skippable blocks: Twelve Guardian Ninja (57–71), Three-Tails' Appearance (91–112), Six-Tails Unleashed (144–151 — optional; its jinchuriki story is the best of the early filler), the Past Arc flashbacks (176–196), the Paradise Life on a Boat arc (223–242), the war-era side stories (279–281, 284–295, 303–320), the Infinite Tsukuyomi dream filler (427–450 — the single most-skipped stretch in the series, safely), and the childhood episodes at 480–483.</p>
<p>Keep the Kakashi ANBU material inside the 349–361 range: it is classed as filler or mixed depending on the list, but it is the strongest character writing in Shippuden's back half and it deepens the Obito reveal that surrounds it.</p>
<p><strong>Films in Shippuden:</strong> the ten films are all side stories except in one respect — tone and spoilers. Safe slots: the first <em>Shippuden</em> film after episode 32, <em>Bonds</em> after 71, <em>Inheritors of the Will of Fire</em> after 121, <em>The Lost Tower</em> after 175, <em>Blood Prison</em> after 221, <em>Road to Ninja</em> after 311 (episode 311 is its prologue), and <em>The Last: Naruto the Movie</em> after episode 479 — <em>The Last</em> is the exception: it is canon, it bridges the finale and Boruto, and it is the one film on this page the Wire desk calls required viewing, placed after Shippuden episode 479 and before the wedding episodes that close the series.</p>
<h2>Part 3: Boruto (2017–2023) — 293 episodes, and a warning about numbers</h2>
<p>Boruto is where filler statistics go to mislead. You will read that Boruto is "about 71 percent filler" — the figure in many headlines, and the anchor this site was given. Here is what that number actually counts: only around 74 of its 293 episodes directly adapt the manga, so if every anime-original episode is labelled filler, roughly seven in ten episodes qualify. Under Anime Filler List's stricter labels, however, most of those are classed <em>anime canon</em> — original stories the anime treats as its own continuity, supervised alongside the manga — and only about 28 episodes are pure filler.</p>
<p>Both numbers are describing the same show. The practical route: the manga spine runs through the Sarada arc (19–24), the Chunin Exams (52–66), the Mujina Bandits and Kara build-up (148–151, 157 onwards), the Vessel and Kawaki arcs (181–220ish) and the Code arc that closes Part 1 (282–293). The anime-canon arcs most worth keeping are Mitsuki's Disappearance (71–92) and the Time Slip arc (128–140) for long-time fans. Skip the pure-filler ranges (16–17, 40–41, 48–50, 67–69, 96–97, 112–119, 138–140, 152–154, 156, 256) under either definition. <em>Boruto: Naruto the Movie</em> (2015) is retold and superseded by the Chunin Exams arc — watch the TV version and treat the film as optional.</p>
<h2>Watching legally in South Asia</h2>
<p>The Naruto franchise streams legally on Crunchyroll in Pakistan and India and on Netflix in several regional catalogues, with availability differing by series and country — Shippuden in particular is split across services in some territories. Hindi dubs exist for portions of the franchise on some platforms but do not cover the full run; check the audio options on the title page in your country before assuming. Season charts and character guides live on our sister site <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: Anime Filler List classifications for Naruto, Naruto Shippuden and Boruto, checked 5 Dec 2026. Episode totals: Naruto 220, Shippuden 500, Boruto Part 1 293. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="bleach-thousand-year-blood-war-order",
 title="Bleach + Thousand-Year Blood War: The Full Order",
 desc="Bleach in order: the 366-episode original series with its four big filler arcs marked, the films placed, and Thousand-Year Blood War's 50 filler-free episodes.",
 cats=["watch-orders", "filler-guides"], franchise="Bleach",
 lede="Bleach is the easiest of the big shonen to fix with a skip list: 163 of its 366 original episodes are filler, and almost all of it sits in four clean blocks. Then the sequel arrives with none at all.",
 body="""
<h2>The order in one line</h2>
<p><em>Bleach</em> episodes 1–366 (2004–2012), skipping the filler blocks below → <em>Bleach: Thousand-Year Blood War</em> (2022–2026), all of it, in order. The four films are optional side stories. That is the whole map; the rest of this page is the pruning.</p>
<h2>Why Bleach needs a filler guide more than any other big series</h2>
<p>Anime Filler List counts 163 filler episodes in the original series — 45 percent of the run. But unlike Naruto, where filler is scattered, Bleach parks most of it in four full anime-original arcs, three of which interrupt the main Arrancar storyline mid-flow. A first-time viewer watching uncritically will leave the Soul Society rescue — one of the great arcs in shonen — and walk straight into 45 episodes that the manga never contained and the series never mentions again. Viewers quit there, wrongly believing Bleach falls off a cliff. It does not; the broadcast schedule does.</p>
<h2>The route through the original series</h2>
<p><strong>Episodes 1–63: Agent of the Shinigami and the Soul Society rescue.</strong> Watch all of it except two single filler episodes, 33 and 50. This block is filler-free where it matters and it is the foundation everything else stands on.</p>
<p><strong>Skip 64–109: the Bount arc.</strong> The first and longest filler arc. Skip the whole block and rejoin at 110, where the Arrancar storyline begins. Episode 109 is mixed and recaps the transition; watching it costs nothing.</p>
<p><strong>Episodes 110–167: the Arrancar arc begins.</strong> Watch, with small skips at 128–137 and 147–149 — short anime-original runs tucked inside the canon flow.</p>
<p><strong>Skip 168–189: the New Captain Shusuke Amagai arc.</strong> A complete side story inserted mid-war. Rejoin at 190. The Past arc that follows (around 206–212, mixed in places) is manga material and essential — do not let the skip momentum carry you past it.</p>
<p><strong>Episodes 190–229, then skip 230–265: the Zanpakuto Unknown Tales arc.</strong> The most stylish of the filler arcs — the animators clearly enjoyed giving every sword a face — but it is a 36-episode pause inside the story's climax. First watch: skip. Rewatch: it is the filler most worth returning to.</p>
<p><strong>Episodes 266–316: the Arrancar war concludes.</strong> Watch. Then <strong>skip 317–342, the Gotei 13 Invading Army arc</strong>, the final big filler block, and finish with <strong>343–366, the Lost Substitute Shinigami arc</strong>, which closes the original series. Small scattered filler singles (287, 298–299, 303–305, 355) can be skipped throughout this stretch.</p>
<p>The complete original-series filler list, for your tracker: 33, 50, 64–108, 128–137, 147–149, 168–189, 204–205, 213–214, 228–266, 287, 298–299, 303–305, 311–341, 355. Follow it and 366 episodes become about 203 — a long series, but a tight one.</p>
<h2>The films, placed</h2>
<p>All four are side stories, safe anywhere after their casts are established: <em>Memories of Nobody</em> after episode 117, <em>The DiamondDust Rebellion</em> after episode 125, <em>Fade to Black</em> after episode 125 as well (it draws on the same era), and <em>Hell Verse</em> after episode 299. Watch them for the animation, not the plot; nothing in the series depends on them, and the two early OVAs (<em>Memories in the Rain</em> and <em>The Sealed Sword Frenzy</em>) are curiosities for completists only.</p>
<h2>Thousand-Year Blood War: the payoff, with zero filler</h2>
<p>The sequel adapts the manga's final arc, which the 2004 series stopped short of. Anime Filler List's Thousand-Year Blood War page, checked 5 Dec 2026, records 50 episodes across four parts (2022–2026) with <strong>no reported filler</strong> — every episode is manga canon or anime canon expanding the ending with the original creator's involvement. Watch it straight through, in release order, parts one to four. Because it begins immediately after episode 366's story position, do not start it before finishing the Lost Substitute arc, and expect a sharp jump in production values: this is a modern seasonal production, not a 2004 weekly one.</p>
<h2>Watching legally in South Asia</h2>
<p>Thousand-Year Blood War streams legally on different services by territory — Netflix and Crunchyroll carry Bleach properties in various South-Asian and Gulf catalogues, and the original series' home differs by country, so search both in your region before subscribing. Hindi-dub availability for Bleach is limited and patchy by platform; English subtitles are the reliable route. For season charts while TYBW's final part airs, see <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: Anime Filler List — Bleach (163 filler of 366) and Bleach: Thousand-Year Blood War (50 episodes, no reported filler), checked 5 Dec 2026. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="demon-slayer-mugen-train-film-or-tv",
 title="Demon Slayer: Mugen Train — Film or TV Version First?",
 desc="Mugen Train exists twice: a 117-minute film and a 7-episode TV arc with an original first episode. Which to watch, what each adds, and the full Demon Slayer order.",
 cats=["watch-orders"], franchise="Demon Slayer",
 lede="One arc, two official versions, and a question every new Demon Slayer viewer hits after season 1. The Wire desk answer: pick one — and here is exactly what each choice gives and costs you.",
 body="""
<h2>The situation, plainly</h2>
<p><em>Demon Slayer: Kimetsu no Yaiba — The Movie: Mugen Train</em> (2020) adapts the manga's Mugen Train arc as a single film of about 117 minutes, picking up directly where season 1 ends. A year later, the TV broadcast of season 2 opened with a seven-episode <em>Mugen Train Arc</em> telling the same story again, before continuing into the Entertainment District Arc. Neither version is a recap or a downgrade. They are two cuts of the same arc, and watching both back-to-back means watching the same story twice — the only true mistake available here.</p>
<h2>What the TV version adds</h2>
<p><strong>One entirely new episode.</strong> TV episode 1 is anime-original: it follows the Flame Hashira, Kyojuro Rengoku, on the day before the train mission, investigating a separate demon incident around a station bento stand. It exists in neither the film nor this form in the manga, and it is the single strongest argument for the TV route — it gives Rengoku a full episode in his own right before the arc asks you to care about him.</p>
<p><strong>Breathing room.</strong> The remaining six TV episodes recut the film's story with extended transitions, additional short scenes, new music cues and a new opening and ending. Nothing about the plot changes: the dream infiltration, the fight below the train and the arrival of the Upper Rank play out the same way. What changes is pacing — the TV cut lets quiet moments sit, where the film, built for a cinema sitting, keeps moving.</p>
<h2>What the film does better</h2>
<p><strong>Flow and occasion.</strong> The film is one unbroken 117-minute escalation, scored and mixed for a big room, and it was the version that made this arc a cultural event — for years the highest-grossing anime film in the world. On a first watch, the climax lands harder without opening titles, episode recaps and credit breaks interrupting it. If you are watching with friends, or you simply prefer films, the film is not the "short" option; it is the original one.</p>
<h2>The Wire desk verdict</h2>
<p><strong>Watching on a streaming service, episode by episode? Take the TV arc</strong> — it is already sitting at the front of season 2, the extra Rengoku episode is genuinely worth having, and you will roll straight into Entertainment District without switching apps or titles. <strong>Watching one title at a time, or with other people? Take the film</strong>, then skip season 2's first seven episodes and start Entertainment District at its first episode. What you must not do is watch the film and then the TV arc (or the reverse) expecting new story — beyond the one Rengoku episode, there is none, and the repetition sours an arc that deserves better.</p>
<h2>The complete Demon Slayer order</h2>
<p>1. <strong>Season 1</strong> (26 episodes) — Final Selection through Rehabilitation Training. 2. <strong>Mugen Train</strong> — film <em>or</em> TV episodes 1–7, per the verdict above. 3. <strong>Entertainment District Arc</strong> (11 episodes). 4. <strong>Swordsmith Village Arc</strong> (11 episodes). 5. <strong>Hashira Training Arc</strong> (8 episodes). 6. <strong>Infinity Castle</strong> — the concluding film trilogy, released theatrically from 2025; watch in release order as each part reaches your region.</p>
<p>Two traps to avoid: the <em>To the Swordsmith Village</em> and <em>To the Hashira Training</em> theatrical releases are compilation screenings stitched from TV episodes plus a premiere — they are not new arcs, and series viewers can skip them. And Demon Slayer has effectively no filler problem at all: the TV run adapts the manga straight through, which is precisely why this franchise's only watch-order question is the one this page answers.</p>
<h2>Watching legally in South Asia</h2>
<p>Demon Slayer streams legally on Crunchyroll and Netflix in Pakistan and India, with the film and TV versions' availability varying by service and country — check which version your local catalogue holds before you plan the order above. Muse Asia's official YouTube channel has carried Demon Slayer seasons free and legally in parts of Asia at various times; availability rotates, so verify the current listing in your country. Hindi dubs exist for parts of the franchise on some services but do not cover every season uniformly. Season countdowns and charts are on <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: ufotable's season 2 broadcast structure (Mugen Train Arc, 7 episodes, 2021) and the 2020 film's theatrical release; version differences checked against published episode guides, 5 Dec 2026. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="where-to-watch-anime-legally-pakistan",
 title="Where to Watch Anime Legally in Pakistan (2026)",
 desc="Every legal anime option in Pakistan in 2026: Crunchyroll, Netflix, free official YouTube channels, Prime Video — plus India and UAE notes and Hindi-dub reality.",
 cats=["where-to-watch"], franchise="Guide",
 lede="Pakistan has more legal anime than most viewers realise — including a genuinely free, fully licensed option most people scroll past. The Wire desk maps every real route, and names the catch with each.",
 body="""
<h2>The short list</h2>
<p>Legally, in Pakistan, in 2026, anime lives in four places: <strong>Crunchyroll</strong> for depth and simulcasts, <strong>Netflix</strong> for the big mainstream shelf, <strong>official YouTube channels</strong> — chiefly Muse Asia and Ani-One Asia — for free licensed streaming, and <strong>Amazon Prime Video</strong> for a smaller rotating selection. Everything else you will be recommended, the sites with every episode ever and no price, is unlicensed: it pays nothing to the studios, carries the usual malware and data risks of pirate streaming, and this site will never link to it. The good news is that the legal routes now cover most of what a Pakistani viewer actually wants to watch, on the day it airs in Japan.</p>
<h2>Crunchyroll: the specialist</h2>
<p>Crunchyroll is the world's largest anime service and it operates in Pakistan with localised pricing well below US rates — it cut prices across nearly 100 countries, Pakistan included, and has kept regional pricing since. It is the only legal route to true simulcast at scale: new episodes of airing series, subtitled, typically within hours of the Japanese broadcast. Its back catalogue is the deepest available in the country by a wide margin.</p>
<p>The catches are licensing geography and payment. Rights are sold territory by territory, so a title available on Crunchyroll in the US or India may be absent in Pakistan — always search the exact title in the app while in Pakistan before subscribing for it. Payment needs a card enabled for international transactions; many Pakistani debit cards work once international e-commerce is switched on in your banking app. Note also that Crunchyroll's old free ad-supported tier has been wound down, so in 2026 it is best treated as a paid service with occasional trials.</p>
<h2>Netflix: the household shelf</h2>
<p>Netflix Pakistan carries a solid, mainstream anime shelf: the platform's own originals and exclusives, major films including the Studio Ghibli library, and rotating batches of popular series. It is the easiest service to pay for locally and the one most households already have. Its limits are depth and speed — new seasonal episodes generally arrive in batches after broadcast, if at all, and long franchises are often present only in part. Think of Netflix as the best legal route for films, finished hits and family viewing, and Crunchyroll as the route for keeping up weekly.</p>
<h2>The free legal route most viewers miss: official YouTube</h2>
<p><strong>Muse Asia</strong> and <strong>Ani-One Asia</strong> are licensed distributors that stream full anime episodes free on YouTube, legally, in Pakistan and much of Asia, supported by ads. Their catalogues rotate by licensing window — a series may be fully available this season and gone the next — and they skew towards current and recent titles with English subtitles. For a viewer with no streaming budget, this is not a compromise option; it is a proper catalogue, and it is the Wire desk's first recommendation to students. Individual studios and the official channels of distributors occasionally stream films and first episodes the same way. What does not belong in this category: re-upload channels posting episodes they do not own, however official their names sound. If the channel is not the distributor's verified channel, it is not legal.</p>
<h2>Prime Video and HIDIVE: the smaller shelves</h2>
<p>Amazon Prime Video includes a modest anime selection in its Pakistani offering — worth searching if you already subscribe, not a reason to subscribe by itself. HIDIVE, the specialist service for certain simulcast and back-catalogue titles, has limited and inconsistent availability across South Asia; check its current country support before relying on it for a specific series, because several of its exclusives reach this region late or through other platforms instead.</p>
<h2>The Hindi-dub reality</h2>
<p>Viewers ask the Wire desk about Hindi dubs more than anything else, so, plainly: Hindi-dubbed anime exists legally — Netflix and Crunchyroll both carry Hindi audio for a selection of popular titles, and the selection grows each year — but it covers a minority of the catalogue and almost never the full run of a long franchise. There is no legal service offering complete Hindi dubs of One Piece, Naruto or Bleach end to end. Any website that promises exactly that is unlicensed, whatever its design suggests. English subtitles remain the complete-coverage route, and Muse Asia's free streams are subtitled.</p>
<h2>India and UAE notes</h2>
<p><strong>India</strong> has the region's deepest legal market: Crunchyroll and Netflix both run larger Indian catalogues than Pakistani ones, JioCinema and other local platforms have carried major titles at times, and Hindi dubs launch there first. <strong>The UAE</strong> sits in a different licensing region again — Crunchyroll and Netflix operate, catalogues differ from South Asia's, and some titles available in Karachi are absent in Dubai and vice versa. The rule that survives every border: availability is per-country and per-title, so verify inside the app, in the country, before paying.</p>
<h2>How the Wire desk watches</h2>
<p>One Crunchyroll subscription for the season's simulcasts and the deep catalogue, Netflix if the household already has it for films and finished series, and Muse Asia bookmarked for everything its rotating window makes free. Total pirate sites visited: zero — not from piety, but because in 2026, in Pakistan, they are no longer necessary. For what is airing now, see <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>; for free legal classics, see <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a>.</p>
<p class="src">Sources: Crunchyroll regional pricing and catalogue guidance; Netflix Pakistan catalogue; Muse Asia and Ani-One Asia official channel listings — all checked 5 Dec 2026. Prices are deliberately not quoted: they change, and the app in your country is the only reliable figure. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="anime-with-zero-filler-finished-series",
 title="Anime With Zero Filler: The Finished Short-Series List",
 desc="Finished anime with no filler to skip: Fullmetal Alchemist Brotherhood, Attack on Titan, Death Note, Steins;Gate, Cowboy Bebop and more — with episode counts.",
 cats=["filler-guides"], franchise="List",
 lede="No skip lists, no mixed-episode warnings, no 200-episode commitments. Every series on this page is finished, complete, and filler-free — press play and watch straight through.",
 body="""
<h2>What "zero filler" actually means here</h2>
<p>Filler exists because a weekly anime catches up to a manga that is still being written. The series on this page escaped that trap one of three ways: they adapted a finished or nearly finished source, they were written for anime first, or their studios chose seasonal breaks over padding. The Wire desk's test for this list is strict — a series qualifies only if a first-time viewer can watch every episode in order and never hit an anime-original detour. Episode counts below are the complete TV runs.</p>
<h2>The long ones that still have none</h2>
<p><strong>Fullmetal Alchemist: Brotherhood (64 episodes).</strong> The benchmark. Brotherhood was made after Hiromu Arakawa's manga had essentially reached its end, so all 64 episodes adapt the source in order — one continuous story with a real finale. Its first episode is anime-original framing, not filler: it introduces the world and is referenced by the story itself. If you want one long series with a skip list of zero, this is the answer the Wire desk gives first.</p>
<p><strong>Attack on Titan (89 episodes across four seasons).</strong> The seasonal model used as a weapon: the production simply stopped for years rather than invent material, so the run from the fall of Shiganshina to the final episodes adapts the manga straight through, ending with the two-part finale specials. Eighty-nine episodes, no detours, and a story that only works because nothing in it is disposable.</p>
<h2>The perfect mid-length runs</h2>
<p><strong>Death Note (37 episodes).</strong> A complete cat-and-mouse story adapted from a finished manga. Episode 26 leans on recap, which purists grumble about, but it is part of the broadcast story, not an original detour — watch everything.</p>
<p><strong>Steins;Gate (24 episodes, plus the optional episode 25 OVA).</strong> Adapted from a visual novel with a fixed branching structure, so there was never anything to pad. The slow-looking opening episodes are load-bearing setup; the back half pays off nearly all of them. The sequel series, Steins;Gate 0, is a separate, also-complete watch for afterwards.</p>
<p><strong>Code Geass (50 episodes).</strong> An anime-original production — there was no manga to catch up with, so the two seasons are the story as written, ending in one of the most discussed finales in the medium. The compilation films retell it; the series is the version to watch.</p>
<p><strong>Mob Psycho 100 (37 episodes across three seasons).</strong> Adapted the whole of ONE's manga, season by season, and stopped exactly where the manga stops. Complete, self-contained, and animated with a freedom the filler era rarely allowed.</p>
<p><strong>Parasyte: The Maxim (24 episodes).</strong> A 1980s–90s manga, fully finished for decades before adaptation, filmed in one clean run. Twenty-four episodes, beginning to end, nothing invented.</p>
<h2>The single-cour classics</h2>
<p><strong>Cowboy Bebop (26 episodes).</strong> Anime-original, episodic by design — which is not filler; each standalone episode is the series working as intended, around a five-episode core story that closes properly.</p>
<p><strong>Erased (12 episodes).</strong> A murder-mystery told in twelve episodes adapted from a manga that ended as the anime aired. One sitting is a legitimate way to watch it.</p>
<p><strong>Odd Taxi (13 episodes).</strong> An original mystery where nearly every conversation plants something the finale collects. Thirteen episodes and not one of them is spare.</p>
<h2>Honourable mentions, honestly labelled</h2>
<p><em>Hunter x Hunter (2011)</em> runs 148 episodes with only a couple of recap episodes marring an otherwise faithful run — near-zero rather than zero, and unfinished as a story, so it misses this list on both counts while remaining an easy recommendation. <em>Jujutsu Kaisen</em> and <em>Demon Slayer</em> have no filler but are unfinished. <em>Yu Yu Hakusho</em>, a 1990s weekly production, carries small amounts of padding typical of its era. The Wire desk would rather label these honestly than stretch the list.</p>
<h2>Where to watch them legally</h2>
<p>Most of this list streams legally in Pakistan and India across Crunchyroll and Netflix, split by title and territory — Brotherhood, Attack on Titan and Death Note are staples of both catalogues in the region, while the single-cour titles rotate. Our full breakdown of services, prices-in-principle and the free Muse Asia route is in <a href="/posts/where-to-watch-anime-legally-pakistan/">Where to Watch Anime Legally in Pakistan</a>. Finished-series charts and staff details are on <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: series episode counts and adaptation status checked against Anime Filler List classifications and publisher listings, 5 Dec 2026. "Zero filler" follows the Anime Filler List definition: no episodes classified as filler. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="jujutsu-kaisen-watch-order-jjk-0",
 title="Jujutsu Kaisen Watch Order: Where JJK 0 Fits + the Culling Game",
 desc="Jujutsu Kaisen in order: season 1 (24 episodes), the JJK 0 film placed, season 2's Hidden Inventory and Shibuya arcs (23), and season 3's Culling Game Part 1 (12).",
 cats=["watch-orders"], franchise="Jujutsu Kaisen",
 lede="Jujutsu Kaisen is a short franchise with one confusing object in the middle of it: a prequel film that released second. The Wire desk places JJK 0, both season 2 arcs and the Culling Game in the order that works.",
 body="""
<h2>The short answer: release order</h2>
<p><strong>Season 1 (24 episodes) → <em>Jujutsu Kaisen 0</em> (film) → Season 2 (23 episodes) → Season 3, the Culling Game Part 1 (12 episodes).</strong> That is 59 TV episodes and one film, and it is the order the Wire desk recommends for a first watch. Jujutsu Kaisen adapts Gege Akutami's manga straight through with no anime-original filler arcs, so unlike the big three on this site there is no skip list to manage — every episode is story. The only real questions are where the film goes and whether to watch chronologically instead. Both are answered below.</p>
<h2>Season 1 (2020–21) — 24 episodes</h2>
<p>Yuji Itadori swallows a cursed finger and enrols at Tokyo Jujutsu High. Season 1 covers the Cursed Womb, Kyoto Sister School exchange and Death Painting arcs, and it ends by introducing — in its final stretch and post-credits material — names and faces that the film and season 2 will make central. Watch all 24 episodes; there is nothing skippable and the season is paced like a modern seasonal production, not a weekly filler-era one.</p>
<h2>Jujutsu Kaisen 0 (2021) — the film, placed here</h2>
<p><em>Jujutsu Kaisen 0</em> is a prequel: it adapts the short manga series Akutami published before the main story, following Yuta Okkotsu and the curse Rika a year before Yuji's story begins. It was released in Japanese cinemas in December 2021, after season 1, and that is exactly where a first-time viewer should watch it — after season 1, before season 2. Two reasons. First, season 2 assumes you know Yuta: he is discussed as a major off-screen power through the Shibuya Incident, and his weight in the Culling Game makes no sense without the film. Second, the film's villain and its ending feed directly into season 2's second arc. Watched in release position, nothing is spoiled and everything lands. The film runs about 105 minutes.</p>
<h2>Season 2 (2023) — 23 episodes, two very different arcs</h2>
<p>Season 2 opens with a flashback: episodes 1–5 are the <strong>Hidden Inventory / Premature Death</strong> arc, following Satoru Gojo and Suguru Geto as students, years before season 1. Episodes 6–23 are the <strong>Shibuya Incident</strong>, the present-day arc that changes the series permanently. Watch the season straight through in episode order — the flashback is placed first deliberately, because Shibuya's emotional core is the relationship it establishes. Do not reorder it on a first watch.</p>
<h2>Season 3 (2026) — the Culling Game Part 1, 12 episodes</h2>
<p>Season 3 premiered on 8 January 2026 with a double-episode debut and adapts the Culling Game arc as its first part: 12 episodes, numbered 48–59 in the overall run, picking up directly from the aftermath of Shibuya. A continuation covering the rest of the Culling Game has been announced for a later date; until it airs, episode 59 is where the anime stops, mid-arc, and viewers who need the ending now are in manga territory. Season 3 was simulcast internationally on Crunchyroll from January 2026.</p>
<h2>The chronological order — and why we do not lead with it</h2>
<p>Story-chronologically, the order runs: season 2 episodes 1–5 (Gojo's school days) → <em>JJK 0</em> (Yuta's year) → season 1 → season 2 episodes 6–23 → season 3. It is a legitimate rewatch route and it does make the timeline tidy. But it front-loads a flashback whose revelations are designed to recontextualise a cast you have not met yet, and it asks a new viewer to start with the franchise's saddest arc before they know anyone in it. Release order first; chronological on the rewatch.</p>
<h2>The compilation films: optional recaps</h2>
<p>Two compilation films exist — one retelling the Hidden Inventory / Premature Death arc and the <em>Execution</em> compilation covering Shibuya material — and both are recaps with cinema presentation, not new story. If you have watched the TV seasons, you can skip both. They exist for cinema audiences and for viewers returning after a long break, and the TV versions remain the complete tellings.</p>
<h2>Watching legally in South Asia</h2>
<p>Jujutsu Kaisen streams legally on Crunchyroll in Pakistan and India — season 3's simulcast was a Crunchyroll exclusive — and earlier seasons and the <em>JJK 0</em> film also appear on Netflix in several regional catalogues, with availability differing by country and season. Check the exact title in the app in your country before subscribing for it. Hindi-dub availability for this franchise varies by service and season and is not uniform, so check the audio options on the title page rather than assuming. Season charts and countdowns are on our sister site <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: episode counts and season structure checked against Anime News Network's Jujutsu Kaisen episode index (season 1: 24; film: 105 minutes; season 2: 23; season 3: 12; total 59 TV episodes) and GamesRadar's watch-order guide, 5 Dec 2026. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="attack-on-titan-89-vs-94-episodes-final-chapters",
 title="Attack on Titan: 89 or 94 Episodes? The Final Chapters Count, Explained",
 desc="Why Attack on Titan is listed as 87, 89 and 94 episodes: 87 broadcast episodes, two Final Chapters specials, and the seven-episode streaming cut numbered 88–94.",
 cats=["watch-orders"], franchise="Attack on Titan",
 lede="Three different episode counts for the same finished series, and all three are defensible. The Wire desk explains what each number is counting, which version your streaming service is showing you, and the one finale format to pick.",
 body="""
<h2>The short answer</h2>
<p>Attack on Titan has <strong>87 regular episodes plus two feature-length finale specials</strong>. Count the specials as one instalment each and the series totals <strong>89</strong> — the figure this site and most databases use. On streaming services that cut the two specials into episode-length pieces, the same finale is numbered as episodes 88–94, and the series totals <strong>94</strong>. Nothing is missing and nothing is extra: 89 and 94 are two counts of identical story, differing only in how the ending is sliced. Do not add them together, and do not watch both versions of the finale — they are the same conclusion in two edits.</p>
<h2>The count, season by season</h2>
<p><strong>Season 1: 25 episodes</strong> (numbers 1–25). <strong>Season 2: 12 episodes</strong> (26–37). <strong>Season 3: 22 episodes</strong> (38–59), broadcast in two halves of 12 and 10 a year apart — which is why some catalogues list it as two seasons and shift every later number by one season. <strong>The Final Season: 28 regular episodes</strong> (60–87), released as Part 1 (16 episodes) and Part 2 (12). That brings the weekly-broadcast run to exactly 87 episodes. Then the branding falls apart, because instead of a Part 3 of normal episodes, the ending arrived in a different format entirely.</p>
<h2>The Final Chapters: two specials, three names, one ending</h2>
<p>The conclusion was broadcast as two television specials: <strong>The Final Chapters Special 1</strong> in March 2023, running about an hour, and <strong>Special 2</strong> in November 2023, running about 85 minutes. Depending on the service and the guide, you will see this same material labelled Part 3 and Part 4, the Final Chapters, or simply episodes 88 and 89. All of those labels point at the same two blocks of story. There is no Part 3 of regular episodes hiding anywhere, and there is no episode 90 in this version.</p>
<h2>Where 94 comes from</h2>
<p>For streaming and home release, the two specials were re-edited into seven standard-length episodes — three from the first special, four from the second — numbered <strong>88 to 94</strong>. If your service shows seven shorter entries after episode 87 instead of two long specials, you are looking at this cut. The content is the same story with opening and ending credits reinserted at the cut points. This 94-episode numbering is the one used in official Japanese distribution listings, which is why it keeps appearing in databases even though no version of the show was ever broadcast as 94 weekly episodes.</p>
<h2>And the film: The Last Attack</h2>
<p>In 2024 the two specials were compiled once more, this time as a single theatrical film, <em>Attack on Titan: The Last Attack</em> — the same finale in one cinema sitting, with remixed sound and a short new post-credits scene. It is a third presentation of the ending, not a sequel to it. The Wire desk rule for the whole finale question: <strong>pick exactly one</strong> — the two specials, the seven-episode cut, or the film — and treat the other two as the same shelf item in different packaging.</p>
<h2>The OADs and recap films: optional, honestly labelled</h2>
<p>Eight OAD episodes were released alongside the manga and home video: the <em>Ilse's Notebook</em> story, the two-part <em>No Regrets</em> telling Levi's backstory, the three <em>Lost Girls</em> episodes and two lighter side stories. They are canon-adjacent side material, not required for the main plot; <em>No Regrets</em> is the one most worth your time, best watched after season 2. The theatrical recap films compress seasons you will already have watched and exist for refreshing before a new season — with the series finished, a first-time viewer can skip all of them.</p>
<h2>No filler, and the order is a straight line</h2>
<p>Attack on Titan has no filler at all — the production took multi-year breaks rather than invent material, which is why our <a href="/posts/anime-with-zero-filler-finished-series/">zero-filler list</a> leads with it. The watch order is simply season 1 → 2 → 3 → The Final Season Parts 1 and 2 → one finale format of your choice. Eighty-nine instalments, roughly a weekend-to-week binge depending on your pace — our binge maths on the <a href="/">home page</a> runs the numbers.</p>
<h2>Watching legally in South Asia</h2>
<p>Attack on Titan streams legally on Crunchyroll and Netflix in Pakistan and India, but catalogue shape differs by service and country — in particular, check whether your service lists the finale as two specials or as episodes 88–94 before you queue it, so you do not stop at 87 thinking you are finished. You are not finished until the second special (or episode 94) ends. Season and character charts are on <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: season episode counts (25 / 12 / 22 / 28) and finale formats checked against published episode guides and the official Japanese distribution numbering (specials re-edited as episodes 88–94), 5 Dec 2026. Checked on 5 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="fate-watch-order-honest-three-routes",
 title="Fate Watch Order: The Honest Three-Route Answer",
 desc="Fate has three routes, not three seasons: Unlimited Blade Works (26 episodes), the Heaven's Feel films, and Fate/Zero (25). The order to watch them, and what to skip.",
 cats=["watch-orders"], franchise="Fate",
 lede="Every Fate guide argues because the question itself is broken: there is no single Fate storyline to put in order. There are three routes through the same war, one prequel, and a shelf of separate worlds. Here is the honest map.",
 body="""
<h2>Why Fate confuses everyone: routes, not seasons</h2>
<p><em>Fate/stay night</em> began as a visual novel with three routes — three branching versions of the same Fifth Holy Grail War in Fuyuki, sharing an opening and then diverging completely. The <strong>Fate route</strong> centres on Saber, <strong>Unlimited Blade Works</strong> on Rin Tohsaka and Archer, and <strong>Heaven's Feel</strong> on Sakura Matou and the war's hidden truth. Each route was adapted separately, by different productions, years apart. So the anime are not seasons 1, 2 and 3 of one story; they are three tellings that assume you will watch more than one, with each revealing things the others hold back. Once you accept that, the famous watch-order war mostly dissolves: the only real decision is which telling to start with, and where the prequel goes.</p>
<h2>The Wire desk order (recommended for a first watch)</h2>
<p><strong>1. Fate/stay night: Unlimited Blade Works (TV, 2014–15) — 26 episodes, numbered 0 to 25.</strong> Start here. Ufotable's series opens with a double-length Episode 0 prologue from Rin's point of view — do not skip it; some catalogues list it separately and viewers lose it. UBW teaches the war's rules from zero, keeps the franchise's central mysteries intact, and is the most accessible production of the three routes.</p>
<p><strong>2. Fate/stay night: Heaven's Feel I–III (films, 2017–2020).</strong> The third route, as three films in order: <em>presage flower</em>, <em>lost butterfly</em>, <em>spring song</em>. Heaven's Feel is the darkest route and the one that explains what the Grail actually is — which is precisely why it goes second: the films assume you already understand the war's mechanics and several of its players, and they spend no time re-teaching them.</p>
<p><strong>3. Fate/Zero (TV, 2011–12) — 25 episodes.</strong> The prequel, covering the Fourth Holy Grail War ten years earlier. It is superb — and it is a trap as a starting point, because it was written for an audience that already knew stay night's secrets, and it states several of them outright, including material Heaven's Feel treats as its biggest reveals. Watched third, every scene gains tragic irony instead of stealing a twist. Then, optionally:</p>
<p><strong>4. Fate/stay night (TV, 2006) — 24 episodes.</strong> Studio DEEN's series is still the only anime adaptation of the Fate route itself, though it borrows elements from the other routes. It is older, uneven, and entirely optional — completionists and Saber-first viewers should watch it; everyone else has the route's essentials from the other tellings' shared opening.</p>
<h2>The other two orders, honestly assessed</h2>
<p><strong>Release order</strong> — 2006 series → <em>Fate/Zero</em> → UBW TV → Heaven's Feel films — is how long-time fans experienced it, and it works, with two costs: you start with the weakest production, and Zero spoils stay night before the better adaptations can set their mysteries up. <strong>Chronological order</strong> — Zero first, then any route — is the one order the Wire desk advises against for a first watch, for the spoiler reason above; it is a fine rewatch structure. Anyone telling you one of these is the single "correct" order is selling certainty the franchise does not contain. What is not debatable: UBW's Episode 0 comes first within UBW, the Heaven's Feel films go I → II → III, and Zero spoils stay night whenever you watch it before the routes.</p>
<h2>What to skip entirely</h2>
<p>The 2010 <em>Unlimited Blade Works</em> film compresses the same route as the 26-episode TV series into a single movie — skip it; the TV version supersedes it. The <em>TV Reproduction</em> specials are recaps of the 2006 series. Recap specials attached to other entries (including Apocrypha's) are skippable by definition. None of these are needed by any route.</p>
<h2>The separate worlds: watch in any order, or not at all</h2>
<p>Everything beyond the Fuyuki core is a parallel world with its own rules, requiring nothing before it: <strong>Fate/Apocrypha</strong> (25 episodes, 2017) stages a fourteen-Servant war in Romania in a timeline where the Grail was stolen decades earlier. <strong>Lord El-Melloi II's Case Files</strong> (13 episodes, 2019) follows a grown Waver Velvet from Zero solving mage mysteries — the one spin-off that rewards having seen Zero first. <strong>Fate/strange Fake</strong> opens with the <em>Whispers of Dawn</em> special (2023) and continues in a 13-episode TV series (2026), a corrupted copycat Grail War in America. The <em>Grand Order</em> anime (the <em>First Order</em> special, the Camelot films, the Babylonia series at 21 episodes and the Solomon film) adapts the mobile game's story as its own continuity. Pick whichever of these sounds good after the core; none of them unlocks or spoils the others.</p>
<h2>Watching legally in South Asia</h2>
<p>The Fate catalogue is split across services by title and territory more than most franchises: the Ufotable core (UBW, Heaven's Feel, Zero) and the spin-offs sit on different platforms in different countries, with Crunchyroll and Netflix between them carrying much of the franchise in Pakistan and India. Search each title in the app in your country rather than assuming one subscription covers the route above. For airing charts of new Fate entries as they land, see <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: route structure and episode counts (UBW TV 26 episodes numbered 0–25; Fate/Zero 25; 2006 series 24; Apocrypha 25; El-Melloi II 13; strange Fake 13) checked against AniList-format episode listings and published watch-order guides, 5 Dec 2026. Watch-order recommendations are editorial judgement, labelled as such. Checked on 5 Dec 2026.</p>
"""))


POSTS.append(dict(
 slug="release-order-vs-chronological-order",
 title="Release Order vs Chronological Order — Which to Watch First",
 desc="First watch: release order, almost always. Why prequels spoil, when chronological order wins, where movies fit, and which filler to skip, with per-series guides.",
 cats=["watch-orders"], franchise="Watch-Order Basics", checked="12 Dec 2026", checked_iso="2026-12-12",
 lede="Release order or chronological order? For a first watch the answer is release order almost every time — here is why, and the rare cases where chronological wins.",
 body="""
<p><strong>Answer in 10 seconds:</strong> for a first watch, choose <strong>release order</strong> almost every time. It is the order the creators intended, it protects every reveal and plot twist, and prequels assume you already know the characters. Chronological order is a rewatch pleasure — it rearranges the story into timeline order once spoilers no longer matter. The exceptions are few, and this guide names them.</p>
<h2>Why does release order protect you?</h2>
<p>A prequel is written for an audience that already knows how things end. Its drama comes from dramatic irony — watching a character walk toward a fate you have seen. Watch it first and two things break: the prequel spoils the original's reveals, and its own emotional beats land flat because you have no attachment yet. Animation quality also jumps around in chronological order, which quietly ruins older episodes you would have loved in sequence.</p>
<h2>When is chronological order actually better?</h2>
<p>Three cases. <strong>Rewatches:</strong> timeline order reveals connections you missed. <strong>Series designed as puzzles</strong> where the studio itself recommends a non-release route — rare, and our per-series guides say so when it applies. <strong>Recaps and side stories</strong> that slot cleanly between seasons without spoiling anything; those are placement questions, not order questions, and each guide here marks exactly where movies fit.</p>
<h2>What order should I watch Fate in?</h2>
<p>Fate is the classic trap: three routes, a prequel series, and strong opinions everywhere. The short answer is start with one complete route and do not interleave. Our <a href="/posts/fate-watch-order-honest-three-routes/">Fate watch order guide</a> gives the honest three routes for beginners, completionists and the impatient.</p>
<h2>Where do the movies fit in a watch order?</h2>
<p>It depends whether the film is canon, a recap, or an alternate retelling — and the answer differs per series. <a href="/posts/demon-slayer-mugen-train-film-or-tv/">Demon Slayer: Mugen Train film or TV</a> and <a href="/posts/jujutsu-kaisen-watch-order-jjk-0/">Jujutsu Kaisen and JJK 0</a> show both patterns: a film that is simply the next chapter, and a prequel film best watched after season one despite coming first in the timeline.</p>
<h2>Which filler episodes can I skip?</h2>
<p>Filler is a separate question from order: episodes that do not advance the source story. Skipping is safe in most long series and our guides list the ranges — start with <a href="/posts/one-piece-watch-order-filler-skip/">One Piece filler skip</a>, <a href="/posts/naruto-shippuden-boruto-complete-order/">Naruto, Shippuden and Boruto complete order</a> and <a href="/posts/bleach-thousand-year-blood-war-order/">Bleach into Thousand-Year Blood War</a>. If you want none of it, <a href="/posts/anime-with-zero-filler-finished-series/">finished series with zero filler</a> is the list.</p>
<h2>Where can I watch legally?</h2>
<p>Official sources vary by country; <a href="/posts/where-to-watch-anime-legally-pakistan/">where to watch anime legally in Pakistan</a> covers the free official options for our home audience, and the same principles — licensed services and official YouTube channels — apply everywhere.</p>
<p>✓ Free &nbsp;·&nbsp; ✓ No sign-up &nbsp;·&nbsp; ✓ Spoiler-safe routes</p>
<p><a href="/category/watch-orders/">All watch orders</a> · <a href="/category/filler-guides/">Filler guides</a> · <a href="/">Anime Watch-Order Wire home</a></p>
"""))

POSTS.append(dict(
 slug="monogatari-watch-order-beginner-route",
 title="Monogatari Watch Order: The Beginner Route That Works",
 desc="Monogatari in order for beginners: Bakemonogatari (all 15 episodes), the Kizumonogatari films, then release order — plus why chronological order spoils a first watch.",
 cats=["watch-orders"], franchise="Monogatari", checked="15 Dec 2026", checked_iso="2026-12-15",
 lede="Monogatari looks like a word salad of one-word titles released out of story order. The beginner route is simple: Bakemonogatari first, the Kizumonogatari films second, then everything else in release order.",
 body="""
<h2>Answer in 10 seconds</h2>
<p><strong>Start with <em>Bakemonogatari</em> (15 episodes — not 12), then watch the three <em>Kizumonogatari</em> films, then continue in release order:</strong> <em>Nisemonogatari</em> → <em>Nekomonogatari (Black)</em> → <em>Monogatari Series Second Season</em> → <em>Hanamonogatari</em> → <em>Tsukimonogatari</em> → <em>Owarimonogatari</em> → <em>Koyomimonogatari</em> → <em>Owarimonogatari Season 2</em> → <em>Zoku Owarimonogatari</em> → <em>Off &amp; Monster Season</em>. Do not start in chronological (story-timeline) order: the series withholds its origin story on purpose, and watching it first flattens reveals the early episodes are built around. This is the same release-versus-chronology principle as our <a href="/posts/release-order-vs-chronological-order/">release order vs chronological order guide</a>, applied to the franchise that tests it hardest.</p>
<div class="route-picker">
<h2>Pick your Monogatari route</h2>
<label for="mono-route">I want…</label>
<select id="mono-route">
<option value="beginner">The beginner route (recommended first watch)</option>
<option value="shortest">The shortest honest route</option>
<option value="release">Pure release order, exactly as it aired</option>
<option value="taster">Just a taster before committing</option>
</select>
<p id="mono-out" aria-live="polite"></p>
<button type="button" id="mono-copy">Copy my route</button>
<p class="muted">Your pick is saved on this device only. Free · no sign-up · spoiler-safe routes.</p>
</div>
<script>
(function(){var R={beginner:"Bakemonogatari (15) → Kizumonogatari films I–III (or Koyomi Vamp) → Nisemonogatari (11) → Nekomonogatari (Black) (4) → Second Season → Hanamonogatari (5) → Tsukimonogatari (4) → Owarimonogatari (13) → Koyomimonogatari (12 shorts) → Owarimonogatari S2 (7) → Zoku Owarimonogatari (6) → Off & Monster Season.",shortest:"Bakemonogatari (15) → Kizumonogatari: Koyomi Vamp (one 144-minute recut instead of three films) → Nisemonogatari → Nekomonogatari (Black) → Second Season → Tsukimonogatari → Owarimonogatari → Koyomimonogatari → Owarimonogatari S2 → Zoku Owarimonogatari. Save Hanamonogatari and Off & Monster Season for later; skip recap episodes.",release:"Bakemonogatari (15) → Nisemonogatari (11) → Nekomonogatari (Black) (4) → Second Season → Hanamonogatari (5) → Tsukimonogatari (4) → Owarimonogatari (13) → Kizumonogatari films I–III → Koyomimonogatari (12 shorts) → Owarimonogatari S2 (7) → Zoku Owarimonogatari (6) → Off & Monster Season.",taster:"Bakemonogatari only (15 episodes, about 6 hours). If the dialogue-driven style has not clicked by episode 5, Monogatari is probably not for you — and that is a fine answer."};
var s=document.getElementById('mono-route'),o=document.getElementById('mono-out');
function show(){o.textContent=R[s.value];try{localStorage.setItem('awo-mono-route',s.value);}catch(e){}}
try{var v=localStorage.getItem('awo-mono-route');if(v&&R[v])s.value=v;}catch(e){}
s.addEventListener('change',show);show();
document.getElementById('mono-copy').addEventListener('click',function(){if(navigator.clipboard)navigator.clipboard.writeText('Monogatari watch order: '+R[s.value]);this.textContent='Copied';});})();
</script>
<h2>Why Bakemonogatari first, even though it is not first in the timeline</h2>
<p><em>Bakemonogatari</em> (2009–2010) opens with Koyomi Araragi already half-vampire, helping classmates with supernatural "oddities", and it only hints at the spring break that made him that way. That mystery is deliberate: the origin story, <em>Kizumonogatari</em>, was written as the second book but animated as films in 2016–2017, years later. Every serious guide the Wire desk checked lands in one of two camps — pure release order, or the beginner route above that moves <em>Kizumonogatari</em> up to second place (its novel position). Both agree on the two things that matter: <em>Bakemonogatari</em> first, and never chronological order on a first watch. One practical warning: episodes 13–15 of <em>Bakemonogatari</em> originally streamed online rather than airing on TV, so some catalogues list only 12 episodes. If your service shows 12, you are missing the end of the Tsubasa Cat arc — find a listing with all 15.</p>
<h2>Where the Kizumonogatari films fit</h2>
<p>The trilogy — <em>Tekketsu</em>, <em>Nekketsu</em> and <em>Reiketsu</em> (2016–2017, roughly 64 + 69 + 83 minutes) — tells the spring-break origin: how Araragi met the vampire Kiss-shot and what it cost him. In release order it sits after <em>Owarimonogatari</em>; in the beginner route it goes straight after <em>Bakemonogatari</em>, which is where the novels put it and where its payoffs land hardest. The 2024 film <em>Kizumonogatari: Koyomi Vamp</em> re-edits the trilogy into a single 144-minute movie — an honest shortcut that loses some breathing room but no plot. Pick the trilogy if you have the evening, <em>Koyomi Vamp</em> if you do not; do not watch both back to back.</p>
<h2>The full route, entry by entry</h2>
<p><strong>1. Bakemonogatari (15 episodes).</strong> Five oddity arcs; the introduction to Araragi, Hitagi Senjougahara and the series' rapid-fire dialogue style. <strong>2. Kizumonogatari films I–III</strong> (or <em>Koyomi Vamp</em>). The origin. <strong>3. Nisemonogatari (11).</strong> Araragi's sisters, and the introduction of con-man Kaiki Deishuu. <strong>4. Nekomonogatari (Black) (4).</strong> A Golden Week flashback about Tsubasa Hanekawa. <strong>5. Monogatari Series Second Season.</strong> Five arcs that widen the cast — listings vary between 23 and 26 episodes depending on whether recap episodes and <em>Hanamonogatari</em> are folded in, so navigate by arc name, not episode count. <strong>6. Hanamonogatari (5)</strong> and <strong>7. Tsukimonogatari (4)</strong> — shorter entries that aired as specials. <strong>8. Owarimonogatari (13).</strong> The mystery of Ougi and the Sodachi arc. <strong>9. Koyomimonogatari (12 short episodes).</strong> One brief story per month of Araragi's final school year; the last two set up the finale, so do not skip this one. <strong>10. Owarimonogatari Season 2 (7)</strong> and <strong>11. Zoku Owarimonogatari (6)</strong> close the main school-era story. <strong>12. Off &amp; Monster Season (from 2024)</strong> continues with side stories and college-era material — watch it last, and expect new entries to keep appearing.</p>
<h2>Release vs beginner vs chronological, honestly</h2>
<div class="table-scroll"><table class="binge-table">
<thead><tr><th>Route</th><th>What changes</th><th>Wire desk verdict</th></tr></thead>
<tbody>
<tr><td><strong>Beginner (novel-hybrid)</strong></td><td>Kizumonogatari moved to second place</td><td>Recommended first watch — origin lands while Bake is fresh</td></tr>
<tr><td><strong>Pure release order</strong></td><td>Kizumonogatari after Owarimonogatari, as aired</td><td>Also fine — how long-time fans experienced it; origin withheld for years</td></tr>
<tr><td><strong>Chronological order</strong></td><td>Story timeline from Kizumonogatari onwards</td><td>Rewatch only — spoils reveals the early arcs are built around</td></tr>
</tbody></table></div>
<p>One honest content note before you start: Monogatari is dialogue-heavy, visually experimental, and contains fanservice that not every viewer will be comfortable with. It is a talk-first series, not an action series. If that is not your taste, our <a href="/posts/anime-with-zero-filler-finished-series/">zero-filler finished series list</a> has tighter options, and <a href="/posts/fate-watch-order-honest-three-routes/">the Fate three-route guide</a> covers the other franchise famous for confusing orders.</p>
<h2>Watching legally</h2>
<p>Monogatari's catalogue is split by entry and territory — Crunchyroll carries much of it in many regions, while the films have historically sat on rental or separate services. Search each title inside the apps available in your country rather than assuming one subscription covers the whole route, and confirm <em>Bakemonogatari</em> shows 15 episodes before you start. For season charts, see our sister site <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>; for where-to-watch basics in Pakistan, see <a href="/posts/where-to-watch-anime-legally-pakistan/">where to watch anime legally in Pakistan</a>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"What order should I watch Monogatari in as a beginner?","acceptedAnswer":{"@type":"Answer","text":"Bakemonogatari (all 15 episodes) first, then the three Kizumonogatari films, then release order: Nisemonogatari, Nekomonogatari (Black), Second Season, Hanamonogatari, Tsukimonogatari, Owarimonogatari, Koyomimonogatari, Owarimonogatari Season 2, Zoku Owarimonogatari, and Off & Monster Season."}},{"@type":"Question","name":"Should I watch Monogatari in chronological order?","acceptedAnswer":{"@type":"Answer","text":"Not on a first watch. The series withholds its origin story on purpose; chronological order spoils reveals the early arcs are built around. It is a rewatch structure."}},{"@type":"Question","name":"Does Bakemonogatari have 12 or 15 episodes?","acceptedAnswer":{"@type":"Answer","text":"15. Episodes 13-15 originally streamed online instead of airing on TV, so some catalogues list only 12 and cut off the end of the Tsubasa Cat arc."}}]}</script>
<p class="src">Sources: episode counts and release sequence cross-checked against published Monogatari watch-order guides (primetimeanime, animebrief, hoshika, animeexplore), 15 Dec 2026. Second Season counts vary by listing (23–26) depending on recaps; navigate by arc name. Route recommendation is editorial judgement, labelled as such. Checked on 15 Dec 2026.</p>
"""))

POSTS.append(dict(
 slug="dragon-ball-watch-order-kai-gt-super",
 title="Dragon Ball Watch Order: Z or Kai, and Can You Skip GT?",
 desc="Dragon Ball in order: original (153), Z (291) or Kai, Super (131), Broly and Super Hero — whether you need the original first, and why GT is safe to skip.",
 cats=["watch-orders", "filler-guides"], franchise="Dragon Ball", checked="15 Dec 2026", checked_iso="2026-12-15",
 lede="Eight series and films stacked across four decades, one of them a dead end. The honest Dragon Ball route: original, then Kai (or Z), then Super and its films — GT optional, always.",
 body="""
<h2>Answer in 10 seconds</h2>
<p><strong>Watch <em>Dragon Ball</em> (153 episodes) → <em>Dragon Ball Z Kai</em> (the filler-trimmed recut of Z) → <em>Dragon Ball Super</em> (131 episodes) → the films <em>Super: Broly</em> and <em>Super: Super Hero</em>.</strong> <em>Dragon Ball Daima</em> (20 episodes) slots in after the Buu saga or at the end. <em>Dragon Ball GT</em> (64 episodes) is a non-canon alternate continuation — safe to skip, watch later only if you are curious. And yes, start with the original series if you can: you <em>can</em> start at Z, but you will meet an adult Goku whose childhood, friendships and rivals were earned in the 153 episodes before it.</p>
<div class="route-picker">
<h2>Pick your Dragon Ball route</h2>
<label for="db-route">I want…</label>
<select id="db-route">
<option value="recommended">The recommended route (Kai, modern pace)</option>
<option value="original">The original broadcast experience (Z, not Kai)</option>
<option value="fastest">Fastest honest route to Super</option>
<option value="complete">Everything, including GT and Daima</option>
</select>
<p id="db-out" aria-live="polite"></p>
<button type="button" id="db-copy">Copy my route</button>
<p class="muted">Your pick is saved on this device only. Free · no sign-up · spoiler-safe routes.</p>
</div>
<script>
(function(){var R={recommended:"Dragon Ball (153) → Dragon Ball Z Kai incl. The Final Chapters → Dragon Ball Super (131) → Super: Broly → Super: Super Hero. Daima (20) after Kai or at the end. Skip GT.",original:"Dragon Ball (153) → Dragon Ball Z (291, skip the Garlic Jr. saga if pacing drags) → Dragon Ball Super (131) → Super: Broly → Super: Super Hero. Daima optional; GT optional alternate ending.",fastest:"Dragon Ball Z Kai incl. The Final Chapters → Dragon Ball Super (131) → Super: Broly → Super: Super Hero. You skip Goku's childhood — survivable, but the original 153 are adventure, not homework.",complete:"Dragon Ball (153) → Z Kai (or Z) → Daima (20) → Battle of Gods + Resurrection 'F' films (optional, retold in Super) → Super (131) → Broly → Super Hero → GT (64) last, as an alternate timeline."};
var s=document.getElementById('db-route'),o=document.getElementById('db-out');
function show(){o.textContent=R[s.value];try{localStorage.setItem('awo-db-route',s.value);}catch(e){}}
try{var v=localStorage.getItem('awo-db-route');if(v&&R[v])s.value=v;}catch(e){}
s.addEventListener('change',show);show();
document.getElementById('db-copy').addEventListener('click',function(){if(navigator.clipboard)navigator.clipboard.writeText('Dragon Ball watch order: '+R[s.value]);this.textContent='Copied';});})();
</script>
<h2>Do you need to watch Dragon Ball before Z?</h2>
<p>Strictly, no — Z reintroduces everyone quickly, and millions of viewers started there. Practically, yes. The original <em>Dragon Ball</em> (1986–1989, 153 episodes) is Goku's childhood: meeting Bulma, the first Dragon Ball hunt, the martial-arts tournaments, and the friendships Z assumes you already care about. It is an adventure-comedy that gradually becomes a fighting series, and the shift into Z's alien wars lands much harder when you have seen the years before it. The one jump the Wire desk advises against is straight into <em>Super</em>: it assumes you know how every Z saga ended. If 1980s pacing defeats you, starting at Kai is survivable — starting at Super is not.</p>
<h2>Z or Kai: choose one, not both</h2>
<div class="table-scroll"><table class="binge-table">
<thead><tr><th></th><th>Dragon Ball Z (1989–1996)</th><th>Dragon Ball Z Kai (2009–2015)</th></tr></thead>
<tbody>
<tr><td><strong>Length</strong></td><td>291 episodes</td><td>About 159–167 episodes depending on the cut (Japanese vs international episode splits differ)</td></tr>
<tr><td><strong>Filler</strong></td><td>Full anime-original arcs, e.g. Garlic Jr.</td><td>Almost none — a recut that follows the manga closely</td></tr>
<tr><td><strong>Pacing</strong></td><td>Original broadcast pacing, long power-up stretches</td><td>Modern, tighter; same story beats</td></tr>
<tr><td><strong>Pick it if</strong></td><td>You want the version a generation grew up with, extra material included</td><td>It is your first watch and you want the story at a modern pace</td></tr>
</tbody></table></div>
<p>Kai is not a sequel to Z — it is the same Saiyan-to-Buu story re-edited, including <em>The Final Chapters</em> for the Buu saga. Watching both back to back means watching the same sagas twice. First watch: Kai. Nostalgia watch: Z, with permission to skip the Garlic Jr. saga and the slowest Snake Way stretches.</p>
<h2>Where Super, Daima, GT and the films fit</h2>
<p><strong>Dragon Ball Super (2015–2018, 131 episodes)</strong> continues after Z/Kai. Its opening arcs re-tell the films <em>Battle of Gods</em> (2013) and <em>Resurrection 'F'</em> (2015), so those two films are optional — watch them instead of Super's first arcs if you prefer, not as well as. After Super's Tournament of Power, the canon films continue the story: <strong><em>Super: Broly</em></strong>, then <strong><em>Super: Super Hero</em></strong>. <strong>Dragon Ball Daima (2024–2025, 20 episodes)</strong> is a side-quest set right after Buu's defeat, before Super's gods enter the picture — watch it after Z/Kai or save it for the end; either placement works. <strong>Dragon Ball GT (1996–1997, 64 episodes)</strong> was an anime-original sequel made without the manga's later direction, and Super's timeline does not fold it in: treat it as an alternate ending, watch last if at all, and never let it block the main route. The older Z-era films are side stories in the same way as the <a href="/posts/naruto-shippuden-boruto-complete-order/">Naruto films</a> — enjoyable, never required.</p>
<h2>Watching legally in South Asia</h2>
<p>Dragon Ball's catalogue is split by series and country — Crunchyroll carries much of the franchise in Pakistan and India, and Netflix carries portions in several regional catalogues, with Kai and the original series not always on the same service. Check which Z-era version your service actually lists before subscribing, since "Dragon Ball Z" and "Dragon Ball Z Kai" are separate listings. For the general legal picture, see <a href="/posts/where-to-watch-anime-legally-pakistan/">where to watch anime legally in Pakistan</a>, and for another franchise where the order question is really a routes question, see <a href="/posts/fate-watch-order-honest-three-routes/">the Fate guide</a>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Do I need to watch Dragon Ball before Z?","acceptedAnswer":{"@type":"Answer","text":"Strictly no, practically yes. Z reintroduces everyone, but the original 153 episodes earn the friendships and rivalries Z assumes. Starting at Kai is survivable; starting at Super is not."}},{"@type":"Question","name":"Should I watch Dragon Ball Z or Kai?","acceptedAnswer":{"@type":"Answer","text":"Choose one. Kai is a filler-trimmed recut of the same story (about 159-167 episodes depending on cut, vs Z's 291). First watch: Kai. Nostalgia watch: Z."}},{"@type":"Question","name":"Can I skip Dragon Ball GT?","acceptedAnswer":{"@type":"Answer","text":"Yes. GT (64 episodes) is a non-canon alternate continuation that Super's timeline does not include. Watch it last, only if curious."}}]}</script>
<p class="src">Sources: series lengths and placement cross-checked against published Dragon Ball watch-order guides (animeinorder, comicbookco, aniphoria, animebound), 15 Dec 2026. Kai episode totals vary by cut (159–167); the range is stated rather than a single false-precise figure. Route recommendation is editorial judgement, labelled as such. Checked on 15 Dec 2026.</p>
"""))

POST_BY_SLUG = {p["slug"]: p for p in POSTS}
FRANCHISES = ["One Piece", "Naruto", "Bleach", "Demon Slayer", "Jujutsu Kaisen", "Attack on Titan", "Fate", "Monogatari", "Dragon Ball"]

# Binge maths — every figure below is stated in this site's own verified posts.
# (franchise, total episodes, pure-filler episodes, note)
BINGE = [
    ("One Piece (TV, ongoing)", 1180, 94, "Total is 1,180+ and still airing; keeping the G-8 filler arc adds 11 episodes back."),
    ("Naruto", 220, 90, ""),
    ("Naruto Shippuden", 500, 203, ""),
    ("Boruto: Naruto Next Generations", 293, 28, "Pure filler only — most anime-original Boruto episodes are classed anime canon; see the Naruto post for the 71% debate."),
    ("Bleach (original series)", 366, 163, ""),
    ("Bleach: Thousand-Year Blood War", 50, 0, ""),
    ("Demon Slayer (TV arcs)", 63, 0, "Seasons 1–4 TV arcs; the Infinity Castle films are extra."),
    ("Attack on Titan", 89, 0, "87 episodes + 2 long finale specials counted as one instalment each; the specials run 60–85 minutes, so real time runs a little over the estimate."),
    ("Jujutsu Kaisen (TV)", 59, 0, "Plus the JJK 0 film (about 105 minutes)."),
    ("Fullmetal Alchemist: Brotherhood", 64, 0, ""),
]
EP_MINUTES = 24  # standard episode slot used for every estimate on this page

FAQS = [
    ("How many episodes of One Piece are filler?",
     "About 94 pure-filler episodes out of more than 1,180 aired — roughly 8 percent, per the Anime Filler List classification. Skipping all of them saves about 38 hours; the famous exception is the G-8 arc (episodes 196–206), which most viewers keep."),
    ("How many episodes is Attack on Titan — 89 or 94?",
     "Both counts describe the same series. There are 87 regular episodes plus two feature-length Final Chapters specials: count the specials as one instalment each and you get 89. Streaming services that cut the specials into episode-length pieces number them 88–94, giving 94. Watch one version of the finale, not both."),
    ("Where does the Jujutsu Kaisen 0 movie fit?",
     "After season 1 (24 episodes) and before season 2 (23 episodes) — its release position. It is a prequel about Yuta Okkotsu, and season 2 and the Culling Game season assume you know him."),
    ("Is The Last: Naruto the Movie required viewing?",
     "Yes — it is the one canon film in the Naruto franchise. Watch it after Shippuden episode 479 and before the wedding episodes that close the series; it bridges the finale and Boruto. The other Naruto films are side stories."),
    ("Does Bleach: Thousand-Year Blood War have filler?",
     "No. Thousand-Year Blood War runs 50 episodes across four parts (2022–2026) with no reported filler. The original Bleach series is the opposite: 163 of its 366 episodes are filler, mostly in four big arcs."),
    ("Mugen Train: should I watch the film or the TV version?",
     "Pick one — they tell the same arc. The TV version (season 2, episodes 1–7) adds one entirely original episode about Rengoku; the 117-minute film flows better in a single sitting. Watching both back-to-back means watching the same story twice."),
    ("Where can I watch anime legally in Pakistan?",
     "Crunchyroll (deepest catalogue and simulcasts), Netflix (mainstream shelf and films), Amazon Prime Video (a smaller selection), and free official YouTube channels — Muse Asia and Ani-One Asia stream full licensed episodes with subtitles. Availability is per country and per title, so check inside the app."),
    ("What order should I watch Monogatari in?",
     "Bakemonogatari first — all 15 episodes, not the 12 some catalogues list — then the three Kizumonogatari films, then release order through Nisemonogatari, Second Season and the rest. Chronological order is a rewatch structure; on a first watch it spoils reveals the early arcs are built around."),
    ("Do I need to watch Dragon Ball before Z, and can I skip GT?",
     "You can start at Z, but the original 153 episodes earn everything Z assumes, so start there if you can. Take Z as Kai for a modern pace. GT is a non-canon alternate continuation — safe to skip, watch last only if curious."),
    ("Is there a complete legal Hindi dub of One Piece, Naruto or Bleach?",
     "No. Hindi dubs exist legally for a selection of popular titles on Netflix and Crunchyroll, but no legal service offers a complete Hindi dub of any of those three long franchises. Any site promising one is unlicensed."),
]

def faq_schema():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def binge_rows():
    rows = ""
    for name, total, filler, note in BINGE:
        story = total - filler
        pct = round(100.0 * filler / total) if total else 0
        hours = story * EP_MINUTES / 60.0
        saved = filler * EP_MINUTES / 60.0
        rows += (f'<tr><td><strong>{name}</strong></td><td>{total:,}</td><td>{filler}</td>'
                 f'<td>{pct}%</td><td>{story:,}</td><td>{hours:.1f} h</td><td>{saved:.1f} h</td></tr>\n')
        if note:
            rows += f'<tr class="binge-note"><td colspan="7">{note}</td></tr>\n'
    return rows

def binge_options():
    return "".join(
        f'<option value="{total - filler}">{name} — {total - filler:,} story episodes</option>'
        for name, total, filler, note in BINGE)

# ---------------------------------------------------------------- templates
def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")

# --- 11 Dec 2026 review: SEO titles (<=60) + description range guard ---
SEO_TITLES_11DEC = {'/': 'Anime Watch-Order Wire — Orders & Filler Lists', '/posts/anime-with-zero-filler-finished-series/': 'Anime With Zero Filler: Finished Series List', '/posts/attack-on-titan-89-vs-94-episodes-final-chapters/': 'Attack on Titan: 89 or 94 Episodes?', '/posts/bleach-thousand-year-blood-war-order/': 'Bleach + Thousand-Year Blood War: Full Order', '/posts/demon-slayer-mugen-train-film-or-tv/': 'Demon Slayer Mugen Train: Film or TV First?', '/posts/fate-watch-order-honest-three-routes/': 'Fate Watch Order: The Honest Three Routes', '/posts/jujutsu-kaisen-watch-order-jjk-0/': 'Jujutsu Kaisen Watch Order: Where JJK 0 Fits', '/posts/naruto-shippuden-boruto-complete-order/': 'Naruto to Boruto: Complete Watch Order', '/posts/one-piece-watch-order-filler-skip/': 'One Piece Watch Order + Filler to Skip', '/posts/where-to-watch-anime-legally-pakistan/': 'Where to Watch Anime Legally in Pakistan'}
SEO_DESCS_11DEC = {}
SEO_PAD_11DEC = ' Episode counts and filler lists checked honestly, with no pirate links, ever.'
def _seo_fix_11dec(title, desc, path):
    title = SEO_TITLES_11DEC.get(path, title)
    desc = SEO_DESCS_11DEC.get(path, desc)
    desc = desc.strip()
    if desc.endswith("..."):  # pre-truncated excerpt: drop partial last word, pad loop completes it
        desc = desc[:-3].rsplit(" ", 1)[0].rstrip(" ,;:\u2014-") + "."
    desc = desc.replace("...", ".")
    _dangle = {"a","an","the","and","or","to","of","for","with","from","in","on","at","by","is","was","are","were","be","it","its","your","you"}
    while desc.rstrip(".").rsplit(" ",1)[-1].lower() in _dangle or desc.rstrip(".").endswith(("’s","'s")):
        desc = desc.rstrip(".").rsplit(" ",1)[0].rstrip(" ,;:\u2014-") + "."
    if len(desc) > 160:
        cut = desc[:158]
        desc = cut[:cut.rfind(" ")].rstrip(" ,;:") + "."
    desc = desc.rstrip(".") + "."
    for _extra in (SEO_PAD_11DEC, " Checked and dated on the page.",
                   " Sources are linked on the page.", " Updated by the Wire desk.",
                   " Dated and sourced.", " Dated."):
        if len(desc) >= 140:
            break
        if len(desc) + len(_extra) <= 160:  # never truncate a pad mid-sentence
            desc = desc + _extra
    return title, desc

# --- 11 Dec 2026 SEO/query pass: BreadcrumbList schema (matches visible Home crumb) ---
def _crumb_schema(path, title):
    if path == "/":
        return ""
    name = title.split(" | ")[0].split(" \u2014 ")[0].strip()
    if path.startswith("/category/"):
        slug = path.strip("/").split("/")[-1]
        name = {"uae": "UAE"}.get(slug, slug.replace("-", " ").title())
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def _brand_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": "Anime Watch Order",
            "url": BASE + "/", "publisher": {"@type": "Organization", "name": "Anime Watch Order",
            "logo": {"@type": "ImageObject", "url": BASE + "/logo.png"}}}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def head(title, desc, path, extra="", noindex=False):
    title, desc = _seo_fix_11dec(title, desc, path)
    if path == "/saved/": noindex = True  # personal list, no search value
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-VVH6C7BLEX"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-VVH6C7BLEX');
</script>
{canon}
<meta property="og:site_name" content="Anime Watch Order">
<meta property="og:type" content="{'article' if path.startswith('/posts/') else 'website'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Anime Watch-Order Wire">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
{_crumb_schema(path, title) if not noindex else ""}{_brand_schema()}{extra}</head>
"""

def header(current=""):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>{SITE}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""

RELATED_SITES = [
    ("AniMint", "https://animint.pages.dev", "Anime charts, seasons, watch orders and recommendations"),
    ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies and anime to watch and read about"),
    ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free public-domain audiobooks with chapter players"),
]

def related_sites():
    cards = "".join(
        f'<a class="related-card" href="{u}"><span class="related-name">{n}</span>'
        f'<span class="related-desc">{d}</span></a>' for n, u, d in RELATED_SITES)
    return f"""<section class="related-sites wrap">
  <h2>Related sites</h2>
  <div class="related-grid">{cards}</div>
</section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (WebMint hub list, 5 Dec 2026).
# The site itself is excluded from its own directory (matched on BASE).
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test & courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA & ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport & age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines & overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity & settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse & dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools & converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay & policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker & voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon & animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor & ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert & clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter & text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools & word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age & date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies & anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons & manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders & filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel & name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory_section():
    groups = ""
    for cluster, sites in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> \u2014 {d}</li>'
            for n, u, d in sites if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{cluster}</h3><ul class="dir-list">{items}</ul></div>'
    return f"""<section class="fleet-directory wrap" id="all-our-websites">
  <h2>All our websites</h2>
  <p class="dir-intro">One small fleet of free sites \u2014 study, travel, creator and everyday tools, plus games and legal entertainment. Every site is free to use.</p>
  <div class="dir-grid">{groups}</div>
</section>
"""


CLOSING_BAND = """<section class="closing-band"><div class="wrap">
  <p class="eyebrow on-deep">Anime Watch-Order Wire</p>
  <h2>Start any long anime tonight \u2014 in the right order, filler skipped.</h2>
  <p>Watch orders, filler lists and legal where-to-watch for the franchises that run to hundreds of episodes, written for viewers in Pakistan, India and the UAE, with Hindi-dub status stated honestly and legal streaming links only.</p>
  <a class="closing-cta" href="/category/watch-orders/">Browse the watch orders</a>
  <p class="fine">The Wire covers the franchises it has published guides for, not every anime. Streaming availability changes by country and month \u2014 always confirm in the app for your country.</p>
</div></section>
"""

def footer():
    return '<div class="ad-slot" data-slot="page-bottom"></div>\n' + related_sites() + CLOSING_BAND + f"""
<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>{SITE}</strong> — watch orders, filler lists and legal where-to-watch for long anime franchises, written by the Wire desk with a South-Asian viewer lens. Legal streaming links only: we never link to pirate sites, stream episodes, or use copied artwork.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/category/watch-orders/">Watch Orders</a> · <a href="/category/filler-guides/">Filler Guides</a> · <a href="/category/where-to-watch/">Where to Watch</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
    <p class="foot-note">Episode and filler facts checked on {CHECKED} against Anime Filler List and publisher sources. Streaming availability changes by country and month — always confirm in the app for your country. Sister sites: <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> · <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/saved.js" defer></script>
</body>
</html>
"""

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog", "name": SITE,
            "description": "Watch orders, filler lists and legal where-to-watch for long anime franchises, with a South-Asian viewer lens.",
            "url": BASE + "/", "inLanguage": "en",
            "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE,
            "description": "Watch orders, filler lists and legal where-to-watch for long anime franchises, with a South-Asian viewer lens.",
            "url": BASE + "/", "inLanguage": "en",
            "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p, path):
    data = {"@context": "https://schema.org", "@type": "Article",
            "headline": p["title"], "description": p["desc"], "url": BASE + path, "image": BASE + "/og-image.png",
            "datePublished": p.get("checked_iso", CHECKED_ISO), "dateModified": p.get("checked_iso", CHECKED_ISO), "inLanguage": "en",
            "author": {"@type": "Organization", "name": "The Wire desk"},
            "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"},
            "isPartOf": {"@type": "Blog", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def cat_chips(p):
    return " ".join(f'<a class="chip" href="/category/{c}/">{CATEGORIES[c][0]}</a>' for c in p["cats"])

def save_button(p, extra_class=""):
    cat = CATEGORIES[p["cats"][0]][0]
    return (f'<button type="button" class="save-btn{extra_class}" data-save '
            f'data-slug="{p["slug"]}" data-title="{esc(p["title"])}" '
            f'data-url="/posts/{p["slug"]}/" data-category="{esc(cat)}" '
            f'aria-pressed="false">Save</button>')

def post_card(p):
    return (f'<div class="post-card">'
            f'<a class="post-card-main" href="/posts/{p["slug"]}/">'
            f'<span class="post-franchise">{p["franchise"]}</span>'
            f'<span class="post-title">{p["title"]}</span>'
            f'<span class="post-lede">{p["lede"]}</span>'
            f'<span class="post-meta">Checked {p.get("checked", CHECKED)} · The Wire desk</span></a>'
            f'{save_button(p)}</div>')

IN_CONTENT_AD = '<div class="ad-slot in-content-slot" data-slot="in-content"></div>'

def cards_with_ad(posts):
    """Post cards joined, with the in-content ad slot after the first 3 cards."""
    cards = [post_card(p) for p in posts]
    if len(cards) > 3:
        cards.insert(3, IN_CONTENT_AD)
    return "".join(cards)

def inject_in_content(body):
    """Insert the in-content ad slot after roughly the 2nd content block
    (i.e. just before the 3rd <h2> section); fall back to before the sources line."""
    parts = body.split("<h2")
    if len(parts) > 3:
        return "<h2".join(parts[:3]) + IN_CONTENT_AD + "<h2" + "<h2".join(parts[3:])
    return body.replace('<p class="src">', IN_CONTENT_AD + '<p class="src">', 1)

# ---------------------------------------------------------------- pages
def page_home():
    title = "Anime Watch-Order Wire — Watch Orders, Filler Lists & Legal Where to Watch"
    desc = "The correct watch order for One Piece, Naruto, Bleach and Demon Slayer, honest filler skip lists, and legal streaming in Pakistan, India and the UAE."
    cards = cards_with_ad(POSTS)
    strip = "".join(
        f'<a class="franchise-chip" href="/posts/{next(p["slug"] for p in POSTS if p["franchise"] == f)}/">{f}</a>'
        for f in FRANCHISES)
    body = f"""{header("/")}
<main>
<section class="hero">
  <div class="wrap">
    <h1>Start any long anime tonight — <span class="hl">in the right order, filler skipped.</span></h1>
    <p class="lede">Watch orders and filler lists for franchises with hundreds of episodes. Hindi-dub status stated honestly, legal streaming links only. Checked 5 Dec 2026.</p>
    <p class="hero-free">{len(POSTS)} watch-order guides, free to read</p>
    <p class="hero-note">The Wire covers the franchises it has published guides for, not every anime.</p>
    <ol class="order-strip"><li>Pick your franchise</li><li>Follow the order</li><li>Skip the filler</li></ol>
    <div class="search-box">
      <label for="site-search">Search the Wire</label>
      <input type="search" id="site-search" placeholder="Try: One Piece filler, Mugen Train, Pakistan…" autocomplete="off">
      <div id="search-results" aria-live="polite"></div>
    </div>
  </div>
</section>
<section class="wrap">
  <p class="eyebrow">Franchises</p>
  <h2>Franchise index</h2>
  <div class="franchise-strip">{strip}</div>
</section>
<section class="wrap">
  <p class="eyebrow">Latest guides</p>
  <h2>Latest from the Wire desk</h2>
  <div class="post-grid">{cards}</div>
</section>
<section class="band-tint"><div class="wrap">
  <p class="eyebrow">Binge maths</p>
  <h2>Binge maths: how long will it actually take?</h2>
  <p>Every number below comes from the verified posts on this site — episode totals and Anime Filler List pure-filler counts, priced at a standard {EP_MINUTES}-minute episode slot. Skipping pure filler is the single biggest time-saver in long anime: the Naruto franchise alone hands back about 128 hours.</p>
  <div class="table-scroll"><table class="binge-table">
    <thead><tr><th>Franchise</th><th>Episodes</th><th>Filler</th><th>Filler %</th><th>Story episodes</th><th>Time (story only)</th><th>Saved by skipping</th></tr></thead>
    <tbody>{binge_rows()}</tbody>
  </table></div>
  <div class="binge-calc">
    <h3>Plan your binge</h3>
    <label for="binge-pick">Franchise</label>
    <select id="binge-pick">{binge_options()}</select>
    <label for="binge-rate">Episodes per day</label>
    <input type="number" id="binge-rate" value="5" min="1" max="40">
    <p id="binge-out" aria-live="polite"></p>
  </div>
</div></section>
<section class="wrap">
  <p class="eyebrow">Common questions</p>
  <h2>Questions the Wire desk gets asked</h2>
  <div class="faq-list">{"".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)}</div>
</section>
<section class="wrap">
  <p class="eyebrow">Categories</p>
  <h2>Browse by desk</h2>
  <div class="post-grid">{"".join(f'<a class="post-card" href="/category/{s}/"><span class="post-franchise">Category</span><span class="post-title">{n}</span><span class="post-lede">{d}</span></a>' for s, (n, d) in CATEGORIES.items())}</div>
  <p class="muted">Following a season as it airs? <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> carries the charts and countdowns. Looking for classics you can watch free and legally? <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a> hosts them.</p>
</section>
</main>
{directory_section()}
{footer()}"""
    extra = blog_schema() + faq_schema() + '<script src="/assets/js/search.js" defer></script>\n<script src="/assets/js/binge.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_post(p):
    path = f'/posts/{p["slug"]}/'
    related = "".join(post_card(o) for o in POSTS if o["slug"] != p["slug"] and set(o["cats"]) & set(p["cats"]))[:4000]
    _pool = [o for o in POSTS if o["slug"] != p["slug"] and set(o["cats"]) & set(p["cats"])]
    _i = [o["slug"] for o in POSTS].index(p["slug"])
    others = (_pool[_i % len(_pool):] + _pool)[:3] if _pool else []
    if not others:
        others = [o for o in POSTS if o["slug"] != p["slug"]][:3]
    related = "".join(post_card(o) for o in others)
    body = f"""{header("")}
<main>
<article class="wrap article">
  <p class="crumb"><a href="/">Home</a> / {cat_chips(p)}</p>
  <h1>{p["title"]}</h1>
  <p class="lede">{p["lede"]}</p>
  <p class="byline">By the Wire desk · Checked on {p.get("checked", CHECKED)} · Franchise: {p["franchise"]}</p>
  {save_button(p, " save-btn-article")}
  {inject_in_content(p["body"].strip())}
  <aside class="source-box"><h2>Sources</h2><p>Episode and filler facts checked on {CHECKED} against <a href="https://www.animefillerlist.com/" target="_blank" rel="noopener">Anime Filler List</a> and publisher episode listings. Streaming availability changes by country and month — confirm inside the app for your country before you subscribe.</p></aside>
</article>
{'' if p["slug"] == "release-order-vs-chronological-order" else '<section class="wrap"><p><a href="/posts/release-order-vs-chronological-order/">Release order vs chronological order — the general rule behind this guide</a></p></section>'}
<section class="wrap">
  <h2>More from the Wire desk</h2>
  <div class="post-grid">{related}</div>
</section>
</main>
{footer()}"""
    return head(f'{p["title"]} | {SITE}', p["desc"], path, article_schema(p, path)) + body

def page_category(slug):
    name, desc = CATEGORIES[slug]
    path = f"/category/{slug}/"
    posts = [p for p in POSTS if slug in p["cats"]]
    cards = cards_with_ad(posts)
    title = f"{name} — {SITE}"
    body = f"""{header(path)}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / {name}</p>
  <h1>{name}</h1>
  <p class="lede">{desc}</p>
</section>
<section class="wrap">
  <div class="post-grid">{cards}</div>
</section>
</main>
{footer()}"""
    return head(title, desc, path, blog_schema()) + body

def page_saved():
    title = f"Saved Articles — {SITE}"
    desc = "Articles you saved on this device, kept in your browser only — no account, nothing sent anywhere."
    body = f"""{header("/saved/")}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Saved</p>
  <h1>Saved articles</h1>
  <p class="lede">Your saved guides live only in this browser, on this device — no account and nothing is sent anywhere. Tap Save on any post to add it here.</p>
</section>
<section class="wrap">
  <div id="saved-list" class="post-grid" aria-live="polite"></div>
  <noscript><p class="muted">Saved articles need JavaScript, because they are stored in your browser.</p></noscript>
</section>
</main>
{footer()}"""
    return head(title, desc, "/saved/", blog_schema()) + body

def page_about():
    title = f"About — {SITE}"
    desc = "What Anime Watch-Order Wire is: an original, legal-only blog by the Wire desk covering watch orders, filler guides and legal streaming for South-Asian viewers."
    body = f"""{header("/about/")}
<main>
<section class="wrap page-head"><h1>About the Wire</h1></section>
<section class="wrap">
  <p>Anime Watch-Order Wire is a blog about one problem: the longest, best anime franchises are also the hardest to start. A thousand episodes, films that may or may not matter, filler arcs hiding inside the main story, and — for viewers in Pakistan, India and the UAE — a legal streaming map that never matches the American one most guides assume.</p>
  <p>The Wire desk writes the answers properly: the correct order with films placed, filler lists checked against Anime Filler List classifications, and where-to-watch guidance written for South-Asian catalogues, including an honest account of Hindi-dub availability. When a number is disputed — and filler numbers often are — we say so and explain what each side is counting, rather than printing the loudest figure.</p>
  <h2>Our copyright line</h2>
  <p>This site publishes original text only. We do not stream or embed episodes, we do not use copied anime artwork (the design is colour and type, deliberately), we do not copy episode summaries from wikis, and we link only to legal streaming services and official channels. If a service is unlicensed, it does not appear here as a recommendation, whatever it offers.</p>
  <h2>Sister sites</h2>
  <p><a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> tracks airing anime with charts and countdowns. <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a> hosts legal classic films and anime you can watch free.</p>
</section>
</main>
{footer()}"""
    return head(title, desc, "/about/", blog_schema()) + body

def page_privacy():
    title = f"Privacy — {SITE}"
    desc = "Anime Watch-Order Wire collects no personal data: no accounts, no comments, and the search runs in your browser over a static index."
    body = f"""{header("/privacy/")}
<main>
<section class="wrap page-head"><h1>Privacy</h1></section>
<section class="wrap">
  <h2>The short version</h2>
  <p>This is a static blog. There are no accounts, no comments, no newsletters and no forms. The search box runs entirely in your browser against a small static index of post titles and summaries — what you type is never sent anywhere or stored. Articles you save with the Save button are stored only in your own browser (localStorage) on your device, so the Saved page can list them; they are never sent to us or anyone else, and clearing your browser data removes them.</p>
  <h2>What we do not collect</h2>
  <ul class="notes"><li>No names, email addresses or accounts.</li><li>No watch history — the site does not track which episodes you have seen.</li><li>No data is sold, because no data is held.</li></ul>
  <h2>Advertising</h2>
  <p>This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
  <h2>External links</h2>
  <p>Links to streaming services and sister sites take you to those services, whose own privacy policies apply from that point.</p>
</section>
</main>
{footer()}"""
    return head(title, desc, "/privacy/") + body

def page_404():
    title = f"Page not found — {SITE}"
    desc = "That page does not exist. Start again from the Anime Watch-Order Wire home page."
    body = f"""{header("")}
<main>
<section class="wrap page-head">
  <h1>That episode does not exist</h1>
  <p class="lede">The page you asked for is filler in the worst sense — it was never part of the story. Go back to the <a href="/">home page</a>, or browse <a href="/category/watch-orders/">watch orders</a>, <a href="/category/filler-guides/">filler guides</a> and <a href="/category/where-to-watch/">where to watch</a>.</p>
</section>
</main>
{footer()}"""
    return head(title, desc, "/404.html", noindex=True) + body

CSS = """/* Anime Watch-Order Wire — hard deep violet-indigo #4527A0 on pure white. System fonts only. No images. */
:root{--accent:#4527A0;--ink:#14101f;--muted:#5a5470;--line:#e4e0f0;--soft:#ECE8F7}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.65}
.wrap{max-width:1020px;margin:0 auto;padding:0 20px}
a{color:var(--ink);text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:2px}
a:hover{text-decoration-color:var(--ink)}
h1{font-size:2.25rem;line-height:1.15;margin:.2em 0 .4em;font-weight:800;letter-spacing:-.02em}
h2{font-size:1.4rem;margin:1.5em 0 .45em;font-weight:800;letter-spacing:-.01em}
p{margin:.55em 0}.lede{font-size:1.12rem;max-width:800px}.muted{color:var(--muted);font-size:.92rem}.src{color:var(--muted);font-size:.88rem;border-top:1px solid var(--line);padding-top:10px;margin-top:22px}
.site-header{border-bottom:3px solid var(--accent);background:#fff;position:sticky;top:0;z-index:20}
.header-in{display:flex;align-items:center;gap:20px;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:9px;font-weight:800;font-size:1.15rem;text-decoration:none}
.logo-mark{display:inline-flex;background:var(--accent);border-radius:7px;padding:5px}
.main-nav{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}
.main-nav a{text-decoration:none;padding:7px 11px;border-radius:7px;font-weight:600;font-size:.93rem}
.main-nav a:hover{background:var(--soft)}.main-nav a[aria-current="page"]{background:var(--accent);color:#fff}
.hero{background:var(--accent);color:#fff;padding:48px 0 42px}
.hero h1{color:#fff;font-size:2.6rem}.hero .hl{background:#fff;color:var(--accent);padding:0 8px;border-radius:4px}
.hero .lede{color:#EDE9FA}.hero-kicker{font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:.8rem;color:#D9D2F2;margin:0}
.search-box{margin-top:22px;max-width:640px}.search-box label{font-weight:700;display:block;margin-bottom:6px}
.search-box input{width:100%;padding:13px 14px;border-radius:9px;border:2px solid #fff;font-size:1rem;font-family:inherit}
#search-results{margin-top:10px}
#search-results a{display:block;background:#fff;color:var(--ink);border-radius:8px;padding:10px 13px;margin-top:7px;text-decoration:none;font-weight:600}
#search-results a span{display:block;font-weight:400;font-size:.88rem;color:var(--muted)}
#search-results .no-hit{background:#fff;color:var(--ink);border-radius:8px;padding:10px 13px;margin-top:7px}
.franchise-strip{display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 8px}
.franchise-chip{background:var(--accent);color:#fff;text-decoration:none;font-weight:800;padding:12px 20px;border-radius:9px;font-size:1.05rem}
.franchise-chip:hover{background:var(--ink)}
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(290px,100%),1fr));gap:16px;margin:14px 0 30px}
.post-card{display:flex;flex-direction:column;gap:7px;border:2px solid var(--line);border-top:6px solid var(--accent);border-radius:11px;padding:18px;text-decoration:none}
.post-card:hover{border-color:var(--accent)}
.post-franchise{font-size:.76rem;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--accent)}
.post-title{font-size:1.18rem;font-weight:800;line-height:1.3}
.post-lede{color:var(--muted);font-size:.94rem}.post-meta{font-size:.8rem;color:var(--muted);margin-top:auto}
.page-head{padding-top:32px}.crumb{color:var(--muted);font-size:.92rem}.crumb a{color:var(--muted)}
.chip{display:inline-block;background:var(--soft);color:var(--accent);font-weight:700;font-size:.8rem;padding:3px 10px;border-radius:20px;text-decoration:none;margin-right:4px}
.byline{color:var(--muted);font-size:.9rem;border-bottom:1px solid var(--line);padding-bottom:12px}
.article{max-width:780px}.article strong{color:var(--ink)}
.notes li{margin:.35em 0}
.table-scroll{overflow-x:auto;max-width:100%;margin:12px 0}
.binge-table{border-collapse:collapse;width:100%;min-width:640px;font-size:.93rem}
.binge-table th{background:var(--accent);color:#fff;text-align:left;padding:9px 11px}
.binge-table td{border-bottom:1px solid var(--line);padding:8px 11px}
.binge-table tr.binge-note td{color:var(--muted);font-size:.85rem;border-bottom:1px solid var(--line);padding-top:0}
.binge-calc{border:2px solid var(--accent);border-radius:11px;padding:18px;margin:16px 0 8px;max-width:640px}
.binge-calc h3{margin:.1em 0 .5em;font-size:1.15rem}
.binge-calc label{font-weight:700;display:block;margin-top:10px}
.binge-calc select,.binge-calc input{width:100%;padding:10px 12px;border:2px solid var(--line);border-radius:8px;font-size:1rem;font-family:inherit;margin-top:4px}
.binge-calc select:focus,.binge-calc input:focus{border-color:var(--accent);outline:none}
#binge-out{font-weight:700;margin-top:14px}
.faq-list{margin:10px 0 26px}
.faq{border:2px solid var(--line);border-radius:11px;padding:12px 16px;margin-bottom:10px}
.faq summary{font-weight:800;cursor:pointer}
.faq p{color:var(--muted)}
.related-sites{margin-top:44px}
.related-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(250px,100%),1fr));gap:14px;margin:14px 0 4px}
.related-card{display:flex;flex-direction:column;gap:5px;border:2px solid var(--line);border-top:6px solid var(--accent);border-radius:11px;padding:15px 17px;text-decoration:none;background:#fff}
.related-card:hover{border-color:var(--accent)}
.related-name{font-weight:800;font-size:1.05rem;color:var(--accent)}
.related-desc{color:#333;font-size:.92rem}
.fleet-directory{margin-top:44px}
.dir-intro{color:var(--muted,#555);font-size:.92rem}
.dir-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(230px,100%),1fr));gap:4px 24px}
.dir-group h3{font-size:.95rem;color:var(--accent);margin:14px 0 4px}
.dir-list{list-style:none;margin:0;padding:0}
.dir-list li{font-size:.9rem;margin:.32em 0;color:var(--muted,#555)}
.dir-list a{font-weight:700;color:var(--accent);text-decoration:none}
.dir-list a:hover{text-decoration:underline}
.site-footer{border-top:3px solid var(--accent);margin-top:44px;padding:26px 0 34px;background:#fff}
.foot-links a{font-weight:600}.foot-note{color:var(--muted);font-size:.88rem}
@media(max-width:640px){h1{font-size:1.8rem}.hero h1{font-size:2.05rem}.header-in{gap:10px}.main-nav{margin-left:0}}

.hero-free{font-weight:800;font-size:1.05rem;color:#fff;margin-top:16px}
.hero-note{color:#D9D2F2;font-size:.92rem;margin-top:2px}
.post-card-main{display:flex;flex-direction:column;gap:7px;text-decoration:none;flex:1}
.save-btn{align-self:flex-start;margin-top:12px;background:#fff;color:var(--accent);border:2px solid var(--accent);border-radius:8px;padding:7px 16px;font:inherit;font-weight:700;font-size:.9rem;cursor:pointer}
.save-btn:hover{background:var(--soft)}
.save-btn.is-saved{background:var(--accent);color:#fff}
.save-btn-article{margin:4px 0 10px}
.saved-empty{grid-column:1/-1;border:2px dashed var(--line);border-radius:11px;padding:22px;color:var(--muted);font-size:1rem}
.post-grid .ad-slot.in-content-slot{grid-column:1/-1;margin:6px auto}
.article .ad-slot.in-content-slot{margin:26px auto}
.ad-slot{margin:22px auto;text-align:center}
.ad-label{display:none;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}
/* Mobile overflow guard (11 Dec): third-party ad content (native widget) can inject wider than the viewport (416px at 390) — contain it inside the slot with inner scroll; ad code/keys untouched, desktop unchanged. */
@media (max-width:760px){.ad-slot{max-width:100%;overflow-x:auto;overflow-y:hidden}.ad-slot iframe,.ad-slot img{max-width:100%}}

/* === Design Elevation (kit) — #4527A0 as field; identity hex unchanged === */
:root{--brand:#4527A0;--brand-deep:#22104F;--brand-ink:#311B72;--tint-1:color-mix(in srgb,var(--brand) 7%,#fff);--tint-2:color-mix(in srgb,var(--brand) 14%,#fff);--line-c:color-mix(in srgb,var(--brand) 18%,#fff);--sh-1:0 1px 2px rgba(34,16,79,.06),0 10px 30px -12px rgba(34,16,79,.18);--sh-2:0 2px 4px rgba(34,16,79,.08),0 24px 48px -16px rgba(34,16,79,.28);--r-s:10px;--r-m:14px;--r-l:20px;--r-pill:999px}
body{font-family:'Source Sans 3',system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;font-size:16.5px}
.wrap{max-width:1180px;padding:0 24px}
h1{font-size:clamp(2rem,4vw,2.6rem);letter-spacing:-.025em;line-height:1.08}
h2{font-size:clamp(1.7rem,3.2vw,2.4rem);letter-spacing:-.02em;line-height:1.15}
.lede{font-size:1.2rem;line-height:1.55}
.eyebrow{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.14em;color:var(--brand-ink);margin:0 0 10px}
.eyebrow.on-deep{color:#D9D2F2}
section.wrap{padding-top:clamp(40px,6vw,64px)}
.band-tint{background:var(--tint-1);padding:clamp(56px,9vw,88px) 0;margin-top:clamp(40px,6vw,64px)}
.band-tint .wrap{padding-top:0}
.hero{background:linear-gradient(168deg,#311B72,var(--brand-deep) 62%,#150830);padding:clamp(56px,8vw,88px) 0 clamp(48px,6vw,64px)}
.hero h1{font-size:clamp(2.5rem,5.2vw,3.9rem);line-height:1.05}
.hero-kicker{font-size:12px;letter-spacing:.14em;color:#D9D2F2}
.hero .search-box input{border:none;box-shadow:var(--sh-2)}
.franchise-chip{border-radius:var(--r-pill);box-shadow:var(--sh-1);transition:all .18s}
.franchise-chip:hover{transform:translateY(-1px)}
.post-card{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:24px;background:#fff;box-shadow:var(--sh-1)}
.post-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.related-card{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:20px;box-shadow:var(--sh-1)}
.related-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.faq{border:1px solid var(--line-c);border-radius:var(--r-m);box-shadow:var(--sh-1)}
.binge-calc{border:1px solid var(--line-c);border-radius:var(--r-l);box-shadow:var(--sh-1);padding:24px}
.save-btn{border-radius:var(--r-pill);padding:8px 16px;transition:all .18s}
.save-btn:hover{transform:translateY(-1px)}
.page-head{padding-top:0}
.page-head-band{background:var(--tint-1);padding:clamp(36px,5vw,52px) 0 8px}
.closing-band{background:linear-gradient(168deg,#311B72,var(--brand-deep) 65%,#150830);color:#fff;padding:clamp(56px,9vw,88px) 0;margin-top:56px}
.closing-band h2{color:#fff;margin:.1em 0 .35em}
.closing-band p{color:#E7E2F7;max-width:760px}
.closing-band .fine{color:#D9D2F2;font-size:.9rem}
.closing-cta{display:inline-block;background:#fff;color:var(--brand-deep);font-weight:700;text-decoration:none;padding:13px 26px;border-radius:var(--r-pill);box-shadow:var(--sh-1);margin-top:10px}
.closing-cta:hover{transform:translateY(-1px)}
.site-footer{border-top:none;margin-top:0}

/* === Pass 2 refinement (8 Dec) — focus/selection/motion, anchor offset, card motion === */
::selection{background:var(--tint-2);color:var(--brand-ink)}
:focus-visible{outline:3px solid var(--brand-ink);outline-offset:2px;border-radius:4px}
.hero :focus-visible,.closing-band :focus-visible{outline-color:#fff}
.binge-calc select:focus-visible,.binge-calc input:focus-visible{outline:3px solid var(--brand-ink);outline-offset:1px}
button,input,select,textarea{font:inherit}
html{scroll-padding-top:84px}
h1,h2{text-wrap:balance}
.post-card,.related-card{transition:box-shadow .18s ease,border-color .18s ease,transform .18s ease}
.post-card:hover,.related-card:hover{transform:translateY(-1px)}
.binge-table,.post-card .meta{font-variant-numeric:tabular-nums}
@media (max-width:640px){html{scroll-padding-top:132px}.binge-table th,.binge-table td{padding:7px 9px;font-size:.88rem}.binge-calc{padding:20px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.post-card:hover,.related-card:hover,.save-btn:hover,.franchise-chip:hover,.closing-cta:hover{transform:none}}
.source-box{border:2px solid var(--line);border-left:6px solid var(--accent);border-radius:12px;padding:16px 20px;margin:28px 0;background:#fff}.source-box h2{margin:.1em 0 .4em;font-size:1.15rem}

/* DESIGN REBUILD 16DEC — Anime Watch-Order Wire: episode-strip identity.
   Light canvas, violet masthead, numbered order steps (real structure). */
.site-header{border-bottom:4px solid var(--accent)}
.hero{background:#fff;color:var(--ink);padding:36px 0 40px}
.hero-kicker{display:none}
.hero h1{color:var(--ink);font-size:clamp(2.2rem,4.4vw,3.2rem);line-height:1.24;max-width:19ch}
.hero h1 .hl{background:var(--accent);color:#fff;padding:.02em .16em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hero .lede{color:#333;max-width:58ch;font-size:1.08rem}
.hero-free{font-weight:800;color:var(--accent)}
.hero-note{color:#555}
.hero input[type=search]{border:2px solid var(--ink);border-radius:10px}
.order-strip{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0 4px;padding:0;list-style:none;counter-reset:step}
.order-strip li{counter-increment:step;display:flex;align-items:center;gap:10px;font-weight:700;border:2px solid var(--line);border-radius:999px;padding:8px 18px 8px 8px;background:#fff}
.order-strip li::before{content:counter(step);background:var(--accent);color:#fff;font-weight:800;width:30px;height:30px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center}
.eyebrow{display:none}
.franchise-chip{border-radius:999px}
"""

JS_SEARCH = """(function(){
var input=document.getElementById('site-search'),box=document.getElementById('search-results');
if(!input||!box)return;var index=null;
fetch('/search-index.json').then(function(r){return r.json();}).then(function(d){index=d;}).catch(function(){});
input.addEventListener('input',function(){
 var q=input.value.trim().toLowerCase();box.innerHTML='';if(!q||!index)return;
 var hits=index.filter(function(p){return (p.title+' '+p.desc+' '+p.franchise+' '+p.categories.join(' ')).toLowerCase().indexOf(q)>-1;}).slice(0,6);
 if(!hits.length){box.innerHTML='<div class="no-hit">No posts match that yet — try a franchise name.</div>';return;}
 hits.forEach(function(p){var a=document.createElement('a');a.href=p.url;a.innerHTML=p.title;var s=document.createElement('span');s.textContent=p.franchise+' · Checked '+p.checked;a.appendChild(s);box.appendChild(a);});
});
})();
"""

JS_BINGE = """(function(){
var pick=document.getElementById('binge-pick'),rate=document.getElementById('binge-rate'),out=document.getElementById('binge-out');
if(!pick||!rate||!out)return;
function render(){
 var story=parseInt(pick.value,10)||0;var per=parseInt(rate.value,10)||0;
 if(!story||per<1){out.textContent='';return;}
 var hours=(story*24/60).toFixed(1);var days=Math.ceil(story/per);
 var weeks=(days/7).toFixed(1);
 out.textContent=story.toLocaleString()+' story episodes \\u2248 '+hours+' hours of viewing. At '+per+' episodes a day, you finish in about '+days+' days ('+weeks+' weeks).';
}
pick.addEventListener('change',render);rate.addEventListener('input',render);render();
})();
"""

JS_SAVED = """(function(){
var KEY='awow-saved-v1';
function load(){try{var v=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(v)?v:[];}catch(e){return[];}}
function store(list){try{localStorage.setItem(KEY,JSON.stringify(list));}catch(e){}}
function isSaved(list,slug){return list.some(function(x){return x.slug===slug;});}
function paint(btn,list){
 var on=isSaved(list,btn.getAttribute('data-slug'));
 btn.classList.toggle('is-saved',on);
 btn.setAttribute('aria-pressed',on?'true':'false');
 btn.textContent=on?'Saved \\u2713':'Save';
}
function paintAll(){var list=load();document.querySelectorAll('[data-save]').forEach(function(b){paint(b,list);});}
function toggle(btn){
 var slug=btn.getAttribute('data-slug');var list=load();
 if(isSaved(list,slug)){list=list.filter(function(x){return x.slug!==slug;});}
 else{list.push({slug:slug,title:btn.getAttribute('data-title')||slug,url:btn.getAttribute('data-url')||('/posts/'+slug+'/'),category:btn.getAttribute('data-category')||''});}
 store(list);paintAll();renderSaved();
}
function renderSaved(){
 var box=document.getElementById('saved-list');if(!box)return;
 var list=load();box.innerHTML='';
 if(!list.length){
  var p=document.createElement('p');p.className='saved-empty';
  p.textContent="You haven't saved anything yet \\u2014 tap Save on any post";
  box.appendChild(p);return;
 }
 list.forEach(function(item){
  var card=document.createElement('div');card.className='post-card';
  var a=document.createElement('a');a.className='post-card-main';a.href=item.url;
  var cat=document.createElement('span');cat.className='post-franchise';cat.textContent=item.category||'Guide';
  var t=document.createElement('span');t.className='post-title';t.textContent=item.title;
  a.appendChild(cat);a.appendChild(t);card.appendChild(a);
  var btn=document.createElement('button');btn.type='button';btn.className='save-btn is-saved';
  btn.setAttribute('data-save','');btn.setAttribute('data-slug',item.slug);
  btn.setAttribute('data-title',item.title);btn.setAttribute('data-url',item.url);
  btn.setAttribute('data-category',item.category||'');btn.setAttribute('aria-pressed','true');
  btn.textContent='Saved \\u2713';card.appendChild(btn);
  box.appendChild(card);
 });
}
document.addEventListener('click',function(e){
 var btn=e.target.closest?e.target.closest('[data-save]'):null;
 if(btn){e.preventDefault();toggle(btn);}
});
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',function(){paintAll();renderSaved();});}
else{paintAll();renderSaved();}
})();
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#4527A0"/><path d="M16 20 L16 44 L33 32 Z" fill="#fff"/><rect x="39" y="21" width="12" height="7" rx="3.5" fill="#fff"/><rect x="39" y="36" width="12" height="7" rx="3.5" fill="#fff"/></svg>\n'

MANIFEST = json.dumps({
    "name": SITE, "short_name": "Watch-Order Wire", "start_url": "/",
    "display": "standalone", "background_color": "#ffffff", "theme_color": ACCENT,
    "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]},
    indent=1) + "\n"

# ---------------------------------------------------------------- main
# --- Ads fix 16 Dec 2026 (batch B): placement postprocessor, applied
# to every generated page so rebuilds keep Native near result/FAQ,
# leaderboard below hero, 300x250 at end. See assets/js/ads.js.
def fix_ads_html(html, site):
    import re as _re
    # cache-bust loader + stylesheet so the fix reaches returning visitors
    html = _re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16', html)
    html = _re.sub(r'style\.css(\?v=[^"\']*)?', 'style.css?v=rounded18', html)
    if 'ad-slot' not in html:
        return html
    NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
    LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
    BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
    if site == 'arrival-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'eta-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'citizenship-atlas':
        BOTTOM = '<div class="ad-slot bottom-slot" data-slot="page-bottom"></div>'

    def slot_div(name):
        m = _re.search(r'<div[^>]*data-slot="' + name + r'"[^>]*></div>', html)
        return m

    def section_start_before(pos):
        """Start of the <section> enclosing position pos, if it opens nearby."""
        s = html.rfind('<section', 0, pos)
        if s >= 0 and pos - s < 400 and '</section>' not in html[s:pos]:
            return s
        return pos

    def insert_at(pos, snippet):
        nonlocal html
        html = html[:pos] + snippet + '\n' + html[pos:]

    # --- DraftMint: Native (tool-bottom) was buried after Other-tools/FAQ.
    # Move it directly below the tool card (before the guide section).
    if site == 'draftmint':
        m = slot_div('tool-bottom')
        g0 = html.find('<section class="guide">')
        if m and 'native-slot' in m.group(0):
            return html  # already moved (idempotent)
        if m:
            div = m.group(0).replace('class="ad-slot"', 'class="ad-slot native-slot"')
            html = html[:m.start()] + html[m.end():]
            g = html.find('<section class="guide">')
            if g < 0:
                g = html.find('<section class="content-sec">')
            if g < 0:  # about/privacy: after the first content card
                c = html.find('<div class="card"')
                if c >= 0:
                    depth, i = 0, c
                    for mm in _re.finditer(r'<div\b|</div>', html[c:]):
                        depth += 1 if mm.group(0) == '<div' else -1
                        if depth == 0:
                            i = c + mm.end(); break
                    g = i
            if g < 0:
                g = m.start()  # keep original spot rather than drop it
            insert_at(g, div)
        # leader stacked directly on the 300: move leader mid-page
        lm = slot_div('leader'); bm = slot_div('page-bottom')
        if lm and bm and abs(lm.start() - bm.start()) < 200:
            div = lm.group(0)
            html = html[:lm.start()] + html[lm.end():]
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Other tools|Questions people ask)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), div)
            else:
                cards = [mm.start() for mm in _re.finditer(r'<div class="card"', html)]
                insert_at(cards[-1] if cards else slot_div('page-bottom').start(), div)
        return html

    # --- Wire sites: leaderboard sat above the hero (before <main>).
    # Move it below the hero / page-head, or below the article title block.
    if site in ('travel-rules-wire', 'anime-watch-order-wire'):
        m = slot_div('page-top')
        if m and m.start() < html.find('<main'):
            div = m.group(0)
            html = html[:m.start()] + html[m.end():]
            hero = _re.search(r'<section[^>]*class="[^"]*(?:hero|page-head)[^"]*"[^>]*>', html)
            if hero:
                depth, end = 0, hero.end()
                for mm in _re.finditer(r'<section\b|</section>', html[hero.start():]):
                    depth += 1 if mm.group(0) == '<section' else -1
                    if depth == 0:
                        end = hero.start() + mm.end(); break
                insert_at(end, div)
            else:
                h2 = html.find('<h2')
                if h2 >= 0:
                    insert_at(h2, div)

    # --- Convert an existing mid-page 300 slot into the Native slot where it
    # already sits next to the result/tool (no extra ad added).
    converted = False
    for mid in ('below-programmes', 'below-checker'):
        m = slot_div(mid)
        if m:
            html = html[:m.start()] + NATIVE + html[m.end():]
            converted = True

    # --- Arrival: results 300 stacked directly on page-bottom 300: drop the
    # duplicate end slot (the 300 stays at the results screen).
    if site == 'arrival-atlas':
        html = _re.sub(r'(<div[^>]*data-slot="results"[^>]*></div>)\s*<div[^>]*data-slot="page-bottom"[^>]*></div>',
                       r'\1', html)

    bottom = slot_div('page-bottom')
    native = slot_div('native')

    # --- Native placement: near result/tool, before FAQ; 300 at page end.
    if not native and not converted:
        if bottom:
            bpos = bottom.start()
            faq = _re.search(r'<h2[^>]*>[^<]*(?:[Qq]uestions|FAQ|Frequently asked)', html)
            if faq and faq.start() < bpos:
                insert_at(section_start_before(faq.start()), NATIVE)
            elif faq and faq.start() > bpos:
                # page-bottom already sits before the FAQ: Native takes that
                # spot, the 300 moves to the end (before related/footer).
                html = html[:bpos] + NATIVE + html[bottom.end():]
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites|Other countries|Other programmes|More by|More from)', html[faq.start():])
                f = html.find('<footer')
                if anchor and (f < 0 or faq.start() + anchor.start() < f):
                    insert_at(section_start_before(faq.start() + anchor.start()), BOTTOM)
                else:
                    insert_at(f if f >= 0 else len(html), BOTTOM)
            else:
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:More from|More by|Related sites|All our websites|Other countries|Other programmes)', html)
                if anchor and anchor.start() < bpos:
                    insert_at(section_start_before(anchor.start()), NATIVE)
                else:
                    # mid-page section boundary if a clean one exists,
                    # else Native takes the bottom spot and the 300 goes
                    # last (before footer, after related/closing bands)
                    secs = [mm.end() for mm in _re.finditer(r'</section>', html) if mm.end() < bpos]
                    h1 = html.find('</h1>')
                    secs = [s for s in secs if s > h1 and bpos * 0.25 < s < bpos * 0.8
                            and 'ad-slot' not in html[s:s + 120]
                            and 'ad-slot' not in html[max(0, s - 200):s]]
                    arts = [mm.end() for mm in _re.finditer(r'</article>', html) if mm.end() < bpos]
                    if secs:
                        insert_at(min(secs, key=lambda s: abs(s - bpos * 0.5)), NATIVE)
                    elif len(arts) >= 6:
                        # list/grid page: Native mid-grid, 300 stays at end
                        insert_at(arts[len(arts) // 2], NATIVE)
                    else:
                        html = html[:bpos] + NATIVE + html[bottom.end():]
                        f = html.find('<footer')
                        insert_at(f if f >= 0 else len(html), BOTTOM)
        else:
            # no end slot at all: Native before related/footer, 300 last
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), NATIVE)
            f = html.find('<footer')
            insert_at(f if f >= 0 else len(html), BOTTOM)

    # --- Leaderboard missing (AniMint inner pages etc.): add below hero,
    # i.e. after the first content section. Existing key, desktop only
    # (CSS hides .leader-slot / page-top on phones, loader viewport-gates).
    if not slot_div('page-top') and site != 'draftmint':
        h1 = html.find('</h1>')
        first_slot = html.find('ad-slot')
        secs = [mm.end() for mm in _re.finditer(r'</section>', html)
                if mm.end() > h1 and (first_slot < 0 or mm.end() < first_slot)]
        spot = None
        for s in secs:
            if 'ad-slot' not in html[s:s + 160]:
                spot = s; break
        if spot is not None:
            insert_at(spot, LEADER)
        else:
            # below the hero intro: before the grid / first heading
            art = html.find('<article', h1 if h1 >= 0 else 0)
            h2 = html.find('<h2', h1 if h1 >= 0 else 0)
            spot = art if art >= 0 else h2
            if spot >= 0:
                insert_at(spot, LEADER)
            elif h1 >= 0:
                insert_at(h1 + len('</h1>'), LEADER)
    return html


def write(path, content):
    if isinstance(content, str) and ('ad-slot' in content or 'ads.js' in content):
        content = fix_ads_html(content, 'anime-watch-order-wire')
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("saved/index.html", page_saved(), "/saved/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    write("assets/css/style.css", CSS + '\n/* HUMAN TYPE ROUNDED 18Dec: Nunito ExtraBold headings/logo, plain body, sentence-case eyebrows */\nbody{font-family:"Source Sans 3",system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}\nh1,h2,h3,h4,.logo,.brand,.site-title,.hero-title{font-family:"Nunito","Source Sans 3",system-ui,sans-serif!important;font-weight:800!important;letter-spacing:-.01em!important;line-height:1.12}\nh1 .hl,h1 .accent,h1 span,h2 .hl,h2 .accent{color:inherit!important;background:none!important;-webkit-text-fill-color:currentColor}\n.eyebrow,.kicker,.overline{text-transform:none!important;letter-spacing:0!important;font-family:"Nunito","Source Sans 3",sans-serif;font-weight:700}\n.btn,button{font-family:"Nunito","Source Sans 3",sans-serif;font-weight:700}\n')
    write("assets/js/search.js", JS_SEARCH)
    write("assets/js/binge.js", JS_BINGE)
    write("assets/js/saved.js", JS_SAVED)
    # favicon.svg / logo.svg / manifest.webmanifest carry the 13 Dec brand
    # artwork; the generator must not overwrite them (fault fixed 15 Dec).
    index = [{"title": p["title"], "desc": p["desc"], "franchise": p["franchise"],
              "categories": [CATEGORIES[c][0] for c in p["cats"]],
              "url": f'/posts/{p["slug"]}/', "checked": CHECKED} for p in POSTS]
    write("search-index.json", json.dumps(index, indent=1))
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-15</lastmod></url>\n' for u in urls if u != "/saved/")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404, {len(POSTS)} posts")

if __name__ == "__main__":
    main()
