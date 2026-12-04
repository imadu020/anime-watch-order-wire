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
CHECKED = "4 Dec 2026"
CHECKED_ISO = "2026-12-04"
INDEXNOW_KEY = "a4b87f93d533f57085a80fa86d766999"
ACCENT = "#4527A0"
SITE = "Anime Watch-Order Wire"

LOGO = ('<svg width="22" height="22" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M14 12 L26 52 L32 30 L38 52 L50 12" stroke="#fff" stroke-width="7" '
        'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

CATEGORIES = {
    "watch-orders": ("Watch Orders", "The correct sequence for long franchises — series, seasons, films and specials placed in story order."),
    "filler-guides": ("Filler Guides", "Which episodes are anime-original, which are mixed, and which filler arcs are honestly worth your time."),
    "where-to-watch": ("Where to Watch", "Legal streaming for South-Asian viewers — availability in Pakistan, India and the UAE, and Hindi-dub status, checked honestly."),
}

NAV = [("/", "Home"), ("/category/watch-orders/", "Watch Orders"),
       ("/category/filler-guides/", "Filler Guides"), ("/category/where-to-watch/", "Where to Watch"),
       ("/about/", "About")]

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
<p>By the Anime Filler List classification, checked by the Wire desk on 4 Dec 2026, One Piece has about 94 pure-filler episodes out of more than 1,180 aired — roughly 8 percent. Some guides quote a figure near 100 because they fold a few mixed or special episodes into the count. Either way, the headline is the opposite of the show's reputation: One Piece is one of the most manga-faithful long-runners ever made. Skipping every pure-filler episode saves you roughly a day and a half of viewing, not months.</p>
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
<p class="src">Sources: Anime Filler List, One Piece episode classification, checked 4 Dec 2026; broadcast total 1,180+ episodes as of late 2026. Filler classifications are community-maintained, not official Toei rulings. Checked on 4 Dec 2026.</p>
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
<p class="src">Sources: Anime Filler List classifications for Naruto, Naruto Shippuden and Boruto, checked 4 Dec 2026. Episode totals: Naruto 220, Shippuden 500, Boruto Part 1 293. Checked on 4 Dec 2026.</p>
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
<p>The sequel adapts the manga's final arc, which the 2004 series stopped short of. Anime Filler List's Thousand-Year Blood War page, checked 4 Dec 2026, records 50 episodes across four parts (2022–2026) with <strong>no reported filler</strong> — every episode is manga canon or anime canon expanding the ending with the original creator's involvement. Watch it straight through, in release order, parts one to four. Because it begins immediately after episode 366's story position, do not start it before finishing the Lost Substitute arc, and expect a sharp jump in production values: this is a modern seasonal production, not a 2004 weekly one.</p>
<h2>Watching legally in South Asia</h2>
<p>Thousand-Year Blood War streams legally on different services by territory — Netflix and Crunchyroll carry Bleach properties in various South-Asian and Gulf catalogues, and the original series' home differs by country, so search both in your region before subscribing. Hindi-dub availability for Bleach is limited and patchy by platform; English subtitles are the reliable route. For season charts while TYBW's final part airs, see <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a>.</p>
<p class="src">Sources: Anime Filler List — Bleach (163 filler of 366) and Bleach: Thousand-Year Blood War (50 episodes, no reported filler), checked 4 Dec 2026. Checked on 4 Dec 2026.</p>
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
<p class="src">Sources: ufotable's season 2 broadcast structure (Mugen Train Arc, 7 episodes, 2021) and the 2020 film's theatrical release; version differences checked against published episode guides, 4 Dec 2026. Checked on 4 Dec 2026.</p>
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
<p class="src">Sources: Crunchyroll regional pricing and catalogue guidance; Netflix Pakistan catalogue; Muse Asia and Ani-One Asia official channel listings — all checked 4 Dec 2026. Prices are deliberately not quoted: they change, and the app in your country is the only reliable figure. Checked on 4 Dec 2026.</p>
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
<p class="src">Sources: series episode counts and adaptation status checked against Anime Filler List classifications and publisher listings, 4 Dec 2026. "Zero filler" follows the Anime Filler List definition: no episodes classified as filler. Checked on 4 Dec 2026.</p>
"""))

POST_BY_SLUG = {p["slug"]: p for p in POSTS}
FRANCHISES = ["One Piece", "Naruto", "Bleach", "Demon Slayer"]

# ---------------------------------------------------------------- templates
def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")

def head(title, desc, path, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/style.css">
{extra}</head>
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
"""

def footer():
    return f"""
<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>{SITE}</strong> — watch orders, filler lists and legal where-to-watch for long anime franchises, written by the Wire desk with a South-Asian viewer lens. Legal streaming links only: we never link to pirate sites, stream episodes, or use copied artwork.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/category/watch-orders/">Watch Orders</a> · <a href="/category/filler-guides/">Filler Guides</a> · <a href="/category/where-to-watch/">Where to Watch</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a></p>
    <p class="foot-note">Episode and filler facts checked on {CHECKED} against Anime Filler List and publisher sources. Streaming availability changes by country and month — always confirm in the app for your country. Sister sites: <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> · <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a></p>
  </div>
</footer>
</body>
</html>
"""

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog", "name": SITE,
            "description": "Watch orders, filler lists and legal where-to-watch for long anime franchises, with a South-Asian viewer lens.",
            "url": BASE + "/", "inLanguage": "en",
            "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p, path):
    data = {"@context": "https://schema.org", "@type": "Article",
            "headline": p["title"], "description": p["desc"], "url": BASE + path,
            "datePublished": CHECKED_ISO, "dateModified": CHECKED_ISO, "inLanguage": "en",
            "author": {"@type": "Organization", "name": "The Wire desk"},
            "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"},
            "isPartOf": {"@type": "Blog", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def cat_chips(p):
    return " ".join(f'<a class="chip" href="/category/{c}/">{CATEGORIES[c][0]}</a>' for c in p["cats"])

def post_card(p):
    return (f'<a class="post-card" href="/posts/{p["slug"]}/">'
            f'<span class="post-franchise">{p["franchise"]}</span>'
            f'<span class="post-title">{p["title"]}</span>'
            f'<span class="post-lede">{p["lede"]}</span>'
            f'<span class="post-meta">Checked {CHECKED} · The Wire desk</span></a>')

# ---------------------------------------------------------------- pages
def page_home():
    title = "Anime Watch-Order Wire — Watch Orders, Filler Lists & Legal Where to Watch"
    desc = "The correct watch order for One Piece, Naruto, Bleach and Demon Slayer, honest filler skip lists, and legal streaming in Pakistan, India and the UAE."
    cards = "".join(post_card(p) for p in POSTS)
    strip = "".join(
        f'<a class="franchise-chip" href="/posts/{next(p["slug"] for p in POSTS if p["franchise"] == f)}/">{f}</a>'
        for f in FRANCHISES)
    body = f"""{header("/")}
<main>
<section class="hero">
  <div class="wrap">
    <p class="hero-kicker">The Wire desk · Checked {CHECKED}</p>
    <h1>Long anime, <span class="hl">in the right order.</span></h1>
    <p class="lede">Watch orders, filler lists and legal where-to-watch for the franchises that run to hundreds of episodes — written for viewers in Pakistan, India and the UAE, with Hindi-dub status stated honestly and legal streaming links only.</p>
    <div class="search-box">
      <label for="site-search">Search the Wire</label>
      <input type="search" id="site-search" placeholder="Try: One Piece filler, Mugen Train, Pakistan…" autocomplete="off">
      <div id="search-results" aria-live="polite"></div>
    </div>
  </div>
</section>
<section class="wrap">
  <h2>Franchise index</h2>
  <div class="franchise-strip">{strip}</div>
</section>
<section class="wrap">
  <h2>Latest from the Wire desk</h2>
  <div class="post-grid">{cards}</div>
</section>
<section class="wrap">
  <h2>Browse by desk</h2>
  <div class="post-grid">{"".join(f'<a class="post-card" href="/category/{s}/"><span class="post-franchise">Category</span><span class="post-title">{n}</span><span class="post-lede">{d}</span></a>' for s, (n, d) in CATEGORIES.items())}</div>
  <p class="muted">Following a season as it airs? <a href="https://animint.pages.dev" target="_blank" rel="noopener">AniMint</a> carries the charts and countdowns. Looking for classics you can watch free and legally? <a href="https://dreamlandhd.pages.dev" target="_blank" rel="noopener">Dreamland</a> hosts them.</p>
</section>
</main>
{footer()}"""
    extra = blog_schema() + '<script src="/assets/js/search.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_post(p):
    path = f'/posts/{p["slug"]}/'
    related = "".join(post_card(o) for o in POSTS if o["slug"] != p["slug"] and set(o["cats"]) & set(p["cats"]))[:4000]
    others = [o for o in POSTS if o["slug"] != p["slug"] and set(o["cats"]) & set(p["cats"])][:3]
    related = "".join(post_card(o) for o in others)
    body = f"""{header("")}
<main>
<article class="wrap article">
  <p class="crumb"><a href="/">Home</a> / {cat_chips(p)}</p>
  <h1>{p["title"]}</h1>
  <p class="lede">{p["lede"]}</p>
  <p class="byline">By the Wire desk · Checked on {CHECKED} · Franchise: {p["franchise"]}</p>
  {p["body"].strip()}
</article>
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
    cards = "".join(post_card(p) for p in posts)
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
  <p>This is a static blog. There are no accounts, no comments, no newsletters and no forms. The search box runs entirely in your browser against a small static index of post titles and summaries — what you type is never sent anywhere or stored.</p>
  <h2>What we do not collect</h2>
  <ul class="notes"><li>No names, email addresses or accounts.</li><li>No watch history — the site does not track which episodes you have seen.</li><li>No data is sold, because no data is held.</li></ul>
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
    return head(title, desc, "/404.html") + body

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
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px;margin:14px 0 30px}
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
.site-footer{border-top:3px solid var(--accent);margin-top:44px;padding:26px 0 34px;background:#fff}
.foot-links a{font-weight:600}.foot-note{color:var(--muted);font-size:.88rem}
@media(max-width:640px){h1{font-size:1.8rem}.hero h1{font-size:2.05rem}.header-in{gap:10px}.main-nav{margin-left:0}}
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

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#4527A0"/><path d="M14 12 L26 52 L32 30 L38 52 L50 12" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>\n'

# ---------------------------------------------------------------- main
def write(path, content):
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
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    write("assets/css/style.css", CSS)
    write("assets/js/search.js", JS_SEARCH)
    write("favicon.svg", FAVICON)
    index = [{"title": p["title"], "desc": p["desc"], "franchise": p["franchise"],
              "categories": [CATEGORIES[c][0] for c in p["cats"]],
              "url": f'/posts/{p["slug"]}/', "checked": CHECKED} for p in POSTS]
    write("search-index.json", json.dumps(index, indent=1))
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{CHECKED_ISO}</lastmod></url>\n' for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404, {len(POSTS)} posts")

if __name__ == "__main__":
    main()
