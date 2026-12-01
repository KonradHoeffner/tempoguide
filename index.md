---
layout: default
title: MTG Legacy UB Tempo Guide
---
<!-- TODO: optimize load times on slow connections -->
<!-- biggest issue is blocking on font load from cdnfonts.com, self host? -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.cdnfonts.com">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond&display=swap" rel="stylesheet">
<link href="https://fonts.cdnfonts.com/css/goudy-mediaeval" rel="stylesheet">
<style>
  body, .markdown-body {
    font-family: 'EB Garamond', serif;
    max-width: 100rem;
    text-align: justify;
    font-size: large;
    margin: 0 auto;
  }
  h1, h2, h3, h4, h5 {
    font-family: 'Goudy Mediaeval', serif;
    font-weight: 700;
    font-size: large;
  }
  mtg-card img {
    max-width: 25%;
    max-height: 25vh;
    display: inline-block;
  }
  img.wtp {
    max-width: 70em;
    max-height: 80vh;
    margin: 0 auto;
    display: block;
  }
</style>

<script>
const mtgIndex = fetch('https://konradhoeffner.github.io/mtgindex/mtgimg.json').then(i=>i.json());

class Cards extends HTMLElement {
    constructor() {super();}

    async connectedCallback() {
        this.innerHTML = this.getAttribute('names').split("|")
            .map(name => `<mtg-card name="${name}"></mtg-card>`)
            .join("");
    }
}

class Card extends HTMLElement {
    constructor() {super();}

    async connectedCallback() {
        const cardName = this.getAttribute('name');
        if (cardName) {
            // scryfall API is easier to use but often fails with many images due to rate limits
            //const encodedCardName = encodeURIComponent(cardName);
            //const imageUrl = `https://api.scryfall.com/cards/named?exact=${encodedCardName}&format=image&version=small`;
            // instead we use my own MTG index with opinionated art
            // first show a placeholder (Kird Ape art crop) so that initial processing doesn't fail
            // when I skipped this step, only one image in a row was shown
            const placeholder = 'https://cards.scryfall.io/art_crop/front/e/b/ebe8845e-df1c-481c-949c-aab84af99a05.jpg?1562939239';
            const img = document.createElement('img');
            img.src = placeholder;
            img.alt = cardName;
            img.title = cardName;
            img.className = "card";
            this.append(img);
            // now we can asynchronously load the real image without causing errors
            const src = (await mtgIndex)[cardName];
            img.src = src;
        }
    }
}

class YoutubeVideo extends HTMLElement {
    constructor() {super();}

    connectedCallback() {
        const id = this.getAttribute('id');
        if (id) {
            const t = this.getAttribute('t');
            // we have more than 50 videos, embedded takes too much bandwidth, time and space
            //let embedUrl = "https://www.youtube.com/embed/"+id;
            //if(t) embedUrl+=`?start=${t}`;
            //this.innerHTML = `<iframe width="560" height="315" src="${embedUrl}" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
            let href = "https://www.youtube.com/watch?v="+id;
            if(t) href+=`&t=${t}s`;
            const thumbnailUrl = `https://img.youtube.com/vi/${id}/default.jpg`;
            this.innerHTML = `<a href="${href}" target="_blank"><img src="${thumbnailUrl}" alt="YouTube video thumbnail" style="border:0; height: auto;"></a>`;
        }
    }
}

class Todo extends HTMLElement {
    constructor() {super();}

    connectedCallback() {
        this.innerHTML = `<p>This section is unfinished and <a href="https://github.com/KonradHoeffner/tempoguide/edit/master/index.md">needs your help!</a></p>`;
    }
}

class Cite extends HTMLElement {
    constructor() {super();this.attachShadow({ mode: 'open'});}
    connectedCallback() {
        const href = this.getAttribute('href');
        let name = this.getAttribute('name');
        const about = this.getAttribute('about');
        if(href) {name = `<a href="${href}" target="_blank" title="${about}">${name}</a>`};
        name = "🗨️ "+ name;
        this.shadowRoot.innerHTML = `<p>${name}:<blockquote><slot></slot></blockquote></p>`;
    }
}

customElements.define('mtg-card', Card);
customElements.define('mtg-cards', Cards);
customElements.define('youtube-video', YoutubeVideo);
customElements.define('mtg-todo', Todo);
customElements.define('mtg-cite', Cite);
//document.body.style.visibility = 'visible';
</script>

[![Donations welcome](https://img.shields.io/badge/Donate_via_PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/kirdiekirdie)
**[Contributions welcome](https://github.com/KonradHoeffner/tempoguide)**

<mtg-cards names="Nethergoyf|Tamiyo, Inquisitive Student|Orcish Bowmasters|Flow State|Kaito, Bane of Nightmares|Daze|Wasteland"></mtg-cards>

#### Table of Contents
* Table of Contents
{:toc}

## Introduction
If you just want to pick up the deck quickly, the TLDR section is for you.
Others need to know why the deck is built the way it is, why some cards currently make the cut while others don't.
This can help adapt faster to future changes, when a now useless card may become great all of a sudden.
Those willing to get deep into the weeds will find all the details in the other sections.

## TLDR: Decklist and Sideboard Map v2026-9
<!--Second place in the <a href="https://www.mtgo.com/decklist/legacy-challenge-32-2026-08-0212849481#deck_kirdiekirdie">64 player MTGO challenge of 2026-08-02</a>.-->

#### Mainboard

* 3 Nethergoyf
* 4 Tamiyo, Inquisitive Student
* 2 Orcish Bowmasters
* 2 Metamorphosis Fanatic
* 2 Kaito, Bane of Nightmares
* 4 Brainstorm
* 3 Ponder
* 2 Flow State
* 2 Mishra's Bauble
* 4 Force of Will
* 1 Daze
* 4 Fatal Push
* 1 Brazen Borrower
* 4 Thoughtseize

* 4 Polluted Delta
* 2 Bloodstained Mire / Verdant Catacombs / Marsh Flats
* 2 Flooded Strand / Scalding Tarn / Misty Rainforest
* 4 Underground Sea
* 1 Undercity Sewers
* 2 Island
* 1 Swamp
* 4 Wasteland

#### Sideboard

* 1 Hydroblast
* 2 Force of Negation
* 4 Consign to Memory
* 2 Nihil Spellbomb
* 2 Barrowgoyf
* 2 Sheoldred's Edict
* 1 Massacre
* 1 Path of Peril

### End of September Update and changes from v2026-9 to v2026-10-alpha
UB Aggro with Moonshadow has surprisingly won over most of the tempo players, thus I still recommend keeping Snuff Out to 0-1 copies and having 4 Fatal Push in the 75, I'm even experimenting with Metamorphosis Fanatic to survive the aggressive decks, as Barrowgoyf has been too unreliable against Daze + Menace creatures.
T1 graveyard decks on the other hand aren't that popular, so I'm confident moving from 1 Nihil 1 Surgical to 2 Nihil Spellbomb (with Nethergoyf) or 2 Dauthi Voidwalker (when playing without Nethergoyf). As dealing with all those small creatures is so tricky, I'm testing a Path of Peril as well. To be better against Daze + Wasteland I'm also moving the second Daze to a second basic Island, which helps against Erode as well.

Main -1 Snuff Out +1 Fatal Push -2 Murktide +2 Metamorphosis Fanatic -1 Daze +1 Island
Side -1 Surgical +1 Nihil Spellbomb -1 Fatal Push +1 Sheoldred's Edict -1 Massacre +1 Path of Peril

Tron on the other hand had a huge downswing, so I am aborting my experiments with Damping Sphere and Commandeer in the sideboard.
Instead, Eldrazi has taken most of the colorless metashare and even a few Red Stompy decks are coming back, so Chalice is much more frequent now, making 4 Consign a must. Brazen Borrower and Engineered Explosives are worth considering as well.

Side -1 Damping Sphere +1 Consign to Memory

v2026-10 is still in experimentation and could change a bit.

### September Meta and changes from v2026-8 to v2026-9
We need to make room for Bilbo; I'm following ecobaronen here in going for a 2/2/2 split between Flow State, Kaito and Bilbo for now, cutting a Flow State and also the second Snuff Out, which struggles against the recently popular UB Aggro with Moonshadow and Nethergoyf, which also motivates the fourth Fatal Push in the sideboard.

Sideboard wise we are seeing less red decks and more Tron and switch the second Hydroblast for the third Consign, a move I rarely make as I always want to be prepared against UR Cutter but many of those players play UB now and Tron is both everywhere and a hard matchup.
The Engineer Welder Cam deck is also surprisingly seeing almost no play right now even though it was super popular a month ago, so one less matchup where we need Hydroblast and Dragon Stompy has a low play rate as well.
Tempo Reanimator is popular as well and Flow State is played in lesser numbers, so we switch one of the Nihil Spellbombs to Surgical Extraction, which works T1 on the draw against Turbo Reanimator as well.
Storm is strong (recent innovation: Giant's Builder) but Dark Ritual gamers seem split between that and Doomsday right now, so I am testing without Null Rod, which allows us to pick up a second Massacre against all anti-tempo decks like WR(b) Energy and Death & Taxes (combined play rate around 12%).
However with both Energy and Storm being partly red, if those decks become even more popular or you have a different local meta, a second Hydroblast could make sense again.

* Mainboard -1 Flow State -1 Snuff Out -1 Orcish Bowmasters + 2 Bilbo, Thief in the Night + 1 Brazen Borrower
* Sideboard -1 Kaito, Bane of Nightmares -1 Hydroblast -1 Null Rod -1 Brazen Borrower -1 Nihil Spellbomb +1 Surgical Extraction +1 Fatal Push +1 Consign to Memory +1 Sheoldred's Edict

The meta could change at any moment and I'm still not sure what the best shell is around Bilbo, so I recommend looking what ecobaronen is up to right now and aim to update this list soon.

#### Printable Sideboard Map

<!--
Assuming the above sideboard and the <a href="#example-tempo-list-with-nethergoyf">stock Nethergoyf maindeck</a>.
See the matchup section for detailed explanations and adaptations based on your and the opponent's configuration.
-->

<mtg-todo></mtg-todo>

| Matchup                                | In                                    | Out                           | Notes |
| :-------------                         | :-------------------------            | :---                          | :--- |
| **[UB Tempo Mirror](#ub-tempo-mirror)**| +2 Barrow +1 Brazen +1 Kaito +2 Nihil           | -4 FoW -2 Seize          | |
| **UR and URg Tempo**| +2 Barrow +1 Brazen +1 Kaito +2 Hydro +2 Nihil            | -4 FoW -4 Seize               | Can skip 3rd Kaito OTD |
| **[UW Blink](#uw-blink)**| +2 Barrow +1 Kaito +1 Brazen           | -4 FoW               | Play around Stifle |
| **Esper Vial**| +2 Barrow +1 Kaito +1 Brazen +2 Consign           | -4 FoW -1 Bauble -1 Seize               | Play around Stifle |
| **[Stiflenought](#stiflenought)**| +2 Barrow +1 Kaito +1 Brazen +2 Consign | -4 FoW -2 Daze | Play around Stifle, can bring in Nihil if Flow State + Murk |
| **** | | | |
| **Mono B Aggro**  | +2 Barrow +2 Edict                    | -4 FoW or -1 FoW -3 Daze ?| |
| **Boros Aggro (Energy)**   |+2 Barrow +2 Edict +2 Hydro +2 Massacre| -3 Daze -4 FoW -1 Brazen      | |
| **Death and Taxes**   |+2 Barrow +2 Edict +3 Consign +2 Massacre | -2 Daze -4 FoW -3 Bowmaster | keep Bowmaster if Thalia, MoM...   |
| **Goblins**   |+2 Barrow +2 Edict +2 Hydro | -3 Daze -1 Brazen -2 ? | |
| **Burn**   |+2 Barrow +2 FoN +2 Hydro +2 Edict | -4 Seize -2 Snuff -2 Bowmaster | |
| **Cradle Ctrl OTP**|+2 Barrow +2 Edict                    | -3 Daze -1 Brazen | OTP Bowmaster kill mana dorks |
| **Cradle Ctrl OTD**|+2 Barrow +2 Edict +2 FoN             | -3 Daze -3 Bowmaster | |
| **** | | | |
| **Elves**         |+2 Edict +2 FoN +board wipes and Cage if you have them       | -3 Daze -? | Barrowgoyf too easy to stall, OTD can keep Daze instead of FoN |
| **** | | | |
| **Eldrazi**       | +4 Consign +2 Barrow +2 Edict                 | -3 Daze -4 Bowmaster -1 Ponder |        |
| **Red Prison**    | +4 Consign +2 Barrow +2 Edict +2 Hydro +2 FoN | -3 Daze -4 Bowmaster -4 Seize -1 ?|        |
| **UR Artifacts and Rx Painter**       | +3 Consign +2 Barrow +2 Edict +2 Hydro +2 Nihil | -3 Daze -4 FoW -4 ? | Bowmaster is good now vs Goblin Welder and Melded Moxite  |
| **8 Cast** | +4 Consign +2 Barrow | -3 Daze -? | |
| **Affinity** | +4 Consign +2 Barrow | -3 Daze -3 Bowmaster | control style, assuming Chalice and grave hate |
| **** | | | |
| **Cloudpost, Forge, Tron**     | +4 Consign +2 Edict +2 FoN | -4 Push -2 Snuff -2 Bowmaster  | |
| **** | | | |
| **[Cephalid Breakfast](#cephalid-breakfast)** | +2 Edict +2 Nihil | -3 Daze -1 ?| |
| **[Doomsday](#doomsday)** | +2 Edict +2 FoN | -1 Push/Snuff -2 Daze -1 Daze/Wasteland | Assuming postboard Barrowgoyfs |
| **[Turbo Doomsday](#doomsday)** | +2 Edict +2 FoN +2 Consign | -4 Push/Snuff -2 Daze | If they have The One Ring or no creatures postboard |
| **High Tide** | +2 FoN +2 Consign | -3 Push -1 Snuff  | Keep some removal and don't bring in Consign if they have Tamiyo or Samut |
| **The Epic Storm** | +2 FoN +4 Consign +2 Hydro | -3 Push -3 Bowmasters -2 Snuff   | If you have less than 2 Hydro consider Snuff against Hexing Squelcher |
| **Sneak and Show** | +2 FoN +2 Hydro | -3 Push -1 Brazen | Consign if Ring, Yggdrasil or Defense Grid |
| **Omni Show** | +2 FoN +2 ? +1 Edict? | -3 Push -2 Snuff | Consign if Ring, Yggdrasil or Defense Grid |
| **Necrodominance Combo** |+2 FoN +2 Hydro +1 Consign |-3 Push -2 Snuff | |
| **** | | | |
| **Lands** | +2 FoN +2 Nihil +4 Consign +2 Edict | -3 Push -2 Snuff -4 Bowmasters -3 Daze | |
| **GW Depths** | +2 FoN +2 Edict | -4 Bowmasters -2 Daze | |
| **Pox** | +2 FoN +2 Barrow +2 Edict +1 Surgical/Consign(?) | -3 Push -2 Snuff -2 Daze  | lots of variations, adapt |
| **BG Loam Pox** | +2 FoN +2 Barrow +2 Edict +2 Nihil | -3 Push -2 Snuff -3 Daze   |Bowmasters in response to their Bowmaster trigger to prevent Hogaak |
| **** | | |
| **[Turbo Reanimator](#turbo-reanimator)** |+2 Nihil +2 FoN +2 Consign +1 Brazen +1 Kaito  |-3 Bowmaster -3 Push -2 Snuff | no juke, more outs to Animate Dead|
| **Turbo Rea. Smog pivot** |+2 Nihil +2 FoN +1 Brazen           |-3 Bowmaster -2 Kaito |green splash, need removal for Witherbloom Apprentice |
| **Turbo Rea. red splash** |+2 Nihil +2 FoN +2 Hydro +1 Brazen |-3 Bowmaster -3 Push -2 Snuff |Hydro may not be worth it vs Faithless Looting alone|
| **[Oops](#oops-all-spells) with Pact**|+2 Nihil +3 Consign +2 FoN +2 Hydro | -4 Bowmaster -4 Push -1 Snuff | |
| **Oops w/o  Pact**|+2 Nihil +3 Consign +2 FoN                  | -4 Bowmaster -2 Push -1 Snuff | creature juke possible |
| **[Dredge](#dredge)**|+2 Nihil +3 Consign +2 FoN +2 Hydro +2 Barrowgoyf(?)               | -4 Bowmaster -2 Push -1 Snuff -? |  |
| **** | | | |
| **** | | | |
| **[UB Reanimator](#ub-reanimator)** |+2 Nihil   | ? TODO | |
| **Jeskai Control** | +2 Hydro +1 Barrow +2 FoN ? +Nihi?| -3 Push -2 Daze | TODO |
| **Jeskai Wizards** | +2 Hydro +1 Barrow ? +Nihil?| -3 Daze ? | TODO |
| **BUG Beans** | TODO | | |
| **4-5c Beans** | +2 Barrow +2 Edict | -3 Push -1 Daze ?| Harbinger if you have it |
| **[Cascade Crash](#cascade-crash)** |+2 FoN +4 Consign +2 Barrow  | -3 Bowmaster -3 Push -2 Daze | Edict? Hydro against Minsc and Boo?|
| **Maverick** | | | |
| **WR Initiative** |+2 FoN + 2 Barrow +4 Consign +2 Hydro | -3 Daze -3 Bowmaster -2 Tamiyo -1 Ponder -1 Thoughtseize | |
| **** | | | |


<!--## Introduction-->

<!--
<details>
<summary markdown="0">Old Lists Pre Flow State</summary>
### Example Tempo List with Nethergoyf

This is an aggressive list [(18th place at a recent Showcase)](https://www.mtgo.com/decklist/legacy-showcase-challenge-2026-03-1512835271#deck_KadettiKersantti) that can apply pressure early with potentially big Nethergoyfs thanks to Mishra's Bauble.
It still has grindy elements like Tamiyo and Kaito.

* 3 Nethergoyf
* 4 Tamiyo, Inquisitive Student
* 4 Orcish Bowmasters
* 2 Murktide Regent
* 1 Brazen Borrower
* 2 Kaito, Bane of Nightmares
* 4 Brainstorm
* 4 Ponder
* 2 Mishra's Bauble
* 4 Force of Will
* 3 Daze
* 4 Fatal Push
* 1 Snuff Out
* 4 Thoughtseize
* 4 Polluted Delta
* 2 Bloodstained Mire / Verdant Catacombs / Marsh Flats
* 2 Flooded Strand / Scalding Tarn / Misty Rainforest
* 4 Underground Sea
* 1 Undercity Sewers
* 1 Island
* 1 Swamp
* 4 Wasteland

### Example Midrange List with Barrowgoyf

This list [(6th place at the same Showcase)](https://www.mtgo.com/decklist/legacy-showcase-challenge-2026-03-1512835271#deck_xfile) fully commits to the midrange plan with 3 maindeck Barrowgoyfs and a 9th Fetchland.

* 3 Barrowgoyf
* 1 Brazen Borrower
* 2 Murktide Regent
* 4 Orcish Bowmasters
* 4 Tamiyo, Inquisitive Student
* 2 Kaito, Bane of Nightmares
* 4 Brainstorm
* 4 Ponder
* 4 Force of Will
* 3 Daze
* 4 Fatal Push
* 1 Snuff Out
* 4 Thoughtseize
* 4 Polluted Delta
* 2 Bloodstained Mire / Verdant Catacombs / Marsh Flats
* 3 Flooded Strand / Scalding Tarn / Misty Rainforest
* 4 Underground Sea
* 1 Undercity Sewers
* 1 Island
* 1 Swamp
* 4 Wasteland

### Example Midrange List with Hymn + Strix

I trophied with [https://www.mtgo.com/decklist/legacy-league-2026-03-1910381#deck_kirdiekirdie](this list) based on Ecobaronen's Hymn + Strix build but went even more greedy with 3 Baleful Strix, 3 Kaito and 2 Hymn to Tourach.
<a href="#baleful-strix">I used to dislike Baleful Strix but my opinion has shifted recently.</a>

* 3 Baleful Strix
* 1 Barrowgoyf
* 1 Brazen Borrower
* 2 Murktide Regent
* 3 Orcish Bowmasters
* 4 Tamiyo, Inquisitive Student
* 4 Brainstorm
* 3 Ponder
* 4 Force of Will
* 2 Daze
* 1 Flusterstorm
* 3 Fatal Push
* 3 Kaito, Bane of Nightmares
* 2 Hymn to Tourach
* 1 Snuff Out
* 3 Thoughtseize
* 4 Polluted Delta
* 2 Bloodstained Mire / Verdant Catacombs / Marsh Flats
* 3 Flooded Strand / Scalding Tarn / Misty Rainforest
* 4 Underground Sea
* 1 Undercity Sewers
* 1 Island
* 1 Swamp
* 4 Wasteland

</details>
-->

## The Fair Dimir Spectrum
This guide only covers UB Tempo and Midrange but some of it may be transferable to Aggro and Control.
Here is how I see the fair Dimir Spectrum based on typical card counts (e.g. you may also see UB Tempo with 0 or 4 Daze).

|           |Aggro\*|Tempo|Midrange|Control|
|:----------|:------|:----|:-------|:------|
|Lands|18-19      |**19** |**20**       |20|
|Daze       |4      |**2-3** |**2**       |0|
|Wasteland  |4      |**4**    |**4**       |0|
|Basics     |2      |**2**    |**2-3**     |3+|
|1 MV Threats\*\*|8 |**3-4**    |**0**       |0|
|Tamiyo     |0|**4**|**4**|4|

\* You could call that "Tempo" as well but this nomenclature makes it easier to differentiate.<br>
\*\* Other than Tamiyo, e.g. Nethergoyf, Moonshadow, Delver of Secrets.

## A Short History of UB Tempo

**I'm currently on vacation and rarely have internet to save my progress, this section may be in a very unfinished state right now.**

If you notice anything missing or incorrect in my unfinished recollection of the UB Tempo era as I lived through it, please [fix it](https://github.com/KonradHoeffner/tempoguide).

#### The before times: Death's Shadow, Scam, Rescaminator

<mtg-cards names="Death's Shadow|Grief|Troll of Khazad-dûm|Reanimate|Archon of Cruelty|Entomb"></mtg-cards>

<mtg-todo></mtg-todo>
With "UB Tempo", this guide solely refers to the midrangy archetype made possible by Modern Horizons 3, which is also the time I started playing it.
However decks with tempo elements in those colors have a long history in Legacy including the much more aggressive Death's Shadow variants, which see fringe playability to this day.
...and later Psychic Frog and Troll got banned, removing Scam from the format.

...coming back after each ban until Entomb got the axe,
...finally balancing Reanimator by forcing it to play more fatties alongside discard outlets, weakening the backup tempo plan.
As Scam and Rescaminator shared a long time span being legal together with UB Tempo, the latter survived outside the limelight like the first small mammals during the reign of the Dinosaurs.
A frequent question during those times was whether UB Tempo had any raison-d'être (todo: spellcheck).
This I found hard to argue for outside of being able to outplay opponents that gave my Underground Sea enough respect fearing Entomb + Reanimate allowing Tamiyo and other threats to snowball.
Due to the extreme prevalence of UB Reanimator at the top tables, mainboard Nihil Spellbombs gave us good odds against Reanimator while still being strong enough to beat a lot of lower-tier decks.
Nowadays, the point of UB Tempo is rarely asked with it being above 5% meta share for a long time.
While an UB Tempo/Combo hybrid still exists in UB Tempo Doomsday, that deck has sufficient commitments and weaknesses that I don't see it as a strictly better deck most of the time.
Doomsday is also notoriously difficult to play, especially in paper, while UB Tempo can sometimes win even with a happy-go-lucky no-strategy, just play random cards and hope for the best play style, at least in less competitive events.
This makes it easy to pick up, play a lot and get better along the way as long as you go out of your comfort zone and actively try to get better.

####  Modern Horizons 3 brings the Ingredients
<mtg-cards names="Psychic Frog|Tamiyo, Seasoned Scholar"></mtg-cards>

In the summer of 2024, playing Psychic Frog was an easy way of farming play points on Magic Online.
Adaptation was initially restricted to the disruptive UB Scam, combo-y Rescaminator and the aggressive Grixis Delver.
"Scam" decks centered around Grief/Troll + Reanimate were extremely disruptive to linear game plans.
Around the same time, Scam players discovered the meta warping addition of Entomb and a few Fatties,
morphing Scam and Reanimator into the ultra-powerful yet resilient Rescaminator aka UB Reanimator deck that held the format in a multi-year stranglehold.

<mtg-todo></mtg-todo>
In this coaching session (TODO: add recording or excerpt link or transcript), ecobaronen recommends to stick with the battle tested Delver of Secrets until the following ban announcement.

####  Grief ban sparks the Inception

While Scam decks had weaknesses to decks like UWx control or lands, they restricted the space of viable decks and frustrated Legacy players, though Wizards did not react yet.
With the much more powerful and resilient Psychic Frog-powered Rescaminator picking up steam, Wizards finally banned Grief, trying to keep the deck alive but in line.
While players of those decks regrouped, we finally found the courage to create the archetype we all know and love today by incorporating Tamiyo into a pure UB shell.
Since it's origin, Nethergoyf has been hotly debated as it is the only semblance of actual Tempo while feeling a bit schizophrenic (todo: spell check) when attacking in multiple disjoint axes,
which can be good when facing control decks but often weaker than just having a single coherent game plan.

####  Kaito
While Kaito's interactions cause judge calls all the way to 2026, almost no one expected this card in 2024.
In addition to people not playing around it, it plugged a hole against control decks like BUG Beanstalk, alleviating one of the few downsides of the more resilient mana base of UB, as going all-in on Frog was weak to removal.
Due to Mystic Forge with Vexing Bauble being very popular at the top tables alongside artifact-heavy storm decks in paper, 2 Null Rods were stock in my sideboard for a long time,
alongside 2 Harbinger of the Seas to beat Urza's Saga, Lands and greedy mana bases.

This is exemplified in my personal best scoring Eternal Weekend list from 2024 in Prague with 7-3-1 (the year before I went 3-7 with 4c Beanstalk):

<mtg-todo></mtg-todo>
TODO: add decklist
TODO: this is also noted in the "why not play UB Reanimator" part, merge

<!--
Soon after I switched to 2 Sheoldred's Edict as removal of choice to always have an out to every creature and planeswalker.
-->
#### 2025? Sowing(?) Mycospawn Ban

#### 2025? Vexing Bauble Ban
<mtg-todo></mtg-todo>
After 2 of 3 Eternal Weekends in 2024 got won by Vexing Bauble decks (Red Prison in Asia, Mystic Forge in NA), Wizards decided to ban Vexing Bauble, which made those decks weaker by
mainly making Force of Will good again.

#### 2025? Frog Ban
<mtg-todo></mtg-todo>
While the Frog ban was targeted at Rescaminator, we lost our most powerful card as well, but surprisingly, my win rate didn't dip.
TODO: was at this time Tamiyo to 4?
TODO: improve writing, add stats, finish
Here is how I compared UB Tempo to UB Reanimator at the end of 2025, how did my predictions hold up? :-)


#### 2025: Why not play UB Reanimator?

|                                  | UB Tempo                                                                           | UB Reanimator                                  |
|----------------------------------|------------------------------------------------------------------------------------|------------------------------------------------|
| strength at competitive events   | high                                                                               | high                                           |
| strength at casual events        | medium high                                                                        | very high                                      |
| skill floor                      | high                                                                               | medium                                         |
| skill ceiling                    | high                                                                               | high                                           |
| weak to grave hate               | only certain ones (e.g. Nihil Spellbomb, Unlicensed Hearse) and in some situations | yes                                            |
| archetype                        | tempo/midrange                                                                     | combo with a tempo/midrange backup plan        |
| weakness to nonbasic land hate   | medium/low                                                                         | medium (2 basics but needs double black often) |
| sideboard flexibility            | high                                                                               | medium                                         |
| are people prepared against you  | more than the meta share suggests but you are still shielded by Reanimator         | very                                           |
| danger of potential bans         | Tamiyo ban in 2025 unlikely                                                        | safe for EW 2025 NA, high afterwards           |

Both UB Tempo and UB Reanimator are competitive decks that can win tournaments at the highest level, so just play the one you have more fun with and are more comfortable!
As most and especially the most expensive cards are shared among both, no one is stopping you from trying out both of them in casual events like leagues.
If you have equal fun with both of them, note down the wins and losses with any deck you play and you can choose the one with your personal highest win rate, given a reasonable amount of matches.
After all, what use is it to you if the average player has a higher win rate with UB Reanimator, if you personally perform better with UB Tempo?
When I did this originally in 2024, I got around 52% win rate with UB Tempo and 42% win rate with UB Reanimator, so for me it was a clear choice.
Now in 2025 I have ~59% win rate over 362 matches with UB Tempo and ~61% with UB Reanimator but those stats are mostly from leagues and I notice that deck comfort plays a huge role in important and larger events.
Sure, I crushed some matches by going for a protected Entomb+Reanimate but the finer details take a long time to master, especially if in a meta saturated by grave hate like it is right now, with UB Reanimator having a huge target on its back.
UB Tempo only gets hit with some splash damage like the Psychic Frog ban or mainboard grave hate but can also lead the opponent to expect you to be on the more popular UB Reanimator, and UB Tempo can quickly snowball on a slow start from an overly cautious opponent.


If you are still undecided and have equal or low experience with both and just want to win as much as possible in the short term, then UB Reanimator is probably the better pick for you, as UB Tempo is very sensitive to misplays and missing experience.

Still, there are legitimate advantages to playing UB Tempo besides comfort so lets explore them.
Let's first identify what they have in common besides the mana base (only 3 Wastelands but 2 Sewers in Reanimator):

<mtg-cards names="Ponder|Brainstorm|Force of Will|Daze|Thoughtseize|Tamiyo, Seasoned Scholar|Murktide Regent"></mtg-cards>

And now which cards are only in Reanimator:

<mtg-cards names="Entomb|Reanimate|Animate Dead|Atraxa, Grand Unifier|Archon of Cruelty"></mtg-cards>

Cards only in UB Tempo:

<mtg-cards names="Nethergoyf|Kaito, Bane of Nightmares"></mtg-cards>

Cards in UB Tempo that Reanimator has in lower numbers or in the sideboard only:

<mtg-cards names="Fatal Push|Orcish Bowmasters|Nihil Spellbomb"></mtg-cards>

We can already see that UB Tempo is better in scrappy situations where we only get a single spell like Nethergoyf off before trading back and forth with Wasteland and Daze or being Blood Mooned.
UB Tempo can also play better on basic lands because we don't rely so heavily on double black mana, while UB Reanimator starting on basic Island means they cannot combo before their third turn, which allows the opponent to play more aggressively.
UB Tempo is also favored in games centered around Tamiyo, especially preboard, because you can threaten it with Nethergoyf, keep it in check with Orcish Bowmasters, Fatal Push their Tamiyo and sometimes prevent Murktide using Nihil Spellbomb.
However the threat of their combo forces you to often delay your creatures in favor of Thoughtseize or Nihil Spellbomb.
But that specific matchup is discussed in way more detail in the <a href="#ub-reanimator">UB Reanimator</a> matchup section.

Kaito is also very hard to deal with for some decks, especially for threat light control or midrange red-less decks like BUG Beanstalk or Bant Control.
Even in the rare occasion that a Rest in Peace hits the battlefield, you can often play on just fine by using that 0/1 Nethergoyf to bring in Kaito.

However UB Tempo can be quite mediocre against a lot of non-blue fair decks that may be played at your local game store or some weeks in leagues like WR Energy or Elves.
I find it a bit illogical if people play a lot of such anti-tempo decks while all Tempo decks combined are only around 10% of the meta game but if they do that and don't respect the graveyard, feel free to switch it up and bring UB Reanimator to take advantage of that for a while.

<mtg-cite name="gus">
I actually find the matchup with those fair decks to be actually quite good against UB Reanimator if they are constructed appropriately (respecting GY in some capacity maindeck and seriously in the SB),
because it is quite easy to shut off the Reanimator angle of the deck relative to the Tempo plan,
i.e. drawing one or two graveyard hate pieces versus being structurally favored in a long game due to the rest of your 60.
So I actually find it quite logical to play decks like cradle, BW blink, etc.
Those decks do struggle vs Forge IMO, which is a different problem but considering only UB Reanimator I think they are good choices.
Not having FoW of course opens you up to getting double forced and Entomb-Reanimated or similar nut draws, so I get the sentiment.
</mtg-cite>

#### 2025? Troll Ban
<mtg-todo></mtg-todo>
Troll was very hard to beat in combat due to its "super menace".
Losing


##### Sideboard flexibility

<mtg-cards names="Harbinger of the Seas|Null Rod|Hydroblast|Engineered Explosives|Toxic Deluge|Dread of Night"></mtg-cards>

UB Reanimator has sideboard slots reserved for more midrange cards like Fatal Push and Orcish Bowmasters that UB Tempo has in the main deck, so UB Tempo has a lot more room to hate on certain types of decks.
For example, if your local meta is high on Lands and Cloudpost, you have the room to add two Harbingers of the Seas to the sideboard.
If there is a lot of Mystic Forge and Storm, pack two Null Rods.
Elves, WR Energy and Goblins? Toxic Deluge, Hydroblast and Engineered Explosives help!

*As this is a complex topic and I'm always open to other opinions, feel free to disagree or elaborate and add to this or other sections.*

#### 2025? Urza's Saga Rules Change
<mtg-cards names="Urza's Saga|Blood Moon|Harbinger of the Seas"></mtg-cards>

While not an explicit ban, the change to Urza's Saga surviving Moon effects and indefinitely pumping out constructs all but neutered my beloved pair of Harbingers,
which already provided not that competitive but fun alternate win conditions,
such as a lock against Black Saga Storm, shutting off their Saga plan as well as their artifact lands + Moxen mana alongside Null Rod.
Since that time they went from an always-two-off sideboard to a default of zero copies outside of the inbred lands- and 4-5c control heavy paper meta games.

#### 2025-11 Entomb and Nadu ban
While the UB Reanimator matchup was at least even, this allowed us to relegate the clunky mainboard Nihil Spellbombs to the sideboard over Faerie Macabre, replacing them with Mishra's Baubles.
This was welcome and necessary to have a chance of keeping pace with a lot of graveyard-independent decks like Tron or WR Energy.
Nadu on the other hand had been a giant thorn in our side; it's ban flipped the Cephalid Breakfast matchup from unfavored to favored and got rid of very unfavored matchups like Nadu Midrange and Nadu Elves altogether.
As we didn't have any counterplay to Nadu, this didn't change our deck however.

<mtg-cite name="Kirdie on 2025-11-19">
Post ban MTGO League match results have been:

<ul>
<li>20-5 with UB Tempo (one 3-2, three 4-1, [one 5-0](https://www.mtggoldfish.com/deck/7458083))</li>
<li>5-5 with UBg Tempo</li>
</ul>

While this is a small sample size, my preliminary conclusions are:

<ul>
<li>The deck is still strong or even better than before the bannings.</li>
<li>Mainboard grave hate is not needed anymore.</li>
<li>The green splash is not worth it as the mana is weaker but your personal results may vary if you are more comfortable with 3 colors (it is more difficult to fetch correctly).</li>
</ul>
</mtg-cite>

#### 2025? Tezzeret
Tezzeret allows colorless decks to grab Portable Hole, making Null Rod much weaker.
Since then I went from 2 sideboard slots to mostly 0 (online) to sometimes 1 (paper) as it rarely wins the game on its own nowadays.

#### April 2026: Flow State
<mtg-cards names="Flow State|Hymn to Tourach|Baleful Strix|Stock Up"></mtg-cards>
This ultra powerful two mana card advantage spell got instantly incorporated as a playset into UB Midrange, homogenizing the deck as a clear upgrade over already questionable cards like Hymn to Tourach, Baleful Strix and Stock Up.
UB Tempo with it's already tight decklist, including Nethergoyfs and Mishra's Baubles, had a lot more trouble finding four correct cuts,
typically cutting both Kaitos and shaving some pair of Nethergoyf, Ponder, Orcish Bowmasters, Daze, Thoughtseize and Brazen Borrower.
Since then, UB Tempo builds have become more tailored to specific events:
A single copy of Kaito has snuck back in against fair decks like tempo mirrors and control.
Some have cut Bowmasters completely in heavy nonblue metas.
I have experimented with mainboard Nihil Spellbombs over Mishra's Baubles like in the UB Reanimator era to gain an edge in the Flow State mirrors but found it too much of a liability against decks like Tron or Sneak and Show.

#### May 2026: Undercity Informer ban
Oops All Spells took a huge hit with the ban of one of its combo creatures, which allowed us to play slower value graveyard hate like Nihil Spellbomb again until Turbo Reanimator became popular again not long afterwards.

#### June 2026: Fantasticar
For a short while, this ultra powerful three mana artifact got played in a lot of archetypes from the obvious spell combo over affinity, ramp and finally even midrange decks.

#### June 29 2026: Candelabra Ban
Compared to the other bans, which were widely requested by the community, the ban of Candelabra of Tawnos signals a much welcomed shift in Wizard's ban philosophy,
reigning in Tron the recently dominating Tron decks early instead of letting the format suffer for months or even years.
I rate this as quite a light touch as the key pieces of Planar Nexus and The One Ring are still legal, and except Tron's play and win rate to bounce right back in case Fantasticar gets banned.

#### August 10 2026: Fantasticar ban
Again, a welcome change to Wizard's usual glacial reaction time; people got tired of Fantasticar pretty quickly and Wizards acted quickly and decisively.

#### August 11 2026: Bilbo, Thief in the Night
UB has an embarrassment of riches for card advantages now between Tamiyo, Kaito, Flow State and now Bilbo.
I'm not sure yet what the best shell is but I'm currently trying 4/2/2/2 respectively, following ecobaronen.

<!--
### Change Log

#### 2026-08-03
Release v2026-8 adapted to a mix of fast Fantasticar and grindy decks:

* Mainboard -1 Daze -1 Flow State + 2 Kaito
* Sideboard -2 Consign -2 Sheoldred's Edict +1 Brazen Borrower +1 Null Rod +1 Damping Sphere +1 Kaito, Bane of Nightmares

#### 2026-05-01
Add Flow State.

#### 2025-11-26 Updating the stock list for EW 25.

#### 2025-08-18
* until further notice I'm on 4 Tamiyo 3 Nethergoyf for a while as Tamiyo is extremely strong against fair blue and also better than Goyf against Lands.
* due to UB Reanimator currently on 1 Brazen 3 Nihil main, 1 Brazen 1 Faerie side
* other deviations: 0 Harbinger 2 Null Rod 1 EE
* want to have at least 1 Harbinger again against Lands, Depths, Cloudpost, Forge, Breakfast
* Elves, Breakfast, Depths and other small creature strategies are on the rise, so after a long time I want include Toxic Deluge again
* keep main, next sideboard: 0 Faerie 1 Null Rod 1 Harbinger 1 Toxic Deluge
-->

## Deck Building

### Variations and similar decks

I almost always play the stock Nethergoyf variant because it is so well-balanced with the stable mana base and the pressure against linear decks and to finish in time.
<!--In early 2026 I have been enjoying 2 Hymn to Tourach and 2 Baleful Strix over Nethergoyfs.-->
I have rarely been successful with splashing other colors but feel free to explore different variations especially in a known and very specific local meta game:

#### Going Bigger
<mtg-cards names="Murktide Regent|Barrowgoyf"></mtg-cards>

You can try to get an edge in grindy matchups by going slightly bigger and replacing Nethergoyfs and Mishra's Baubles with a third Murktide Regent, mainboard Barrowgoyfs, the fourth copy of Orcish Bowmasters, Baleful Strix, Hymn to Tourach, Dauthi Voidwalkers and/or Stock Up.
Those variants may go up to 20 lands (e.g. by adding a fifth blue Fetchland or a second Undercity Sewers) and down to two Daze.

#### Red Splash
<mtg-cards names="Molten Collapse|Pyroblast"></mtg-cards>

<mtg-cite name="ecobaronen">
I want to splash red if I go to Italy and play paper.
Haha. I loved this splash when Show and Tell and Stock Ups were heavily played. Let's say Painter became a 15% deck, then I would love Meltdown as well.
</mtg-cite>

#### Green Splash
<mtg-cards names="Witherbloom Command|Carpet of Flowers|Assassin's Trophy"></mtg-cards>

The [highest placing UB Tempo variant in the 2025-11-16 Showcase](https://www.mtggoldfish.com/deck/7457355#paper) actually had a green splash.
It cuts Baubles/Spellbombs and the basic Island and adds a Tropical Island and Bayou to the mana base and replaces the two Brazen Borrowers with Witherbloom Commands.
In the sideboard we have Carpet of Flowers and Assassin's Trophy.
Note the zero grave hate in the whole 75.

In theory such a "good cards only" list has a lot of advantages:
1. Brazen Borrower always has been the worst card that we had to include because UB doesn't have anything better.
2. Witherbloom Command is a potential two-for-one and also fuels the graveyard for Murktide Regent, while Brazen only deals with a problem temporarily.
3. Witherbloom Command is a really clean answer to things like Chalice or a flipped Tamiyo and can kill a Clue Token as well.
4. With lots of Tempo around, Carpet of Flowers can be a mirror breaker by invalidating Daze and Wasteland.
5. Tamiyo recurring Witherbloom Command and Assassin's Trophy gains you an extra mana.
6. Assassin's Trophy can blow up troublesome lands such as Planar Nexus or Urza's Saga.

However there are disadvantages as well:
1. Land sequencing and fetching becomes a lot harder with three colors, which adds potential for errors and can be mentally taxing especially over large tournaments and can take brainpower away from other tasks such as deducing what your opponent's hand is.
2. No artifacts like Mishra's Bauble means your Nethergoyfs are often outclassed in the pseudo mirror so you don't even have a clear edge there if your opponent is playing well. Against non-tempo decks having smaller Goyfs also means the game is harder to close out.
3. No basic island: Magus of the Moon / Blood Moon can be game over and Wasteland can also be problematic if you don't have a Carpet vs blue.

However this has performed way worse in [my testing](#updates) so I would recommend against bringing that to a major tournament unless you are very confident and have extensively tested it yourself.
Anecdotally, a recent match vs Mono Red Prison illustrated the highs and lows of this deck very well:

In one game, the opponent played Urza's Saga and Chalice of the Void on 1.
I used Witherbloom Command to kill Chalice, recur Wasteland, fill my graveyard and on the next turn Wasteland the Saga and play a large Murktide Regent.
The game was won shortly afterwards and no other card would have done what Witherbloom Command enabled there.

However the next game I was unable to fetch basic Island as the list doesn't include one and just died to Magus of the Moon with little pressure behind it.
Had I been able to fetch basic Island to play my T1 Tamiyo, I might have had a chance to get a few clues, eventually flip Tamiyo and maybe find an out to Magus such as Hydroblast.

#### White Splash
<mtg-cards names="Swords to Plowshares|Deafening Silence|Containment Priest"></mtg-cards>

In a format dominated by fair creature decks, a white splash mainly for Swords to Plowshares has historically been a way to go over the top,
but this is currently not a popular choice because you would either be too succeptible to Wasteland or would have to go down on your own Wastelands, which is currently way too important.
A very light white splash (single Tundra main or side) can however enable the extremely powerful white combo hate permanents, because those decks don't play Wasteland:

* Deafening Silence at CMC 1 can single-handedly win against Storm strategies, where you are often dead before you can deploy a Dampening Sphere. It is also great against 8 Cast / Affinity, Mystic Forge and various Fantasticcar decks .
* Containment Priest can be game over against Sneak and Show and Turbo Reanimator, where it beats Reanimate effects as well as the Show and Tell juke.

#### UR Tempo
Red-based Daze decks with Delver and Cori-Steel Cutter or both are more explosive and kill faster, have reach through Lightning Bolt and bring powerful red sideboard cards like Pyroblast and Meltdown.
UB Tempo is slower, has a more stable mana bases, can go longer through card advantage with Tamiyo and can kill high toughness creatures easier with black removal spells.



### Mana Base
<mtg-cards names="Underground Sea|Polluted Delta|Flooded Strand|Bloodstained Mire|Undercity Sewers|Island|Swamp|Wasteland"></mtg-cards>

You don't really have to think about tuning the mana base because it's always the same 19.
You have four Underground Sea, four Polluted Delta, basic Island, basic Swamp, Undercity Sewers.
Then you usually include two blue fetches and two black fetches so you have equal opportunities to fetch both basics.
This is especially important against 8 Moon, also known as Dragon Stompy.
I personally value style and like old border so I play two Flooded Strand and two Bloodstained Mire but there may be some really fringe benefits of splitting them up against Pithing Needle or representing another deck.
And of course you play four Wastelands, especially now that Harbingers don't kill Sagas anymore.
The only possible adaptation is if you have a bigger build, for example with Dauthi Voidwalkers instead of Nethergoyfs, you can add a second Undercity Sewers as a 20th land and go down to two Daze.
The second Sewers also makes you look like Reanimator and if you don't play Goyf, high-level opponents may sideboard incorrectly.

### Tempo Core

<mtg-cards names="Force of Will|Daze|Wasteland|Ponder|Brainstorm"></mtg-cards>

We are a blue Tempo deck so no surprises here, all four-offs except only three Daze because we are slightly slower then red Tempo and have 19 lands.

#### Brainstorm
Flipping Tamiyo T2 means a T5 ultimate if not stopped  which mostly wins the game.
Don't forget to play around Orcish Bowmasters.

### Threats
<mtg-cards names="Nethergoyf|Tamiyo, Inquisitive Student|Orcish Bowmasters|Murktide Regent|Barrowgoyf"></mtg-cards>

There is the traditional core of Nethergoyf, and Tamiyo and Orcish Bowmasters.
After the Entomb and Nadu ban, the threat suite has seen a major increase in variations.
Moonshadow and Nethergoyf builds are even more aggressive while on the other end variants without any non-Tamiyo one drops are shedding most of the Tempo elements in favor of an even strong midrange game plan.
You almost always play one or two Brazen Borrower just as a catch-all answer to stuff like Ensnaring Bridge or Chalice of the Void.
And the name of the game of this deck is consistency so this fits really well, as you want to have an out to a lot of things.

#### Nethergoyf
<mtg-cards names="Nethergoyf|Murktide Regent|Rest in Peace"></mtg-cards>

People were initially skeptical but aggressive lists play three or four now for good reasons.
Large and cheap beater, good blocker, enables Kaito and can even sometimes come back from the grave in grindy matches.
Can grow Murktide Regent for lethal, weak to an anti-graveyard meta (Rest in Peace, Nihil Spellbomb, Leyline of the Void, Dauthi Voidwalker).
Against Izzet try to play at 3/4 or with instant speed growth to 3/4.
Normally you want to attack first and then cast your spells to get more information but Nethergoyf often prefers the other way around so if you spells get countered you may attack for more.
Sometimes you don't have a land in the graveyard and it's good to fetch before attacking.
Against damage based removal, consider delaying Nethergoyf until it survives.
For example T1 Ponder, T2 Brainstorm fetch Nethergoyf plays around Lightning Bolt. Alternatively you can also just fetch and Ponder and bait them into bolt, then save it with an instant.
You can force a delirious DRC to attack, then clear their graveyard with Nihil Spellbomb in the attack step, then block and kill it with Nethergoyf.
Don't forget the escape ability, as long as you don't have a Grafdigger's Cage in play.

#### Moonshadow
<mtg-card name="Moonshadow"></mtg-card>
When this card was released, I was very skeptical as most new threats go through a hype phase and end up being worse than existing ones and get slowly phased out.
Remember Stalactite Stalker, Mercurial Spelldancer, Katara, Waterbending Master, Abhorrent Oculus and Wan Shi Tong, Librarian?
When I bought some of those in the past, I was down a chunk of money and space as they rot in my Legacy binder.
I also couldn't imagine this card being better than Nethergoyf as it has so many safeguards built in but I didn't expect it being played together with Nethergoyf in completely new aggressive builds.
The "Whenever one or more permanent cards are put into your graveyard from anywhere" clause also triggers more often than I expected, e.g. from opposing discard spells.
Sometimes it's also played as a replacement of Nethergoyf and not alongside it, which makes the strategy not that streamlined but even those variations have given me a lot of trouble as it can often kill my favorite clunky builds before I can stabilize with Barrowgoyf.
Especially when combined with Super Shredder, both threats having Menace means that it's hard to block with Barrowgoyf and Baleful Strix and even if I get a hit in with Barrowgoyf, the typical 4 life are often not enough to get me out of lethal range.
But that's what happens in the midrange wars: slightly bigger decks are favored over smaller ones but go too big and you get outraced by the small ones.

<mtg-cards names="Path of Peril"></mtg-cards>
I'm still not playing Moonshadow right now as I am more comfortable with the midrangy builds but to combat it and similar aggressive decks I'm currently testing one or two Path of Peril as suggested by ecobaronen instead of Toxic Deluge to stabilize without losing too much life.

Anyway, below is my original assessment of Moonshadow:
As a creature for one black mana it would need to be better than Nethergoyf on average which I don't think it is but let's compare it in detail.

##### Advantages over Nethergoyf

* Menace is huge. Often you are the beatdown with UB Tempo and Nethergoyf is easily blocked by creatures like Murktide, Barrowgoyf, Orc Army Token, Baleful Strix, opponents Nethergoyf, Eldrazi Spawn (e.G. from Rumble). Also very relevant if you try to prevent an early Tamiyo ultimate on the draw, which frequently happens if you board out Forces and some Dazes and you can also keep other planeswalkers like Kaito down.
* Stays large even if your graveyard gets exiled by Delve, Bojuka Bog, Kozilek's Command, Ghost Vacuum, Nihil Spellbomb, Lion Sash, ... This is often relevant vs Mystic Forge when you try to finish them off with multiple Nethergoyfs and they get Tormod's Crypt.
* Can grow through trigger-based permanent graveyard hate like Planar Void (is there any relevant currently played card like this?).
* Not limited by card type, e.g. the second fetchland grows this but not Nethergoyf.
* At least a 1/1 so e.g. you can still trigger surveil draw off a Kaito that is already in play against Rest in Peace when they have a big singular blocker (OK that is a bit far fetched...).

##### Similarities with Nethergoyf

* Size limited to 7/7 vs 6/7 with realistic decklists (no kindred, no enchantment, no battle).
* Like Nethergoyf, cannot grow through replacement effect based graveyard hate like Dauthi Voidwalker.
* Like Nethergoyf, you can grow it by cracking a fetchland, a Bauble, having a creature die, bouncing something with Brazen Borrower, getting Thoughtseized.
* Like Nethergoyf, can be grown with a surveil land.
* Like Nethergoyf, can be grown with Kaito +0 and Barrowgoyf but only as +1 at maximum because of the "one or more" wording. On the other hand it grows even if the type is already in the graveyard.
* Like Nethergoyf, it does not grow when sacrificing clue tokens (because of the wording "permanent card").
* Unlike Nethergoyf it ignores your own Murktide which can be good (does not get shrunk by Delve) or bad (cannot boost Murktide with Escape).
* it enables Kaito more easily but when you replay it it starts back at 1/1.

##### Disadvantages over Nethergoyf

* You can not grow it with non-adventure spells like Ponder, and it also can't be saved from a Bolt  with Daze they can pay for, Bolt in particular seems difficult to grow out of.
* Generally weaker to bounce effects.
* Worse late game when you need time to grow it.
* Does not have recursion, which can be very relevant against decks with non-exile based removal.
* Easily dies to Bowmasters.
* Cannot grow with an existing graveyard if Dauthi Voidwalker is in play.
* In general I would expect it to be much weaker on average because you don't put that many permanent cards in your graveyard.

#### Tamiyo, Inquisitive Student
<mtg-cards names="Tamiyo, Inquisitive Student|Orcish Bowmasters|Brainstorm"></mtg-cards>
Bowmastering at their end step to draw the Brainstorm out is OK sometimes.
APNAP comes into play: Active players triggers go on stack first.
On their turn if they Brainstorm you play Bowmasters, ping something, they draw 3 triggering Bowmasters 3 times and triggering Tamiyo's flip, resolve brainstorm, flip goes on stack, then your 3 Bowmasters triggers, and hopefully kill their Tamiyo, so probably not a good play, but on our turn these triggers are switched.
This allows you to consider flipping Tamiyo at odd times in the face of a Bowman if you have an answer to their consequent board state.
Often against Bowmasters mirrors, just using your mana efficiently to sorcery speed a clue away from Bowmasters mana is correct.
If the opponent chump blocks with the Orc Army Token and it doesn't change the result (e.g. you attack with a 3/4 Nethergoyf into a 1/1 token) that can be a great timing to crack a clue without giving the opponent more than one damage.

#### Orcish Bowmasters
<mtg-todo></mtg-todo>

##### Murktide Regent or Barrowgoyf
Murktide kills faster against combo and control but Barrowgoyf stabilizes extremely well.
The current meta is high on Fatal Push which is why Murktide is often a great counter to the meta removal, however it dies to Pyroblast.
Barrowgoyfs main can free a sideboard slot but it can backfire against UB Reanimator because they might discard or kill it and then reanimate it.
Blue count g1 is a consideration here, how many decks in the upper meta is Barrowgoyf good against vs Murktide?
Murktide: Reanimator, Izzet, UB Tempo, Oops, can mention others but those are the main perks.
Barrowgoyf: Red Stompy, Izzet, UB Tempo.

### Removal

#### Fatal Push
<mtg-card name="Fatal Push"></mtg-card>

Kills most relevant creatures in Legacy, so play 4.
Try to leave a fetch land or bauble uncracked if 3 and 4 mana creatures like Barrowgoyf or Magus of the Moon are relevant in the matchup.
Against Moon Stompy, Fatal Push is often useless as you can not fetch with a Blood Moon in play, so consider leaving a clue uncracked as long as you don't play Null Rod.
You can target any creature with Fatal Push, even if it doesn't have an effect.

#### Brazen Borrower
<mtg-card name="Brazen Borrower // Petty Theft"></mtg-card>

Can bounce stuff that Fatal Push doesn't hit, like Murktide Regent, Chalice of the Void, Ensnaring Bridge, Marit Lage, a flipped Tamiyo and much much more.
While bounce is less powerful than removal in a vacuum, UB doesn't have flexible 2 mana removal spells like Molten Collapse or Witherbloom Command, so this is currently our best option.
Maybe Wizards will print a UB command in the future?
Can also bait an opponent to play Orcish Bowmasters on the 3/1, allowing you to follow up with your own Bowmasters.
You can also build your own Vindicate with Petty Theft + Thoughtseize.

#### Snuff Out
<mtg-card name="Snuff Out"></mtg-card>

Kills creatures of any size, like Murktide Regent, at no mana cost.
Destroying a Tamiyo without exposing yourself to Daze or while playing your own on turn 1 can lead to early game snowballs in the mirror.
As black creatures like Barrowgoyf and Orcish Bowmasters are heavily played and the life loss adds up against aggressive decks, I'm only playing a single one right now.
Against combo decks with Hexing Squelcher I also sometimes leave it in while boarding out Fatal Push, as it can enable your countermagic at the cost of 6 life even when tapped out.

#### Kaito, Bane of Nightmares
<mtg-card name="Kaito, Bane of Nightmares"></mtg-card>

Formerly niche card but since the Frog ban firmly established as a two of value engine that is hard to remove and can disable creatures like Murktide Regent or even Emrakul.
If you are attacking with a creature with power >3 on MTGO, set a stop at the damage step and Ninjutsu Kaito in, you get the damage and the planeswalker, very good with Barrowgoyf and Murktide situationally.
It's important to set a stop in combat because if you play with stops there, your opponent will know you are not Reanimator because you have Kaito in the deck.
Important to consider stun and tick up timing:
If you stun something first you are at 2 loyalty, they lose one stun counter, now if you draw with Kaito you will need to tick up on the next turn in order to stun again if you haven't found an answer.
The board state will determine the right move but important to consider.
Remember you can Ninjutsu your Kaito with another Kaito.
Some play without Kaito as they feel it's a win-more card but I'm personally still a big fan.

### Flex Slots
<mtg-cards names="Mishra's Bauble|Nihil Spellbomb"></mtg-cards>

#### Nihil Spellbomb

Great T1 nonsense protection that widely saw 2-3 mainboard copies pre Entomb-ban but currently down to 0.6 mainboard copies on average.
Doesn't stop LED -> Echo but stops 2 LED -> 2 Echo's together with a Force.
Prevents Murktide, shrinks DRC to block it or kill it with Bowmasters.

Besides the obvious applications it also grows your own Murktide Regent.
You must consider Spellbombing when the opponent could play Murktide Regent next turn, so pay attention to the number of cards in your opponents graveyard.
Against Tempo Reanimator (if it is still a thing post-ban) you need a bit more nuance here, can you beat Murktide otherwise?
Do you have FoW?
Can you afford to unlock their graveyard?
Undercity Sewers can help you make hard decisions by informing you of your next draw if it is desirable or not.
Are you about to draw a push and you have Hydroblast in hand but they have a red creature and a problematic red permanent for example.

#### Mishra's Bauble

With mainboard Nihil Spellbomb not being required post Entomb-ban, we are now free to include Mishra's Bauble, which makes our deck run more smoothly.
Its main benefit is to grow our Nethergoyf to relevant size which is most relevant against red tempo (race them and grow out of bolt range),
the mirror (whoever has the artifact in the yard often has the Nethergoyf advantage) and combo, where we need to close out the game and condense our deck thus increasing the chance to draw anti-combo cards.
However against strictly UB and UR Tempo, Nihil Spellbomb is often stronger.

G1 on the play against an unknown opponent is often difficult because we have so many possible T1 plays, so using Bauble on the opponent can be very helpful to restrict their deck range.
For example, the best start with following hand is hugely dependent on the opponent's deck:
<mtg-cards names="Polluted Delta|Mishra's Bauble|Nihil Spellbomb|Thoughtseize|Ponder|Tamiyo, Inquisitive Student|Daze"></mtg-cards>
Depending on what we see with Mishra's Bauble, any of the following plays could make sense:

* Balustrade Spy indicating Oops: Fetch Underground Sea, play Nihil Spellbomb and get an instant concession and a nice lunch break after a quick rest of the match.
* Dark Ritual: Fetch Underground Sea and use Thoughtseize to break up the opponent's combo.
* Cori-Steel Cutter: Fetch basic island and play either Ponder searching for a second land or Tamiyo with the intent of Pondering T2. Feel free to chime in which is better.
* Leyline Binding indicating 4+ color Up The Beanstalk control: Low probability of Wasteland, fetch Underground Sea and play Tamiyo.
* Magus of the Moon: This one is difficult as we can't Thoughtseize with basic Island. Underground Sea + Thoughtseize (grab a potential Chalice) or basic island + Ponder looking for Force/Daze?

Make sure to practice with Bauble in paper if you haven't done so recently as forgetting the delayed trigger for the card draw can easily lose you the game.
I personally have a blank Magic card (from the old championship decks) in a red sleeve to symbolize the trigger but you can also put a die on your library or use some other method.
Maybe Kai Sawatari can paint a trigger card in the future? :-)

Bauble can backfire against draw-punishers like Orcish Bowmasters, Narset, Parter of Veils or Hullbreacher and is also bad against taxing effects like Thalia, Archon of Emeria or Trinisphere.
However in the current meta only Orcish Bowmasters sees widespread play.
It can also break through a Chancellor of the Annex trigger on the play to enable turn 1 plays like Thoughtseize or Ponder for Force of Will.

<!--
A bit expensive but great against control and also in fair matchups that don't swarm with creatures, so it feels more widely applicable than Court of Cunning and other anti-control cards.
As it can tap Elvish Reclaimer and a Marit Lage created on the opponents turn and  is immune to Maze of Ith, it also feels useful against lands as long as you get to 3 mana.
2UB, 4 Loyalty: too expensive but we usually use the Ninjutsu 1UB: Preferably return a Nethergoyf or Tamiyo to your hand to put it directly into play, bypassing countermagic. As this deck is low on lands and uses Wastelands for tempo, 2UB is too much so you hardcast it. On MTGO, make sure to enable stops in your block (if you prefer to hit for 3) and combat damage phases (if you want to hit for more) so you won't miss your window to use this!
During your turn, Kaito is a 3/4 creature with hexproof. Together with the -2, this static ability makes him extremely hard to be killed by opponents who don't swarm the board with creatures. Other than getting attacked, the only common ways to remove him are REB, Brazen Borrower, Leyline Binding, Prismatic Ending for 4, Sheoldreds Edict, Teferi + Sweeper, Brainstorm + Terminus.
+1: Get an emblem giving all your Ninjas +1/+1. It only buffs Kaito but it stacks and if you always use it, he does 3/8/14/20 damage cumulatively.
0: Surveil 2, then draw a card if an opponent lost life this turn, Draws cards and the surveil helps Nethergoyf, Frog, Murktide, Counterbalance (if you keep both) and Tamiyo -3.
-2: Tap target creature and put a stun counter on it. If the opponent has only one creature, you can 4->2->3->1->2->0 and tap it for 6 turns after which Kaito dies and you did 21 damage.
-->

<!--
<mtg-card name=""></mtg-card>
-->

#### Baleful Strix
<mtg-cards names="Baleful Strix|Orcish Bowmasters|Murktide Regent|Barrowgoyf"></mtg-cards>

Very polarizing card.
It does not meaningfully pressure the opponent and thus does very little across a wide range of matchups.
It is also extremely bad against Orcish Bowmasters.

However it interacts very favorably on the defensive against threats like Murktide Regent and Barrowgoyf.
Interestingly, the power of Barrowgoyf has had hybrid decks like Tempo Doomsday go down on Bowmasters (rock) in favor of just Barrowgoyf + Murktide (paper) as plan B;
If the meta shifts a bit with more grindy decks to punish Tempo, leading to hybrid decks getting played more, then I could see Strix (scissors) being not that bad because it is a low opportunity cost creature juke insurance that pitches to Force and replaces itself.
Update in March '26: With Tempo Doomsday going down to 0.8 Bowmasters on average and adopting Wasteland, I have been playing 2-3 Strixen for a while now as they pitch to force and provide juke insurance.
This weakness to hybrid combo has long been a thorn in my side and I will gladly adopt Baleful Strix to help patch this hole in this decks game plan.

<mtg-cite name="Ecobaronen">
If we have to play a lot of mirrors and grindy matchups, Strix is good.
</mtg-cite>

#### Hymn to Tourach
<mtg-card name="Hymn to Tourach"></mtg-card>

<mtg-cite name="Ecobaronen before the Entomb ban">
Time has mainly passed on this card. I think decks like Show and Tell would have to be 20% of the meta game for Hymn to be good.
These days, we have to play to the board a lot.
</mtg-cite>

After the Entomb ban, Hymn has made a small comeback as the meta has much more fair decks than before, so anything between 0 and 3 copies can be reasonable.

### Niche Cards
<mtg-cards names="Dauthi Voidwalker|Stock Up"></mtg-cards>

#### Dauthi Voidwalker

<mtg-cite name="Minyafriend">
Easy for Izzet to remove but still a must deal with card early on, probably not the right choice for a bolt meta.
Insane against certain decks.
I [Minyafriend] have cast The One Ring and Karn against Forge, Sheoldred against Doomsday, Maelstrom Wanderer against Mississippi river, Undercity Informer with Faerie Macabre in hand against Oops, Doomsday against Doomsday.
It allows you to protect your own play if Force of Will is exiled, Fable of the Mirror-breaker spamming your own Bowmasters, just use your imagination.
The floor is pretty good and the ceiling is crazy high.
Best friends with Thoughtseize and counterspells.
</mtg-cite>

After the Entomb ban, Dauthi Voidwalker is even less viable now so I currently do not consider it.

Eco:

* Dauthi Voidwalker: I like this card because it's never a bad draw and some decks HAVE to remove it. You have to play this on TOP of your normal graveyard hate because it doesn't let you keep more hands vs. Oops.
* Stock Up: If the format slows down significantly, we can play this card. For example if Beanstalk becomes a good deck.
* 2nd Sewers: If you play a slightly bigger version with 20 lands, I like 2nd Sewers.

### Sideboard


<mtg-cards names="Harbinger of the Seas|Consign to Memory|Hydroblast|Barrowgoyf|Grafdigger's Cage|Cursed Totem|Counterbalance|Damping Sphere|Engineered Explosives|Force of Negation|Null Rod|Pithing Needle|Spell Pierce|Flusterstorm|Subtlety|Thoughtseize|Toxic Deluge|Tsabo's Web"></mtg-cards>

#### Hydroblast
<mtg-cards names="Hydroblast|Blood Moon|Sneak Attack|Dragon's Rage Channeler|Goblin Welder|Burning Wish"></mtg-cards>

<mtg-cite name="Ecobaronen">
Look at combined amount of Moon, Sneak (not Omni), red Daze, red Painter and red Storm. I'll play 0-2 copies depending on the meta game share.
</mtg-cite>

#### Consign to Memory
<mtg-cards names="Consign to Memory|Thought-Knot Seer|Mystic Forge|Ugin, Eye of the Storms|Painter's Servant|Mox Diamond|Flickerwisp"></mtg-cards>

<mtg-cite name="Ecobaronen">
After Eldrazi's ban [Mycospawn ... in ... (TODO)], this is mainly a hate card for Mystic Forge.
It also helps vs. Painter, Lands and D+T, so the combined amount of those + Forge is what you need to think about.
</mtg-cite>

Consign is also great against [suspend (best target is the final trigger)](#suspended-gaeas-will) and [cascade](#cascade-crash).

###### Suspend

<mtg-cite name="Suspend rules" href="https://blogs.magicjudges.org/rules/comprehensive-rules/#rule-702-62a">
702.62a Suspend is a keyword that represents three abilities.
The first is a static ability that functions while the card with suspend is in a player's hand.
The second and third are triggered abilities that function in the exile zone.
"Suspend N—[cost]" means "If you could begin to cast this card by putting it onto the stack from your hand, you may pay [cost] and exile it with N time counters on it.
This action doesn't use the stack," and "At the beginning of your upkeep, if this card is suspended, remove a time counter from it," and <b>"When the last time counter is removed from this card, if it's exiled, you may play it without paying its mana cost if able.
If you don't, it remains exiled.
If you cast a creature spell this way, it gains haste until you lose control of the spell or the permanent it becomes."</b>
</mtg-cite>

With Consign to Memory in hand, you can let the second ability resolve and counter the third and final one, so the spell stays in Exile forever.
Countering the second ability is suboptimal because then you need another Consign for the next upkeep.
##### Cursed Totem
<mtg-cards names="Cursed Totem|Badgermole Cub|Nomads en-Kor|Skirk Prospector|Mother of Runes"></mtg-cards>

<mtg-cite name="ecobaronen">
This card is viable if your meta game has both Cradle Control, Breakfast and Bant Nadu [banned now] - maybe with some bad decks like Goblins (Skirk Prospector) or old school D+T (Mother) mixed in. Two mana is a lot for a niche card.
</mtg-cite>

##### Counterbalance
<mtg-cards names="Counterbalance"></mtg-cards>
Personal pet card but I don't play it without Delver because you don't have 4 DRC and 4 Mishra's Bauble, so you only have Brainstorm (reactively), Ponder (proactively), and Fetchland + maybe Scryland (hopefully).
It's great against all kinds of blue cantrip decks, whether it's combo, control or tempo.

<mtg-cite name="ecobaronen">
I liked this card quite a bit in Izzet where you also have Channeler to manipulate your top card.
Furthermore, Dimir has a wider range of MV which makes Counterbalance less reliable for the cheap MVs. We also want to fetch swamp sometimes (Izzet plays 0 mountains), so UU is rough.
</mtg-cite>

##### Damping Sphere
<mtg-cards names="Damping Sphere|Cloudpost|Urza's Tower|Voltaic Key|Tendrils of Agony"></mtg-cards>

<mtg-cite name="ecobaronen">
Maybe some combination of 12-post, Forge and Storm can warrant this card.
</mtg-cite>

##### Engineered Explosives
<mtg-cards names="Engineered Explosives|Chalice of the Void|Crashing Footfalls|Urza's Saga|Empty the Warrens"></mtg-cards>

<mtg-cite name="ecobaronen">
I mainly view this as Chalice removal that can randomly kill Rhinos, Constructs or Empty goblins.
</mtg-cite>

##### Force of Negation
<mtg-cards names="Force of Negation|Show and Tell|Chalice of the Void|Mystic Forge|Dark Ritual"></mtg-cards>

<mtg-cite name="ecobaronen">
Great card to fight Show and Tell, Chalice, Forge, Storm and other combo decks.
Always worth 2 slots for me.
</mtg-cite>

##### 1B removal
<mtg-cards names="Sheoldred's Edict|Bitter Triumph|Dismember|Shoot the Sheriff|Go for the Throat|Feed the Cycle"></mtg-cards>

<mtg-cite name="ecobaronen">
My current favorite is Edict which can kill walkers (mainly Tamiyo and Karn, but also against bad decks with Teferi and Narset) and doesn't give bonus to Nadu.
It sometimes can't kill the Murktide on the field which is a shame.
The other ones have to do with the amount of Voidwalker/Bombardier/Brazen vs. Dreadnought/Painter/Constructs in your meta.
</mtg-cite>

##### Harbinger of the Seas
<mtg-cards names="Harbinger of the Seas|Leyline Binding|Urza's Saga"></mtg-cards>

<mtg-cite name="ecobaronen">
I love this card. It punishes bad mana bases out of control, Breakfast and Sagas (not for long). [this was written before the rules change]
</mtg-cite>

I love this card as well but rarely currently run it because it is so hard to make it work against Urza's Saga after the rules change.


##### Graveyard hate
<mtg-cards names="Faerie Macabre|Surgical Extraction|Leyline of the Void|Grafdigger's Cage"></mtg-cards>

<mtg-cite name="ecobaronen">
Online, I like focusing on graveyard hate that lets me keep hands on the draw vs. Oops (Faerie, Surgical, Leyline).
In paper, you can play your Cages to have crossover against Zenith.
</mtg-cite>

##### Null Rod
<mtg-cards names="Null Rod|Grim Monolith|Goblin Charbelcher|Lion's Eye Diamond"></mtg-cards>

<mtg-cite name="ecobaronen">
Great card these days. Mystic Forge is top8'ing every week, and Oops' sideboard plan is now Belcher.
It also beats bad Storm decks.
</mtg-cite>

##### Pithing Needle
<mtg-cards names="Pithing Needle|Urza's Saga|Nomads en-Kor|The One Ring"></mtg-cards>
<mtg-cite name="ecobaronen">
This is a good one that will always find a use. Saga, Nomad, Ring, Lands etc etc.
It's often good deck building to play it.
</mtg-cite>

##### Spell Pierce/Flusterstorm
<mtg-cards names="Spell Pierce|Flusterstorm"></mtg-cards>

<mtg-cite name="ecobaronen">
I don't like the one-mana counters because they force me to hold up mana.
Every mana unused in today's Magic gets you closer to losing.
Forces, Daze and Thoughtseize will cover for me.
</mtg-cite>

##### Subtlety
<mtg-cards names="Subtlety|Balustrade Spy|Cavern of Souls"></mtg-cards>
<mtg-cite name="ecobaronen">
If the meta game was heavy Oops AND had a stompy deck with Cavern, I like this card.
</mtg-cite>

##### Thoughtseize
<mtg-cards names="Thoughtseize"></mtg-cards>
<mtg-cite name="ecobaronen">
Playing 4th Thoughtseize in the sideboard will often be bad deck building.
It's fine in a lot of places, but will never shine enough to warrant a sideboard slot.
If you like it, play 4 in the main.
</mtg-cite>

##### Toxic Deluge
<mtg-cards names="Toxic Deluge"></mtg-cards>
<mtg-cite name="ecobaronen">
Combination of Cradle, D+T, Bant Nadu and some Energy in your meta game, and you can play this.
</mtg-cite>

##### Tsabo's Web
<mtg-cards names="Tsabo's Web|Rishadan Port"></mtg-cards>
<mtg-cite name="ecobaronen">
As you mentioned, heavy amount of Lands with a shift back to Rishadan Port is what you need.
</mtg-cite>

<mtg-cite name="Minyafriend">
I played a few challenges with Web and found it very underwhelming, main point is that Urza's Saga untaps level 1 because it doesn't have the other abilities yet.
Current lands does not get punished enough by this card.
Pithing needle seems better if you want to stay UB and stop land strats.
</mtg-cite>


<mtg-cards names="Disruptor Flute|Pithing Needle"></mtg-cards>
<mtg-cite name="Happysappyclappy">
I prefer Disruptor Flute over Pithing Needle in several matchups, including Karn Forge, Oops All Spells, Lands, and namesake combo decks like Show and Tell or Painter.
Flute also synergizes effectively with Thoughtseize, enhancing its utility.
Additionally, instant-speed Needle effects can be significantly more impactful, as they force opponents to commit mana, often resulting in a time walk effect.
</mtg-cite>

<mtg-cards names="Powder Keg"></mtg-cards>
I prefer it in local metas with lots of artifact lands which this one destroys but it's probably worse than Engineered Explosives in an open field due to it taking one turn more to kill 1-drops.

### Removal
<mtg-cards names="Sheoldred's Edict|Bitter Triumph|Dismember|Shoot the Sheriff|Go for the Throat|Feed the Cycle"></mtg-cards>

<mtg-cite name="Luke" href="https://github.com/doggybones35">
There are numerous options for removal spells in black. As of the writing of this contribution (July 2025), I believe Sheoldred's Edict is the best option, and have two copies in my sideboard.
Now, I will outline the pros and cons of the various removal spells as they relate specifically to the UB Tempo mirror.
</mtg-cite>

<mtg-cards names="Sheoldred's Edict"></mtg-cards>

Let's take a look at some of the things that Sheoldred's Edict answers:

<mtg-cards names="Tamiyo, Seasoned Scholar|Kaito, Bane of Nightmares|Murktide Regent|Barrowgoyf|Orcish Bowmasters"></mtg-cards>

* Flipped Tamiyo: Something that will end the game if not answered, or at the very least, accumulate value with the pseudo-regrowth effect and create a sub-game that takes pressure off of life total.
* Kaito (creature): Kaito has hexproof during the controller's turn, so Sheoldred's Edict is the only 2 mana removal spell I have included in this section that offers an answer to Kaito in creature form. This relies on the opponent not having any other non-token creatures in play, so be cautious if they have 2 mana available. It would be disastrous to have your edict blown out by a Bowmaster when you could have just waited until your own turn to have them sacrifice a planeswalker.
* Kaito (planeswalker): Although it is not ideal, sometimes you just have to make a play because it is the only one available to you. There will be times when you or your opponent will have to cast Kaito for 4 mana and pass. If you have the edict and the mana for this particular case, and they don't have another non-token creature, great, you've just made their lack luster play even more embarrassing. If not, and you find the edict in your draw step or with a cantrip, the chances of the sacrifice a planeswalker mode working are quite high, but not 100%. If they have Tamiyo in play, an open blue mana, and 1 card in hand, it is in the realm of possibility that they flip the Tamiyo and sacrifice it to save Kaito. If you have a creature that may have pressured they Kaito, they likely will have used the -2 ability to stun it to take the pressure off of Kaito while they look for a way to protect it or develop their own board. This is where edict provides a clean answer to Kaito in planeswalker form.
* Murktide: Murktide cannot be removed with Fatal Push, leaving 3-4 temporary answers in the form of Kaito -2 and Petty Theft if you are not lucky enough to snipe a Murktide with Daze or Thoughtseize. Sheoldred's Edict can remove Murktide, but be cautious of instant speed Bowmasters. You may be required to use your push, Petty Theft, and Bowmasters to clean up any non-token creatures in order to kill the Murktide with edict.
* Barrowgoyf: Barrowgoyf is a must-answer threat. It provides large life total swings, trades with anything that blocks it, provided there is at least 1 card among both graveyards, fuels the yard for Murktide, and can provide card advantage by finding additional threats. Thankfully, there are more answers to Barrowgoyf than Murktide in the mirror. Revolt is reasonable to gain access to thanks to Wasteland, fetches, clue tokens, etc, so Fatal Push is often live against Barrowgoyf. Sheoldred's Edict works much the same as an answer to Barrowgoyf as it does to Murktide, and the same precautionary measures should be taken.
* Orcish Bowmasters: If you are in dire circumstances, Sheoldred's Edict offers a choice to remove either the Bowmaster, or a large orc army token that may have grown as a result of desperation digging with Brainstorm or Ponder. You have to do what you have to do, and win is a win, whether you crushed your opponent or barely clawed your way to victory. In the UB Tempo mirror, you are more likely to encounter the latter.

Kaito is not a planeswalker on the owners turn, you need to choose creature in that case!
So if they have an additional creature you need to wait until your turn to remove it.
Creatures with Flash can make it unreliable, like Orcish Bowmasters, Endurance or half of Death and Taxes.

<mtg-cards names="Dismember"></mtg-cards>
Dismember is a card that I have seen others play in the past as a way to deal with a resolved Magus of the Moon in 3+ color decks without access to a basic swamp. This is an insufficient argument for the inclusion of Dismember when we have access to one of each basic in our colors. I find Dismember to be unreliable in killing Murktide and to a lesser extent, Barrowgoyf. It is worth mentioning that Dismember can be used as a combat trick to allow your creatures to survive and set up favorable trades, or in combination with a timely Bowmaster ping to remove a 6 toughness creature.

The urgent nature of an early Tamiyo and the presence of Daze often results in casting Dismember for 1, which is a nice option, but the reduction in your life total cushion is felt in late game scenarios where you need to push for lethal or cantrip into an active Bowmaster to find lethal or an answer to an impending threat. Lastly, Dismember cannot kill Kaito or a flipped Tamiyo. For these reasons, I do not play it.

<mtg-cards names="Bitter Triumph"></mtg-cards>
Bitter Triumph plays a bit like a compromise between Sheoldred's Edict and Dismember.
It has the greatest flexibility in what it is capable of answering, and is the only 2 mana removal spell discussed in this section that can remove anything out of the UB Tempo deck, no questions asked, save for creature-Kaito during an opponent's turn.
There is value in having access to a removal spell that you know can remove whatever you need, but this comes at a cost of either discarding a card, or 3 life. I mentioned earlier that Force of Will is a liability in the mirror because it is necessary to exile another card in hand in order to cast for free. This is also true for the "discard a card" additional cost for Bitter Triumph, but without the benefit of being able to cast it for free. Once you reach a comfortable number of lands in play, you will likely want to sand bag one to improve future Brainstorms. This could offer an alternative to paying life for Bitter Triumph, but at the cost of making said Brainstorm worse.
I have played with Triumph in the past, and almost always ended up paying life.
This is problematic in late game scenarios when you need those last few life points to survive. The final scenario is a bit extreme, but it is necessary to identify the fail cases of cards when determining what to include in your 75.
Imagine your opponent plays 2+ power creature.
You have no cards in hand, no creatures in play, and are at 2 life. Your opponent passes, and you draw Bitter Triumph. You cannot even cast the Triumph and are dead next turn. This would not happen in most other scenarios if the other removal spells were drawn instead.

<mtg-cite name="kirdie">
In late 2026 with Flow State and Bilbo, Thief in the Night, discarding an instant or sorcery could be less of a downside or even beneficial in rare cases, so I'm ready to try out a single copy for a league or two if the meta is right for it.
</mtg-cite>

<mtg-cards names="Shoot the Sheriff|Go for the Throat"></mtg-cards>
These two cards are essentially the same, and reminiscent of Doom Blade, in that they ask "What kind of creature are you fine with being unable to kill?"
While there are many examples of creatures in Legacy that one or the other cannot kill, there are some major ones.
Shoot the Sheriff cannot kill Dauthi Voidwalker, Brazen Borrower or Broadside Bombardiers, and Go for the Throat cannot kill Painter's Servant and Construct tokens.
If you should decide to play Shoot the Sheriff or Go for the Throat in your 2 removal sideboard slots, those are the main creatures to look out for.
Your local meta will inform your choice.
I strongly urge you against playing these cards over Sheoldred's Edict or Bitter Triumph, especially in the context of the UB Tempo mirror.

I rank the removal options as follows, from best to worst: Sheoldred's Edict > Bitter Triumph > Go for the Throat / Shoot the Sheriff > Dismember

<mtg-cite name="kirdie">
Thanks Luke!
As of late 2026, Shoot the Sheriff not killing Bilbo, Thief in the Night seems like a dealbreaker, so I will stay away from that.
Adding some recently popular and splash-color removal spells:
</mtg-cite>

<mtg-cards names="Feed the Cycle"></mtg-cards>
Feed the Cycle has the flexibility of Sheoldred's Edict without suffering from the downsides when there are multiple targets (only losing out on its benefits against ward, hexproof and indestructible).
However its graveyard dependency competes with Nethergoyf, Bilbo, Tamiyo and Murktide Regent, thus I would only consider it in a list with Barrowgoyf main instead of Murktide.

<mtg-cards names="Strategic Betrayal"></mtg-cards>
At first glance this seems like an amazing combination of graveyard hate and removal for pseudo mirrors but is has too many weaknesses against other decks.

<mtg-cite name="Ecobaronen on Discord 2025-05-04 (redacted)">
Unreliable for both modes :-( too many bowmen around and sorcery speed, non onboard yard hate is bad against all yard decks except for Faithless Looting, bin fatty, go.
If this was instant speed, I would love it.
Also doesn't handle hasty bombardiers or played out painter kills.
Or construct getting haste equipped.
</mtg-cite>

Now that Bilbo, Thief in the Night is out, fair blue graveyard synergistic mirrors may be more common, so I'm ready to give this card another chance.

<mtg-cards names="Snuff Out"></mtg-cards>
Free spells are great in a tempo deck but the life loss of this and Thoughtseize can hurt against red tempo and the inability to target black creatures can be problematic in the mirror (though Fatal Push covers those).
I would only consider it in more aggressive versions with Delver of Secrets instead of Tamiyo.
UB Delver is not my style but if it's yours please contribute to this guide.
In case Tamiyo ever becomes banned I may have to cover this topic in more detail.

<mtg-cards names="Molten Collapse"></mtg-cards>
A big benefit of splashing another color is much better removal.
Molten Collapse kills a creature or planeswalker with no questions asked (though at sorcery speed)
but with descended can remove otherwise hard to deal with permanents like a flipped Tamiyo (viable target for both modes), Chalice of the Void, Carpet of Flowers, Pithing Needle or Aether Vial.

<mtg-cards names="Witherbloom Command"></mtg-cards>
Doesn't hit many creatures other than Orcish Bowmasters but very flexible in non-creature permanent removal and is a two-for-one way more often as the land recursion mode is almost always relevant.
The life drain and graveyard support is nice to have as well.
In addition to the ones listed for Molten Collapse, it hits 2 CMC non-creature non-land permanents as well.
While there aren't that many of those with a large current meta share, relevant targets include Cori-Steel Cutter, Grim Monolith, Ajani, Nacatl Pariah, Animate Dead and Up the Beanstalk.

<mtg-cards names="Assassin's Trophy"></mtg-cards>
Gifting your opponents a basic lands is at odds with the Daze-Wasteland angle but it's extremely flexible as it can hit nonlands as well and many decks with 1-2 basic lands will fetch for those against you, sometimes negating the downside.

### Graveyard Hate
<mtg-cards names="Grafdigger's Cage|Nihil Spellbomb|Faerie Macabre|Ghost Vacuum|Unlicensed Hearse"></mtg-cards>

|                     | T | stops Oops completely | side benefits and comments  | counter play                                     | best against |
|---------------------|------|-----------------------|-----------------------------|-------------------------------------------------|--------------|
| Leyline of the Void | 0    | yes                   | Great vs Dredge but rarely played in Tempo because we can't realistically cantrip into it| enchantment removal, bounce      | Dredge, Oops |
| Faerie Macabre      | 0    | no                    | Can be found with Barrowgoyf, combat trick for Nethergoyf, the only card that does not care about Teferi. Great when the top graveyard decks are also playing countermagic. Also can't be hit by Pact of Negation from Oops. | discard, Stifle                | UB Reanimator, Cephalid Breakfast, Oops |
| Surgical Extraction | 0    | no                    | Also good against Life from the Loam and Uro, combat trick for Nethergoyf, in rare cases discard and win condition library removal. Can be bought back by Tamiyo. Information about the opponent's deck.| discard, countermagic                         | Lands, Oops |
| Nihil Spellbomb     | 1    | depends               | Cantrips. Great buff to Nethergoyf. Great support to kill opposing Dragon's Rage Channeler's and Nethergoyfs. Can prevent Murktide Regent or grow your own. Nonbo with Null Rod. Can replace Mishra's Bauble mainboard in heavy graveyard metas.  | EE on 1, artifact removal, bounce, countermagic | Tempo (UB, UR) and Hybrid (Cephalid Breakfast, UB Tempo Reanimator, ...) |
| Grafdigger's Cage   | 1    | yes                   | Stops Green Sun's Zenith, Echo of Eons and Mystic Forge but not Living End and Beseech the Mirror! Also prevents them from reanimating out of your own graveyard but also stops your own Nethergoyf from coming back. | EE on 1, artifact removal, bounce, countermagic | Cradle Control, Storm, Elves, Mystic Forge |
| Ghost Vacuum        | 1    | no                    | Win condition in the rare case you get to 6 mana. Often prevents Delirium and Murktide Regent.                                                                                                       | EE on 1, artifact removal, bounce, countermagic | Tempo and Hybrid
| Unlicensed Hearse   | 2    | no                    | Can eventually attack and block so you don't risk overboarding against hybrid decks. Almost always prevents Delirium and Murktide Regent. 2 CMC is a lot though.                                                               | artifact removal, bounce, countermagic          | Tempo and Hybrid
| Dauthi Voidwalker   | 2    | yes                   | Also a clock and can use their opponent's cards against them. Keeps Dragon's Rage Channeler and Nethergoyf small and prevents Murktide Regent if played early enough.                                   | creature removal, bounce, countermagic          | Tempo and Hybrid

* Grafdigger's Cage: Graveyard hate that also hits Green Sun's Zenith and Natural Order like Elves, 5c Zenith, Nadu Zenith, Cradle Control (except Grist). I don't like it that much against UB Reanimator because it gets hit by both Brazen Borrower and Keg/Explosives/Sylex, and we can't kill them quickly, so as long as UB Reanimator is >20% of the meta and GSZ decks have a low play rate I'd rather play one of the other options. It's also one of the few cards that completely shuts down
* Nihil Spellbomb: Mostly played in the main deck because it replaces itself and pumps Nethergoyf but you could also put it in the side.

#### Not Recommended Sideboard Cards

<mtg-cards names="Winter Orb|Winter Moon|Emrakul, the Aeons Torn|Court of Cunning|Court of Locthwain|Liliana of the Veil"></mtg-cards>

As someone who experiments a lot with off meta sideboard cards I want to tell you what doesn't work to make future exploration easier.

<mtg-cards names="Winter Orb|Winter Moon"></mtg-cards>

<mtg-cite name="Eco">
Winter Orb used to see play out of aggressive daze decks to force the opponent to play on your terms while you attack them with a Delver. These days, Blue/Black Tempo is closer to a Midrange deck and can't take advantage of it - mainly due to Tamiyo's clues and 3-drops.
Winter Moon is interesting but very unreliable between opposing basics, Mox Diamond and your own need to fetch duals I'm certain games. Add in the fact that multiple Boseijus see play, and you end up with a very temporary false sense of security against Lands.
</mtg-cite>

* Emrakul or any other shuffle Eldrazi: I tried this out after I played against 2 Painter opponents in the same league and then didn't face any for the next three leagues…
* Court of Cunning: Former anti-control card but probably not needed anymore after Kaito.
When Pyroblast was popular I tried Court of Locthwain and Ravenloft Adventurer for 3 leagues but they never did anything and the Adventurer even lost me a game where my opponent just Pyrogoyfed my creature and won with the initiative.
* Liliana of the Veil: Not powerful enough anymore.

## Strategy and Tactics

### Bluffing

<mtg-todo></mtg-todo>

Bluffing is an advanced tactic that you should only focus on once the basics are mastered, which is one of the reasons why I prefer [mastering a single deck over "meta slaving"](#deck-specialist-vs-meta-slave).
Its also helpful to know your opponent's decklist, game plan and tendencies.

A successful bluff has at least three components:
(1) The apparent positive reward (the "juiciness") and information deficit from the opponent's POV in choosing the play that you want them to or the other way around the apparent danger for them in not choosing it,
otherwise they won't fall for it.
(2) Your benefit in them making the play, otherwise there is no point even if they fall for it.
(3) Your plays telling a story consistent with the bluff, otherwise they will recognize it.

You might add the need of giving up something (even if it's just mental capacity and MTGO time), else it's just a good play and not technically a bluff, but that is arguing over semantics, not practicality.
In the following examples please pause reading after each question and think through them yourself before looking at the answer.

TODO: hide answer in HTML (details tag?) while presenting it in printing mode (upside down or vertical space?)

#### Daze
Representing a Daze (or Force) you don't have is probably first on your mind, but mostly cost-free and thus more off a "good play" unless on MTGO where you pay a cost in your timer,
forcing you to sacrifice "bluff equity" by "F6ing" (yielding through a turn) when you are low on the clock.
Similarly, you can also signal you don't have interaction by F6ing if you know you won't be Dazing anyway, for example in a Tempo mirror if they can only play a single mana threat that you have covered anyway.
Experts like ecobaronen may also shuffle away a critical Daze revealed by an earlier Thoughtseize under the assumption that the opponent will still respect it,
or take a two drop with Thoughtseize hoping that the opponent will be too scared to cast their three drop into your assumed Daze, but the consequences of such a bluff backfiring are too high for my personal taste.

#### Phantom Kaito
Kaito is already a sneaky ninja but he can do his magic even when not in your hand!
Assume you have Barrowgoyf as your one card in hand and an Orc Army and three Underground Seas in play against UW Control with three Tundras in play and a single card in hand.
What do you do, (A) play Barrowgoyf or (B) attack first? Is there an opportunity for a bluff?

Answer: You obviously attack with the Orc Army first because the opponent might have Swords to Plowshares, placing them in a bind:
If they let the token through and you have Kaito in hand, they most probably lose the game (component 1).
If they use Swords to Plowshares on the token, you can slam Barrowgoyf in your second main, they probably also lose the game unless they topdeck an answer immediately (component 2).
As noted above, this is not yet a bluff because there is never a reason to play Barrowgoyf in the first main, whether you have Kaito or not and you don't invest anything in it, making it "just the correct play" all of the time.
You could sell it (component 3) a little bit in paper by going through the phases very meticulously, asking the opponent repeatedly like "are we in the block step?", "no response, are you sure?" or "move to blocks, any response?" so that the possibility of Kaito gets more real in their head,
however I would establish clear communication about specific combat phases even if I actually had Kaito in hand as well, because the aim of Magic is not to "gotcha" your opponents on technicalities.
On MTGO however I often tap two or three lands in the attack step, immediately undoing it to signal "oopsie, I'm a newbie and thought Ninjutsu works in the attack step" which did the trick once.
The opponent even asked me about it after the game and couldn't believe I didn't have it at that time.

If we modify this scenario slightly by replacing the third Underground Sea with a fetch land, we can make it a "real" bluff by fetching in the block step;
We pay a slight cost (one less life earlier, one less shuffle effect and revolt source) but sell the story (3) much better and the potential outcome is huge.

If you are like me inexperienced and uncomfortable with the idea of bluffing, body language, tells and so on,
you can also just view it as limiting the opponent's information and forcing them to account for eventualities that they otherwise wouldn't have to.
You pay a slight in game cost to make the game very difficult for the opponent, thus buying a large increase in percentage points of the opponent making the wrong play given their information.
Of course they may also just have a land in hand, buying the signal of Swords to Plowshares at the cost of a land drop.

#### No Land Drop into Daze
At a recent paper tournament vs UR Tempo, I had a perfect opening on the play G1 including Tamiyo, two lands, two Brainstorms and a Daze.
While that hand after the T1 Tamiyo would probably have won anyway, I cemented the win as early as T2 by casting the first Brainstorm before the second land drop second main after attacking.
This bluff scores very high on category 1 as it represents both a high reward (Tamiyo flip) and a critical weakness (cantripping to find the second land).
If they fall for it and Daze the first Brainstorm, they are two lands behind and almost surely dead to the Tamiyo flip + clue crack + Daze (category 2).
Not playing the land tells the story consistent with the bluff (category 3) and it worked exactly as planned, leading to a quick ultimate few turns later.

#### Best Land First
This one is quite niche and mostly relegated to tempo mirrors vs experienced players, who base their decisions on whether to go for a risky early Wasteland on optimal land sequencing,
assuming the matchup is not about edge cases like Stifle, Surgical or Pithing Needle.
For example if we have an Underground Sea, a Polluted Delta and a Tamiyo in our opener, it does not make sense to play Polluted Delta, fetch Underground Sea and play Tamiyo.
If we start with Underground Sea into Tamiyo instead (assuming we don't want to go for basics), we leave the much more flexible Polluted Delta in hand,
which can shuffle after a brainstorm, enable revolt and fetch basic Swamp or Island as well.
Similarly, if our starting hand contains Marsh Flats and Polluted Delta, using the Marsh Flats first preserves the option to fetch any of our basics later, while Marsh Flats can only give us a swamp.
Following all this, an on the play T1 Polluted Delta into Underground Sea + Tamiyo signals that we do not have Underground Sea and any different fetch land in our hand, which makes a risky on the draw Wasteland more attractive for our opponent.
If our hand is land heavy and we want to get wastelanded, making the "wrong" land drop can be an option with few downsides.
If our hand contains a Polluted Delta, a basic Island or Swamp and the opposite off color fetch, the off color fetch is nearly equivalent to the Polluted Delta, making it less of a bluff and more of a "always do this good play" situation (playing the basic first is of course also an option).

#### Unused Land Drop


#### Ponder No-Shuffle

See the [Cephalid Breakfast matchup section](#the-ponder-no-shuffle-bluff).

####
#### Murktide

TODO: fetch first main to pretend murk against Nihil
<mtg-todo></mtg-todo>


<mtg-todo></mtg-todo>

#### The Clue Cache


### Inducing Moves
Inducing moves are a high level Go (board game) concept for situations in which negative consequences don't stack,
which makes a normally slightly negatively valued forcing play slightly positive by offsetting the penalty.
To give a real life example for non-Go-players: You wouldn't normally let your children draw all over the walls, because then you would need to repaint them.
However if want to repaint them tomorrow anyway you can let them loose: repainting a wall that's already dirty won't be much harder if there are a few drawings on them.
Transferring this concept to UB Tempo could look like this:
* If you need to Fatal Push the opponent's large Orc Army anyway and it doesn't endanger your creatures or planeswalkers, you might as well cast your cantrips beforehand and only take the 1 to 3 face damage.
* Similarly, if an Orc Army chump blocks your Nether- or Barrowgoyf, that can be a great time to crack a clue as well.
* Getting Wastelanded on your Wasteland with no duals for the opponent? Might as well waste their fetch in response, limiting later options.

### Bauble trigger
In paper, I represent bauble triggers with blank cards to not forget them.

### Early game
In most matchups, Tamiyo is the best T1 play in a vacuum while Nethergoyf can also be good on T2 because it doesn't do much dmg T2.
However because Tamiyo is so strong in fair blue mirrors, it can often be better start with something else like Thoughtseize to clear away a removal spell or Ponder for a Brainstorm or Daze so that you can protect Tamiyo better.
Also sometimes a t1 Nethergoyf can die to damage line bolt or Bowmasters.
Bowmasters t2 is good against decks that don't have their own Bowmasters. Ideal curve is Tamiyo Bowmasters Kaito.
Against combo you need to know the earliest they can reasonably win so e.g. vs oops you can never tap out for Tamiyo but vs sneak show them T1 combo is improbable so T1 Tamiyo is good.

### Late game
For a Tempo deck you have a surprisingly good end game when Tamiyo and Kaito draw you extra cards which against some decks let's you just out control them once you stem the initial onslaught.

### Clock Management

<mtg-cite name="Eco">
Playing fast is important because it lets you slow down and take your time with hard, game-deciding decisions.
Practice your Ponders, land drops, short cuts and using F6 at strategic moments where you don't give up bluff equity.
It's the same in paper; play fast (and make your opponent play fast as well using the judge) from turn 1 of the game.
We should not cheat with slow play and then when game two finishes with 8 minutes on the clock start playing fast there.
</mtg-cite>

## General Deck Advice

Traditionally you would wait with your spells to get the best result, e.g. wait if you really need to push an opponents creature or something else comes.
However this deck is quite mana hungry with all the cards you draw and the clues to crack, so it may often be correct to be quite liberal with your spells to maximize mana efficiency.
Even if you don't suspect your opponent is on nonbasic land hate it is often almost free to get basic swamp and basic island so always consider this even if you think it unlikely.
A great game plan of this deck is to stick an early Tamiyo and then protect it and disrupt the opponent with Wasteland, Force, Daze and removal.
Nethergoyf doesn't really fit that plan but it is the only card that really does damage early which can actually end the game reasonably fast other than Murktide which comes later.
This deck is super fun but is also hard to play, you need a lot of practice and care not to timeout, it is much more value focused and slower than Delver.

<mtg-cite name="Minyafriend">
I do not agree to liberally fetch basics.
It hinders your ability to double spell and makes Wasteland much better late in the game.
Basics are a trap in this deck but a necessary evil due to Blood Moon.
If you play Harbinger, then you have to consider the Swamp at some point.
This is thinking that deserves nuance but I think more often than not we are hurting ourselves with fetching basics.
Wasteland is often more important as a mana source for clues than to pick off an opponent's land, we want to draw clues and Ninjutsu Kaitos and cast Barrowgoyfs.
Wastelanding can open ourselves up to Daze, wastelanding can seriously harm our progression.
I need to smell blood or have good information to blindly wasteland the opponent.
</mtg-cite>

### Own Card Guide
<mtg-todo></mtg-todo>
<mtg-cards names="Nethergoyf|Fatal Push|Shoot the Sheriff|Go for the Throat"></mtg-cards>



## Opponent Card Guide

### Gaea's Cradle
<mtg-card name="Gaea's Cradle"></mtg-card>

Sometimes they have a dual land and a Gaea's Cradle in play and you have to consider which to Wasteland, don't always automatically kill Cradle as you might be able to mana screw them completely if they have no land in hand, though it is dangerous against decks with a lot of one drop creatures like Elves.

### Urza's Saga
<mtg-card name="Urza's Saga"></mtg-card>
Before the rules change, I almost always brought Harbingers of the Sea against Saga decks because having a 3 mana 2/2 that kills a Saga and does more later was really strong on it's own as long as you remembered to fetch basic swamp beforehand.
Since the rules change, Harbinger may even backfire when Saga is at 2 counters already, as you now have to fend of another construct token each turn, so I don't bring it in against lightly colored Saga decks like Black Saga Storm anymore.
You can Wasteland it with the first trigger on the stack so they never get mana.
You can Consign to Memory any of the chapter abilities but not the activated one to create a token.
You can even replicate Consign in case they have Forces or to suppress multiple chapter abilities, outside of Exploration that is usually one second chapter and one third chapter ability.

### Crop Rotation
<mtg-card name="Crop Rotation"></mtg-card>
Most of the time it's correct to force it.
Wasteland on the opponents turn if you have FoN in hand, even if they have no mana, they may play Elvish Spirit Guide.

### Timing Guide

* Bowmaster their Bowmaster
* Fetch in response to fetch against Stifle
* Daze Wasteland trick


## Play Patterns

### Shrinking and Growing Creatures

<mtg-cards names="Nethergoyf|Barrowgoyf|Murktide Regent|Nihil Spellbomb|Dragon's Rage Channeler|Tamiyo, Inquisitive Student|Orcish Bowmasters|Undercity Sewers"></mtg-cards>

Both UB tempo and many other meta decks have lots of variable-sized creatures, mostly related to card types in the graveyard.

Examples:

* Nihil Spellbomb + Orcish Bowmasters kills Nethergoyf
* Nihil Spellbomb + Murktide Regent + Orcish Bowmasters kills Barrowgoyf
* Nihil Spellbomb + ground blocker kills a formerly delirious Dragon's Rage Channeler
* grow Murktide with second Murktide, Nihil Spellbomb, Faerie Macabre or Tamiyo -3

Undercity Sewers can be a hail Mary to hope for a favorable flip or you may even guarantee it with a Brainstorm.

-> insert pictures here

### Threats First or Later

<mtg-cards names="Thoughtseize|Tamiyo, Inquisitive Student|Ponder|Nethergoyf"></mtg-cards>

If you come from a control background you probably prefer to set up with cantrips early but early threats can snowball the game much better, especially Tamiyo.
Of course this heavily depends on the matchup, for example vs Oops your best T1 play is Nihil Spellbomb and your second best is Thoughtseize.
If you are on a single blue source, think about how probable it is that you get Wastelanded depending on what the opponent shows you.
Orcish Bowmasters are often better later in Bowmaster mirrors but against decks with no removal like Show and Tell main phasing it as early as possible is often good.

## Paper Tournament Prep

* clue tokens, army token
* pen and paper
* printed sideboard guide (even after 1000+ matches I forget stuff)
* dice
* inner + outer sleeves
* decklist


## Body and Mind


### Burnout and Tilt

Assuming you are not a professional, no one is forcing you to play Magic.
If you stop having fun or get overly frustrated over losses or the state of the format, just do something else for a while, Magic will always be there for you when you come back.
You aren't a machine, it's OK to get emotional, just not to take out your frustrations on others.
To give a personal example, after getting frustrated by a long streak on missing top 8 in paper events despite extensive training and preparations, while others seemingly always make it easily,
I have taken a rare step back from Magic in June and July 2026, missing the Fantasticar meta almost entirely until it was banned,
instead enjoying bike rides and now we are on summer holidays anyway with mostly no internet.
Right now I'm lying in a hammock in the forest next to my in-law's garden house after making pancakes for 11 people,
listening to the birds and the breeze going through the trees with my laptop, writing on this guide.
Slowly the passion is coming back and I'm already looking forward to playing again end of July.

### Deck Specialist vs "Meta Slave"

I'm always amazed by how much the online meta shifts each week, meaning the individual players must switch decks a lot.
I used do this as well, in extreme cases even bringing two decks to a tournament and getting mentally exhausted before the event even started by trying to predict the best one for the local meta,
My transformative experience was trying to switch from UB Tempo to "DDFT" (Doomsday Frog Tamiyo) in preparation for Eternal Weekend 2024 in Prague,
where I felt it was a strong contender due the deck having a great synergy between a very strong quick combo and a grindy fair game plan.
I got around 60% win rate with the deck in the comfort of my home in leagues where I could look up my opponents and take my sweet time to build a pile,
but I got crushed 0-4 in the Eternal Weekend EU 2024 side event after which I frantically tried to assemble an UB Tempo list that night and the next morning.
Thanks to friends I got the deck together minutes before the main event and even survived a deck check but couldn't find Shoot the Sheriff,
causing me to lose to a Masticore from Mystic Forge with a Go for the Throat in hand, but thankfully the Null Rods carried this and the other Forge matchups.
I achieved a personal record large event result of <a href="https://mtgdecks.net/Legacy/dimir-tempo-decklist-by-konrad-hoeffner-2298804">7-3-1 (ID)</a> due to being so experienced and comfortable with the deck to carry me through a wide variety of stressful situations.
Now I always play UB Tempo at a competitive event and just have to decide about variation (with or without Nethergoyf) and a few flex slots, which conserves a lot of mental energy and lets me rely on experience from more than 1000 matches.
If you aren't a pro player who plays all day I would recommend you to do the same after an initial deck finding phase, as the gain in experience outweighs any percentage points you may or may not have in the current meta.
This is also a great selling point for the deck as contrary to some linear decks like Elves or Dredge it can't be shut down as easily if it has a large meta presence or even as splash damage from other popular decks with similar weaknesses.

<!--
### Unproductive Thoughts

### Confidence and Judge Calls
-->



### Breakfast, not Fasting

<!--The deck is grindy and decision heavy, often I finish a match seconds before the next one starts, with little time to eat or rest.-->
Complex carbohydrates (dark bread, oatmeal) are great as they burn slowly and fuel your brain for many hours.
Even if you are used to interval fasting like the common 16 hours fasting / 8 hours eating 12 to 8 p.m. schedule, I strongly recommend making an exception for paper tournaments.
A fasted light physical workout can be fine, as it suppresses hunger and stimulates your muscles to burn fat.
On sedentary nonstop stressful mental activity on the other hand, your brain burns through a lot of glucose; fasting risks your blood sugar running low, leading to dizziness, jitters and sudden hunger spikes.
In that case, eat a mix of simple and complex carbs as soon as possible but better not let that happen in the first place.
You don't have to eat the moment you wake up but I would advise eating at least shortly before the tournament.

Avoid fatty foods (nuts, bacon...), as they slow down digestion and make you tired, especially if you achieve a lunch break and eat a big meal.
During the tournament you can add a bit of simple carbs like bananas or mashed fruits.
Keep a water bottle at the side of your backpack and drink regularly but not so much that you need bathroom breaks during the matches.
Coffee is fine if you are used to it but I would drink it closer to the tournament instead of first thing in the morning.

After the tournament is a great time for a full meal with lots of protein, fiber, some fats and so on, so you don't get home with a big calorie deficit at night,
causing you to eat half the kitchen and making you unable to sleep.
Unfortunately there is often mostly fast food available near a tournament venue so it can pay off to look for a place in advance.

### Sleep
I envy you if you can sleep in the car or train, but otherwise it's very important to go to bed early to get ideally 8 hours but at least 7 hours of sleep the two nights before the tournament (unless you are a teenager, then you can probably sleep 5 hours, eat at McDonald's and be fine).
Putting the phone in silent mode and putting it away can help but I once turned it off completely which disabled my alarm, causing me miss the event entirely.

### Prepare Early
Common advice is to not learn anything the day before an exam, so your mind is rested.
I have been guilty way too often of stressing out over the last sideboard slot on the way to the event or even bringing multiple decks, frantically worrying which one is best in the given meta.
... TODO: finish ...Don't worry about that last sideboard slot and aim to have your 75 finished and packed two days before the event, getting enough sleep is worth way more.

### Exercise
My work day starts in the afterglow of a nice cycle ride through the forest; sitting in a car or train and then sitting down again for many hours to play Magic makes me uncomfortable.
What I found helpful is moving more the day before and also slipping in a little bit of activity in the morning of the tournament, e.g. jogging and walking to the train station instead of using the tram.

## Matchups

### Overview
The deck is generally good against linear combo and red-based tempo decks but struggles against bigger fair decks.
Some weaknesses can be addressed with sideboarding but not all at the same time.

#### Good Matchups
<mtg-cards names="Questing Druid // Seek the Beast|Sneak Attack|Balustrade Spy|Necrodominance|High Tide|Glistener Elf|Crashing Footfalls|Doomsday"></mtg-cards>

#### Even
<mtg-cards names="Cori-Steel Cutter|Atraxa, Grand Unifier|Blood Moon|Cephalid Illusionist|Allosaurus Shepherd|Golgari Grave-Troll|Painter's Servant|Omniscience"></mtg-cards>

#### Bad
<mtg-cards names="Ajani, Nacatl Pariah|Goblin Lackey|Flickerwisp|Gaea's Cradle|Mystic Forge|Cloudpost|Smallpox|Phyrexian Dreadnought|Mox Diamond|Dark Depths|Tendrils of Agony|Teferi, Time Raveler|Flame of Anor|Kolaghan's Command"></mtg-cards>
<!-- control -->
<!--bant control-->

### Tempo Decks

As tempo decks are played a lot, our sideboard should have enough cards to bring in that trade one for one in those grind fests.
The easiest way to achieve that is number of Thoughtseize + Forces main = number of BEB + removal + creatures side (not counting Harbinger).
The reason for the Thoughtseize-BEB switch is that DRC + Bolt kill you quickly.
You have a great tempo matchup as you can remove almost anything, only Murktide, Counterbalance and Kaito can be difficult to handle.

Update: UR variants using Cori-Steel Cutter instead of Delver are much more even and Thoughtseize is better there.

#### Sideboarding Philosophies: Grind vs Snowball

I am following Ecobaronens late game focused approach of boarding out FoW and shaving Daze/Thoughtseize, so that we have lots of live draws after an early war of attrition.
Note that there are also very successful tempo players that focus on an early game snowball instead, which is very well possible with cards like Delver of Secrets, Cori-Steel Cutter, Tamiyo, Murktide and Kaito.
Those players tend to leave in some or all FoW and Daze depending on play/draw.
If you are facing one of those players, adapt accordingly.

#### Priorities

* achieve a stable mana base and disrupt theirs
* put as many threats on the board as you can (there are almost never board wipes) and handle their threats

### Black Daze including the mirror

#### Are you playing against Reanimator, Tempo or Doomsday?

If you see generic UB cards, assume UB Reanimator due to higher play rate until you see Nethergoyf, Kaito or main deck Nihil Spellbomb, most of the other cards are unfortunately shared between both decks.
It's sometimes hard to know whether you are versing the mirror or UB Reanimator even after G1 unless you see Nethergoyf, Kaito or mainboard Fatal Push (UB Tempo) or Entomb, Reanimate, Atraxa, Archon of Cruelty or Animate Dead (UB Reanimator).
The second Undercity Sewers is also an indicator but not always.
When in doubt, it's better to assume Reanimator if you aren't sure because it is played so often but I would not shave on Fatal Push then.
Due to its low play rate, I wouldn't assume Doomsday unless facing a known Doomsday player.


Quick Tips:
Don't forget about Kaito!
For example you should always block Tamiyo if you can if they have UBx available.
It's very hard to remove for UB except with combat damage, so get creatures on the board quickly.


### UB Tempo Mirror

<youtube-video id="rvXujBKWM6g" t="4394"></youtube-video>
<youtube-video id="a4blaLDSMNA"></youtube-video>

Luke:

#### Sideboarding
Thankfully, the sideboard plan for the mirror is straightforward and intuitive.

##### Out
<mtg-card name="Force of Will"></mtg-card>

-4 Force of Will.

In the mirror, we share most cards with our opponent, depending on whether they have elected to configure their deck around Dauthi Voidwalker or Nethergoyf. There are no "unfair" or "win the game on the spot" combos out of the UB Tempo deck, so the resulting matches are attrition style, back and forth games. Force of Will is a liability due to the requirement of exiling one of our other cards. We will replace them with cards that deal with threats after they have hit the board, as well as some additional threats of our own.

##### In
+2 Barrowgoyf
+2 Removal.

<mtg-cards names="Barrowgoyf"></mtg-cards>
Barrowgoyf has been discussed at length in this guide, and I will address its merits again shortly.

<a href="#removal-1">Removal discussion in the UB mirror context has been moved here.</a>

### UB Ninjas
<mtg-todo></mtg-todo>
<youtube-video id="V1lHxege1h0" t="33"></youtube-video>

### Red Daze decks including actual Delver

TODO: tie this in together with the variants below, it may not be clear to the audience that this is the super category and below are the variations

The most aggressive variants, focus on survival first.
In: BEB, removal and creatures
Out: Force of Negation, Force of Will, Thoughtseize, Daze

<mtg-cards names="Dragon's Rage Channeler|Lightning Bolt|Daze"></mtg-cards>

<mtg-cite name="Minyafriend">
Be aware Stifle is a thing.
In: blasts, removal, Goyfs
Out: FoW, Thoughtseize
</mtg-cite>

<mtg-cite name="Eco">
Black Daze vs. Red Daze is a cool matchup where they fold to a lot of your cards.
Play the matchup some more, and you'll win more games for sure.
Focus on stopping aggression and accepting Daze instead of falling behind too much.
Sometimes we can respect Daze, but if you respect it too much, you will get run over.
Build basics if possible.
</mtg-cite>

#### Sideboarding

##### In
<mtg-cards names="Hydroblast|Blue Elemental Blast|Barrowgoyf|Sheoldred's Edict|Engineered Explosives|Mystical Dispute|Nihil Spellbomb"></mtg-cards>

##### Out
<mtg-cards names="Force of Will|Force of Negation|Thoughtseize|Daze"></mtg-cards>

On the play you can keep Daze in and on the draw Thoughtseize.
If you have so many good cards to bring in that you would board out all of countermagic and Thoughtseize, it may be get too clunky.
In that case you may have to shave a Kaito or two to not get overrun early especially if they are on Cutter.

### RUG Druid

<mtg-cards names="Delver of Secrets|Questing Druid // Seek the Beast"></mtg-cards>

Before Cutter was printed, this was the main red variation and a good matchup for UB as you can kill all their threats one-for-one and outvalue their Druids.
If you can kill an unflipped Delver or a non-delirious Dragon's Rage Channeler with Orcish Bowmaster you should be miles ahead, but that is easier said then done, so don't all-in on that as you are already favored most of the time.
Barrowgoyf is extremely hard to handle for them.

Your Nihil Spellbomb timing is very important here:
If they have a delirious Dragon's Rage Channeler then using it in the attack step can be used to chump block it with a Nethergoyf or an Orc Army token.
However a resolved Murktide is often a huge problem for you and once it is in play the Spellbomb may even grow it, so you may have to use it earlier.
Taking away Delirium can also be useful to save your creatures from Unholy Heat.

<youtube-video id="X17fCga0pWE" t="1378" ></youtube-video>
<youtube-video id="8Bn3nKYBz0s"></youtube-video><!--Review of BeExcellent on UB Tempo vs RUG Delver-->

### UR Cutter
<mtg-cards names="Cori-Steel Cutter|Mishra's Bauble"></mtg-cards>

A matchup that is favored according to other tempo players but I struggle with a lot, as Cori-Steel Cutter can quickly take over a game and Murktide Regent can also be difficult to answer for us, while they have Pyroblast for our Murktides.
Stopping the Cutter is a priority because it snowballs out of control quickly and if they get a second one they often one-shot you even from close to 20 life.
Beware of their combat tricks as they can get lots of prowess triggers and even give Murktide Regent haste by equipping the Cutter.
Engineered Explosives may be necessary to survive long enough to stabilize with a Barrowgoyf.
On the draw you may have to cut one Kaito and you also may need to keep in some Forces even though they are bad against Pyroblast because the Cutter is so deadly and produces multiple threats.

<youtube-video id="1CWAQ_oUBBw"></youtube-video>
<youtube-video id="r_pYbcq92_c" t="5810"></youtube-video>

#### Sideboarding
See general sideboarding vs Red Daze decks above but you can also bring in cards that deal with Cutter and/or the tokens (which are white Monks).

<mtg-cards names="Engineered Explosives|Dread of Night"></mtg-cards>

With the Eternal Weekend 25 stock list I would board like this on the play:

Out (10): 4 FoW, 3 Thoughtseize, 3 Daze
In (10): 2 Barrowgoyf, 2 Edict, 1 Mystical Dispute, 1 EE, 1 Nihil Spellbomb, 2 Hydroblast, 1 Bowmaster

With this strategy you have a strong late game with great top decks but you need to play tight and hit your land drops to not die early.
Mulliganing hands with only one colored mana source with no cantrip may be necessary as you don't have free countermagic to bridge you over.
On the draw, bring out 1-2 Kaito and keep 1-2 FoW/Thoughtseize/Daze in, I'm not sure which ones, to not get overrun early.

### UW Tempo (Azorius Blink)
<mtg-cards names="Phelia, Exuberant Shepherd|Quantum Riddler|Stifle|Tamiyo, Inquisitive Student|Swords to Plowshares"></mtg-cards>

#### Their Gameplan

##### Mana Denial
<mtg-cards names="Stifle|Wasteland"></mtg-cards>
Be very careful with our early mana development or they can just Stifle+Wasteland us out of the game.
Don't forget that they can also Stifle our Wasteland which can throw us far behind as well.

##### Phelia + Riddler
<mtg-cards names="Phelia, Exuberant Shepherd|Quantum Riddler"></mtg-cards>
Congratulations, you survived the early game!


Despite being in the UW control colors, this is more of a tempo/midrange deck with lots of creatures and a heavy mana denial package of Daze, Wasteland and Stifle.
You should sideboard accordingly: keep and board creatures and removal in, Forces out.
Since Flow State and with two Snuff Outs the matchup is not that bad.
For example if they T1 play a blue source and pass, be very careful of playing around Stifle.
Similar to UW Stiflenought, they have the blink/Stifle synergies but to a lesser extent, with Quantum Riddler being their only Stifle payoff.
There are other good flicker targets like Tamiyo, Teferi and your Murktide but if you are sufficiently ahead you can often survive that, so Phelia is not always an immediate must-kill target.

Post sideboard they sometimes have Rest in Peace which wasn't great vs Tempo in the past but since Flow State largely replaced Kaito can put us almost out of win conditions, so if you see that G2 it may make sense to board out the Nethergoyfs, although you don't usually have many good other cards to bring in.
If the other decks ever catch on and try to punish our increased graveyard reliance, it may make sense play at least one copy of Kaito again.
They can also bring in one or two copies of Wrath of the Skies but don't overrespect that because intentionally limiting your board presence can give them too much of a comeback potential and Quantum Riddler makes their late game extremely strong, undoing your earlier Thoughtseizing, so getting them low with Nethergoyf beats and finishing them off with Bowmasters is a better strategy than just controlling their hand and keeping the game even.
However if you know or suspect a removal heavy hand, playing creatures into their removal is also not helpful, in which case just chaining Flow States first can be a great way to win the resource battle.
If you have Nihil Spellbomb available and they don't bring in Rest in Peace G2 then you can bring in Nihil Spellbomb G3 as it makes Murktide and Tamiyo weaker, but only consider it you have nothing better.

### Stiflenought

<youtube-video id="rvXujBKWM6g" t="12" ></youtube-video>
<mtg-cards names="Phyrexian Dreadnought|Nulldrifter|Doorkeeper Thrull|Stifle|Torpor Orb|Dress Down|Swords to Plowshares|Urza's Saga|Tamiyo, Inquisitive Student"></mtg-cards>

Tempo/Control hybrid like us, but with higher ceiling (12/12 Dreadnought vs Nethergoyf), lower ceiling (Torpor Orb vs Nethergoyf), better removal and mana denial (often Stifle, sometimes Back to Basics).
The deck has a low play rate and lots of variation (sometimes mono blue, sometimes Ancient Tomb + Stock Up, sometimes splash red for Pyroblast) so adapt to what you see, for example they may have Murktide Regent, Abhorrent Oculus or Curie, Emergent Intelligence.
Our primary game plan is to establish our mana against Stifle + Wasteland + potentially Back to Basics, prevent them from assembling one of their many A+B synergies, destroy Urza's Saga and establish a card advantage engine such as Tamiyo, Flow State or Kaito if you still play it.
They have a lot of counterplay to Tamiyo in both forms with Swords, Prismatic Ending/Erode, Dress Down, Stifle, Karakas and sometimes postboard Pyroblast so it's important to play around those if you can and often better to cash in card advantage early rather then going for an all-in ultimate.
Beating them down with just Nethergoyf, Murktide or Barrowgoyf alongside Daze and Wasteland can also work but is unreliable against all their cheap removal and basic lands.
We are well equipped to deal with the Dreadnoughts with Fatal Push, Snuff Out, Brazen, Kaito tap, postboard Consign and basically any removal that isn't Go for the Throat.
Sheoldred's Edict can fail if they have the Doorkeeper Thrull alongside it but if you can kill the Thrull with the Dreadnought on the stack you can get a nice two-for-one blowout.
You won't get the blowout with Edict against Urza's Saga final ability on the stack because they can just get a skateboard instead but it's still worth it because afterwards they would just sacrifice the Thrull.
The matchup is relatively even because they are still a basic land heavy Swords to Plowshares + Prismatic Ending (now Erode?) deck which is always a good place to be vs Tempo and they can grind us out with Nulldrifter, Tamiyo and Urza's Saga.

Postboard we take out Daze as the game goes long and they spells are cheap and bring in Consign to Memory (Dreadnought, Nulldrifter has devoid, Urza's Saga in a pinch), removal and Barrowgoyfs.
The other cuts are very hard to decide, if I suspect Rest in Peace I may cut Nethergoyf + Bauble.

#### Rules Interactions

* Murktide Regent enters with counters against Torpor Orb and Doorkeeper Thrull because it is not a trigger but enters as a 3/3 against Dress Down, the second ability gets prevented by all of that however because it is a triggered ability.
* Dress Down can't stop Kaito from entering with counters because it enters as a Planeswalker and will not become a creature while DD is on the battlefield but it will temporarily remove the loyalty abilities. Kaito only has hexproof if it enters after the Dress Down.

### UB Reanimator

<mtg-cards names="Reanimate|Careful Study|Tainted Indulgence|Atraxa, Grand Unifier|Archon of Cruelty|Tamiyo, Inquisitive Student"></mtg-cards>

The formerly most played and strongest deck took several of bans over multiple years including Grief, Frog and Troll of Khazad-dûm.
It used to be a tempo combo hybrid that puts you in constant danger from two angles:
If you keep or even mulligan to a hand with grave hate and Force of Will, they could just out-tempo you with Tamiyo, Orcish Bowmasters, Murktide Regent, Brazen Borrower or Barrowgoyf.
If you have threats and removal they would just reanimate a Fattie and against tempo the game is mostly over if a single Fattie hits the battlefield.
However since the Entomb ban, the tempo part of the deck is much weaker, especially before sideboarding, as they now have to run a lot more Reanimate targets.
Thus you should treat it more like a real combo deck now and prioritize not dying to their combo and your tempo plan will most likely win against theirs.
Very skill testing but good matchup for us even though we don't run Nihil Spellbomb in the main deck anymore, but you need to be super aware of when you are shields down e.g. vs Daze and when you are safe to apply pressure.
They may have a sideboard juke to trim on the combo and board in more creatures like Barrowgoyf, Orcish Bowmasters, Dauthi Voidwalkers, Fatal Push and more copies of Brazen Borrower and Bitter Triumph.
However then they are just a worse tempo deck than you are so it's probably best for them to not juke, unless they expect you to over-prepare for the reanimation plan.

Before the Grief ban, graveyard hate from hand was bad due to Grief but I often get my Grafdigger's Cage bounced by Brazen Borrower or killed by Engineered Explosives and lose anyway.
Since the Grief ban your hand is a bit safer so cards like Surgical Extraction and maybe even Faerie Macabre should be better now.

<mtg-cite name="Minyafriend (written before the Entomb ban)">
Identify what kind of UB Reanimator you are playing against.
Do they have push main, Inquisition of Kozilek in the sideboard, they go harder on combo, no midrange plan other than Tamiyo, no Bowmasters?
Are there Murktides and Barrowgoyfs main? Then it's midrange with I-win-button.
Stifles and Murktides main indicate tempo/combo.
Voidwalkers main usually read as UB Reanimator, probably midrange sideboard plan.
Are they a Wasteland version?
Definitely heavily recommend looking up opponents in challenges to see what style they are known for and make decisions accordingly.
This deck has A LOT of options to build around.
I don't recommend siding out Force of Will even with Dauthi Voidwalkers.
</mtg-cite>

#### Videos

<youtube-video id="Evb8f2Vqz0s" t="5705"></youtube-video>
<youtube-video id="Evb8f2Vqz0s" t="4971"></youtube-video>
<youtube-video id="hjrBnyX9j1s"></youtube-video>
<youtube-video id="3r_bdJwb83E"></youtube-video>
<youtube-video id="gILa0Q1G30U"></youtube-video>
<youtube-video id="rvXujBKWM6g" t="2804" ></youtube-video>
<youtube-video id="HzgspkNRJ3E"></youtube-video>
<youtube-video id="X17fCga0pWE" t="1843"></youtube-video>
<youtube-video id="WEhaPr-ua-o" t="1597"></youtube-video>
<youtube-video id="kWIJ3agy-qU" t="295"></youtube-video>
<youtube-video id="w5DLsaJbYyA" t="4882" ></youtube-video>

#### Sideboarding:

##### In

<mtg-cards names="Surgical Extraction|Grafdigger's Cage|Faerie Macabre|Sheoldred's Edict"></mtg-cards>

All graveyard hate (normally I have two in the sideboard).
Don't board in FoN as it's not good against their fair plan and also avoid Consign to Memory, as they probably board out Animate Dead.
You can bring in/keep if mainboard a Barrowgoyf but it's risky if they Thoughtseize/Force/Daze/Push it and then reanimate it.

##### Out

<mtg-cards names="Daze|Wasteland|Fatal Push"></mtg-cards>

Daze, shave Wasteland, maybe 1 Fatal Push if you don't see Voidwalkers but I like to keep all Pushes in.
I used to board out 4 Wasteland but you need the mana against Daze and to crack clues and you want to keep them below 5-6 mana for hardcast FoW, and the Ghost Vacuum in case they being that in.

Alternative 1: INF likes to shave two Nethergoyf on the draw:
<mtg-cite name="_INF" href="https://youtu.be/kWIJ3agy-qU?si=IIAzuHbgJdR40tis&t=407" about="Tempo expert">
Basically, UB Reani shifts to a tempo plan, so we aim to control the board by applying removal spells appropriately. The game tends to slow down, so we're reducing the number of Nethergoyfs, which only serve to attack. (Since the opponent's creatures have evasion, Goyf don't become blockers that stop the board.
</mtg-cite>

Alternative 2: If you have 4 mainboard Dauthi Voidwalker, you can board out Force of Will instead and keep Barrowgoyfs.

### Turbo Reanimator
<mtg-cards names="Unmask|Dark Ritual|Lotus Petal|Cabal Therapy|Faithless Looting|Animate Dead|Reanimate|Griselbrand|Archon of Cruelty|Atraxa, Grand Unifier"></mtg-cards>

In contrast to the slow and steady UB Reanimator, Turbo Reanimator tries to combo as early as turn 1, so you need to adjust your play style accordingly.
While against UB Reanimator starting with a Tamiyo and no interaction in hand is often necessary to not get grinded out, here you are more incentivized to Ponder for interaction first and deploying your threats when you are not immediately in danger of dying.
Nihil Spellbomb is extremely strong in game 1 if you still run it.

<youtube-video id="X17fCga0pWE" t="3785"></youtube-video>
<youtube-video id="ztrR7xJKJFg" t="5135"></youtube-video>

#### Postboard Pivots
<mtg-cards names="Show and Tell|Stronghold Gambit|Witherbloom Apprentice"></mtg-cards>

Because Turbo Reanimator is much more all in and vulnerable to graveyard hate then UB Reanimator, they often do a full or partial juke (pivot) to a different strategy.
Your generic combo hate, like Thoughtseize, Force of Will and Force of Negation, works against most of them so you should still be favored even if you hedge for a pivot that they don't do.
Their splash colors restrict which pivots they have access to:
Blue for Show and Tell, green for Chain of Smog + Witherbloom Apprentice, red for Stronghold Gambit (probably not good against you).
Theoretically they could also pivot to castable non-combo creatures like Barrowgoyf, Orcish Bowmasters, Dauthi Voidwalker and Opposition Agent but I rarely see that.
Eternal Weekend NA also popularized a Doomsday pivot but that is a very specific UB Turbo Reanimator version with Tamiyo, cantrips and Force of Will.

#### Chain of Smog Combo
<mtg-cards names="Witherbloom Apprentice|Chain of Smog|Spoils of the Vault"></mtg-cards>

Often paired with Spoils of the Vault, this two-card combo kills you immediately by draining you for unlimited life points.

<mtg-cards names="Force of Will|Force of Negation|Daze|Chain of Smog"></mtg-cards>

The copy effect is not a trigger that you can Stifle or Consign to Memory but instead happens on resolution.
This means that you can safely let them discard their hand first and then Force or Daze afterwards if you have enough life to spare.
If you have less than 4 cards in hand this may leave you unable to stop a reanimation effect.

<mtg-cite name="Psy / the_shallow_grave" href="https://www.twitch.tv/the_shallow_grave" about="MTG Legacy Reanimator Specialist">
Sometimes it's correct not to let them discard before forcing.
Not usually, but sometimes.
I've certainly used Smog as a self discard outlet to then reanimate a creature before.
</mtg-cite>

<mtg-cards names="Fatal Push|Sheoldred's Edict|Witherbloom Apprentice"></mtg-cards>

If your interaction is a removal spell instead, you can still let them empty their hand but they can always make you discard two cards afterwards.

<mtg-cite name="Psy / the_shallow_grave" href="https://www.twitch.tv/the_shallow_grave">
They'll almost always copy the spell to you if you kill the creature.
In rare cases they may not, like if you push the creature while they still have cards in hand, they might not discard you because they want to keep their last cards and don't want you to copy it back at them.
But most of the time it's correct to let them discard their hand first and then they'll generally always point it at you after their creature is dead.
</mtg-cite>

<mtg-cards names="Brazen Borrower // Petty Theft|Witherbloom Apprentice"></mtg-cards>

<mtg-cite name="Psy / the_shallow_grave" href="https://www.twitch.tv/the_shallow_grave">
In that situation where you only have a couple cards in hand, if you have the choice between removal or Borrower, it's almost always correct to Petty Theft once they empty their hand.
The final Smog copy will force them to discard their own Apprentice anyway, and after they discard you, you'll have a guaranteed threat in the adventure zone which puts them under a ton of pressure with no cards in their hand.
</mtg-cite>

#### Sideboarding

##### Always In
<mtg-cards names="Grafdigger's Cage|Faerie Macabre|Force of Negation|Flusterstorm"></mtg-cards>

Naturally you want all the grave hate and counterspells you can get.

##### Almost Always Out
<mtg-cards names="Orcish Bowmasters"></mtg-cards>

They probably board out some or all Griselbrands and even if they don't they may not draw into open mana, so Bowmasters are quite useless, unless they also play Faithless Looting.

##### Situational Cards
<mtg-cards names="Hydroblast|Blue Elemental Blast"></mtg-cards>

If they show red spells like Faithless Looting you want blue blasts for sure.
If you see red producing lands but no red spells, the splash may only be for a sideboard Stronghold Gambit that they may not bring in, so decide based on the information you have but blue blasts always pitch to Force so they are never completely useless.

<mtg-cards names="Consign to Memory"></mtg-cards>
I'm not sure about Consign because it's only really good vs Animate Dead and they may board that out.
Theoretically you could also Consign an Atraxa or Archon trigger and then Petty Theft the creature or stun it with Kaito.

<mtg-cards names="Fatal Push|Sheoldred's Edict"></mtg-cards>
If they show green for the Witherbloom Combo, removal can be game deciding.
Even if they don't, they may bring in a few creatures like Dauthi Voidwalkers that you don't want to waste a Force of Will on, so it may be worth keeping in a small amount of removal.

##### Cards I don't like to Cut

<mtg-cards names="Nethergoyf|Tamiyo, Inquisitive Student|Murktide Regent|Kaito, Bane of Nightmares|Wasteland|Daze|Island"></mtg-cards>
I don't like to cut threats other than Orcish Bowmasters because when accumulating enough damage Reanimate becomes uncastable at some point, Spoils of the Vault becomes more risky and when you don't have a draw engine you also want to finish the game as soon as possible.
Both sides of Tamiyo are really strong.
I prefer to flip her as early as possible and recur interaction (mostly Thoughtseize or a Force), as going for the ultimate is often too risky.
Tamiyo, Murktide and Kaito and are pitch cards for your Forces.
You can shave one Kaito but in rare situations you can actually bring it into play and lock the game up after a lot of early trading or even tap a fattie to get in the last few points of damage.
They have a lot of mana sources but still play into Daze a lot and Wastelands make Daze stronger and can turn off off color spells like Show and Tell or Witherbloom Apprentice.

### Oops All Spells
<mtg-cards names="Dark Ritual|Elvish Spirit Guide|Balustrade Spy|Undercity Informer|Poxwalkers|Narcomoeba|Dread Return|Thassa's Oracle"></mtg-cards>

This is one of the few matchups where I mulligan aggressively for turn 1 interaction they are so fast.
Take your time, mulligan to enough turn 1 interaction and never give them an opening to combo.
Double Daze + Surgical is not enough on the draw as the zombies will kill you in three turns after memories journey even if you surgical the Thassa's Oracle.

#### Videos

<youtube-video id="WEhaPr-ua-o" t="73"></youtube-video>
<youtube-video id="Evb8f2Vqz0s" t="7098"></youtube-video>
<youtube-video id="rvXujBKWM6g" t="1731" ></youtube-video>
<youtube-video id="rvXujBKWM6g" t="2324" ></youtube-video>
<youtube-video id="ztrR7xJKJFg" t="2289"></youtube-video>

#### Sideboarding

##### In

<mtg-cards names="Grafdigger's Cage|Faerie Macabre|Force of Negation|Consign to Memory|Null Rod"></mtg-cards>

Bring in all graveyard hate and countermagic including Force of Negation and Consign to Memory.
With Force of Negation you may have to force Dark Ritual because their combo pieces are creatures.
They may have a pivot to creatures (if you don't see Pact of Negation) or to Goblin Charbelcher, but that is not great for them because your countermagic still works against it, often they still do it so bring in the Null Rods.
Be careful with Null Rod turning off your own Nihil Spellbombs and Clue tokens though.

##### Out

<mtg-cards names="Orcish Bowmasters|Fatal Push"></mtg-cards>

Shave Wasteland if that isn't enough.

<h4 id="whats-the-play-oops">What's the Play</h4>

##### A full game: postboard on on the draw

###### Keep or Mull?
<img class="wtp" src="https://github.com/KonradHoeffner/tempoguide/releases/download/assets/oops1.jpg"/>
<mtg-cite name="Nathan Lipetz" href="https://www.reddit.com/r/MTGLegacy/comments/1ku9kvq/how_to_beat_oops_all_spells_ama_about_oops/">
<!--The Mono B builds (either Belcher juke SB or creature juke SB) are 26.4% to t1 on a 7 or 6, 9.45% chance of that being protected t1 (if on PON over Unmask - I'll talk about that more later) on a 7, and 9.2% on a 6.-->
Update: Citation temporarily removed on request. Apparently I misinterpreted the quote but I'm currently on vacation and will fix it later. The hand may be worse than it seems.
</mtg-cite>

<details>
<summary markdown="0">Kirdie's Thoughts</summary>
While I generally mull away hands that cannot interact with their T1,
I'm willing to risk the ~26% chance of getting T1ed here because if I get to play Nihil Spellbomb, the game is heavily in my favor.
</details>

<details>
<summary markdown="0">What happened</summary>
Opponent Thoughtseized me, taking away the Nihil Spellbomb and passed back.
</details>

###### We survived to our Turn 1, how to proceed?
<img class="wtp" src="https://github.com/KonradHoeffner/tempoguide/releases/download/assets/oops2.jpg"/>

1. Wasteland and pass
2. Wasteland and kill their land
3. Underground Sea and Brainstorm
4. Underground Sea and pass
5. Undercity Sewers

<details>
<summary markdown="0">What could they have in hand at worst next turn?</summary>
The most threatening 4 cards would be a black mana source, Dark Ritual, a combo creature and either a Pact (if we Brainstorm for a Force) or another mana source (if we Wasteland them).
They could also have land, 2 Elvish Spirit Guides and a combo creature, giving us no target for a Force of Negation but for Daze.
</details>

<details>
<summary markdown="0">Kirdie's Play</summary>
I only seriously considered options 2 and 4.
If we had relevant zero mana spells like Tormod's Crypt, then I would also consider 3.
As they have way more mana sources than Pact of Negations in their deck, I would vastly prefer a Force of Will to a Wasteland.
However Wastelanding them is guaranteed while finding relevant interaction with Brainstorm is iffy.
Even if we consider our 2 Force of Negation and 3 Daze in addition to our 4 Force of Wills, that is only 9 hits out of 52 cards.
As we are playing on MTGO and Oops does not tax our timer, we can plug that into a hypergeometric calculator like <https://aetherhub.com/Apps/HyperGeometric> and get a 44.2% chance to draw at least one of them.
As I don't like those chances, I decide to Wasteland instead.
</details>


##### Two turns later: What to Thoughtseize?
<img class="wtp" src="https://github.com/KonradHoeffner/tempoguide/releases/download/assets/oops3.jpg"/>
The opponent could not combo and we are lucky to draw another Nihil Spellbomb T2 that we can't slam fast enough.
T3 we draw Thoughtseize and immediately play it, what do we take?

<details>
<summary markdown="0">Kirdie's Thoughts I (no spoiler)</summary>
If we didn't Wasteland the opponent earlier, they could have a protected combo by now.
But since we got down a Nihil Spellbomb in the meantime, they are in a difficult spot.
Their options for winning are now as follows:
1. they could have a creature juke (unlikely with Pact)
2. one more mana + artifact removal/bounce (+ mana/more turns for that)
3. a lot more mana + Goblin Charbelcher (not great against our postboard configuration but many Oops players still board it in)
4. two more mana + going through a multi-turn line involving Memory's Journey

Which card do we take to make their comeback as hard as possible?
</details>

<details>
<summary markdown="0">Kirdie's Thoughts II</summary>
As we don't have a Force in hand, I decide to take the Elvish Spirit guide as that delays both a possible Goblin Charbelcher as well as Memory's Journey.
</details>

##### Playing Tight: How to wrap this up?
<img class="wtp" src="https://github.com/KonradHoeffner/tempoguide/releases/download/assets/oops4.jpg"/>
We nearly won this game but we should always play tight and not give them any chance to come back.

<details>
<summary markdown="0">Kirdie's Mistake</summary>
This game state is interesting because our options conflict with each other:
Null Rod deactivates the Lotus Petals and a potential LED + Charbelcher but our Nihil Spellbomb as well.
Ninjutsuing Kaito off Murktide gives us surveil + draw but reduces our damage.
I chose to do just that, using Ninjutsu in the damage step (see my stops) to keep a 3 turn clock while still getting the surveil two + draw.
</details>

<details>
<summary markdown="0">Can you find a better line?</summary>
There is no single draw that the opponent could realistically have in their deck that wins next turn given that we know their hand.
The graveyard combo can be delayed through Nihil Spellbomb and Goblin Charbelcher needs 7 mana to play and activate.
Thus we should go for a next turn kill which we can achieve by either hardcasting Kaito (giving us surveil 2 + a card draw) or by playing Tamiyo and Ninjutsuing Kaito in next turn.
This is easy to overlook if we are rushing our plays and conditioned always use Ninjutsu instead of hardcasting Kaito.
If we aren't forced to use the Spellbomb, we could even pump Murktide by 2 but that isn't even necessary.
</details>

##### The Cabal Therapy
<img class="wtp" src="https://github.com/KonradHoeffner/tempoguide/releases/download/assets/oops4.jpg"/>

Oops is flashbacking Cabal Therapy targeting us after milling their deck.
How do we respond?
Their exile is 2 Simian Spirit Guide 1 Pact of Negation.
Our hidden board is 2 lands 2 Nethergoyf.
I was playing on MTGO and had a lot of time to spare, so I took a whole 15 minutes to think this through.
I suggest you to think it through in detail as well before opening the spoiler.

<details>
<summary markdown="0">What's in their hand?</summary>
We don't see Thassa's Oracle anywhere, so unless they misbuilt their deck, that is their hand.
</details>

<details>
<summary markdown="0">The Dilemma</summary>
Responding to the Cabal Therapy by casting Surgical Extraction on Memory's Journey would probably lose because they can use the second Cabal Therapy on themselves, discarding it and then using Dread Return for the win.
Surgical Extraction on something else also iffy because they can use Memory's Journey next upkeep to for example put 2 Lotus Petals on top of their deck and cast Oracle.
Even if we take away the Lotus Petals, they could use Chrome Mox and a blue card and use Jack-o'-Lantern or just beat us down with Narcomoebas, Poxwalkers and Bridge Tokens.
</details>

<details>
<summary markdown="0">Outside Context</summary>
They did not see Surgical this match and I goldfished myself to verify that my last trophies were on Faerie not Surgical.
</details>

<details>
<summary markdown="0">Kirdie's play</summary>
I let Cabal Therapy resolve and they named Faerie Macabre, which I often have two of in my public results.
Then they used the second Cabal Therapy and I responded with Surgical Extraction on Memory's Journey, taking away their only option of going for a multi-turn win as they now had no way left to discard Thassa's Oracle.
Note that an absolute Oops-master respecting me to play perfectly could have logically excluded Faerie Macabre from being in my hand as I would have used that on both the other Cabal Therapy and Memory's Journey.
</details>

### Necrodominance Decks

The fixed version of the banned Necropotence has both an all-in combo and a slower creature based value version.

<mtg-cards names="Swamp|Dark Ritual|Necrodominance"></mtg-cards>

### Necrodominance Combo
One of the most all-in combo decks in the format, can kill you on turn 1 but has a hard time to rebuild, so just focus on staying alive.
Oops all Spells is currently much more popular because it is nearly as fast but more resilient, except to grave hate.

<mtg-cards names="Lotus Petal|Cabal Ritual|Elvish Spirit Guide|Simian Spirit Guide|Manamorphose|Pact of Negation|Summoner's Pact|Pact of Negation|Beseech the Mirror|Borne Upon a Wind|Valakut Awakening|Tendrils of Agony"></mtg-cards>

#### Sideboarding

##### In
<mtg-cards names="Hydroblast|Blue Elemental Blast|Consign to Memory|Force of Negation"></mtg-cards>

##### Out
<mtg-cards names="Fatal Push|Nihil Spellbomb|Kaito, Bane of Nightmares"></mtg-cards>

##### Their Plan

<mtg-cards names="Duress|Veil of Summer|Chancellor of the Annex"></mtg-cards>

As an all-in combo deck they probably don't change much but they could bring in Duress and Veil of Summer, so Orcish Bowmasters oneshotting them is even less likely.

<youtube-video id="ztrR7xJKJFg" t="590"></youtube-video>

### Red Stompy AKA Dragon Stompy AKA Red Prison
<mtg-cards names="Ancient Tomb|City of Traitors|Simian Spirit Guide|Chalice of the Void|Magus of the Moon|Blood Moon|Fable of the Mirror-Breaker|Urza's Saga|Broadside Bombardiers|Pyrogoyf"></mtg-cards>

Slightly unfavored matchup but can be beat by fetching basics ASAP and focusing on staying alive through the early turns.
Once you stop the initial onslaught you should be favored as your cantrips give you better average draws but that's never a guarantee, they always have a chance to topdeck back-to-back threats and bury you.
Mulligan for T1 interaction (Thoughtseize/Daze/Force OTP, Force OTD) as you don't have many outs to a resolved Chalice or Blood Moon.
The tricky part is turning up the heat and killing them quickly as soon as you can afford to because of their overwhelming value with The One Ring and pressure.
If you can stick Tamiyo or Kaito you may also switch into a control role but otherwise you will run out of interaction at some point when they jam a haymaker every other turn.

#### Sideboarding

##### In
<mtg-cards names="Hydroblast|Blue Elemental Blast|Consign to Memory|Force of Negation|Sheoldred's Edict|Brazen Borrower // Petty Theft|Barrowgoyf|Engineered Explosives"></mtg-cards>

Hydroblasts and Consign to Memory are extremely valuable in the matchup because they allow you to trade 1:1 which is very important as you often have to handle several threats in a row.
Barrowgoyf is hard for them to handle and both the lifegain and the card advantage are sorely needed in the matchup.
I personally also bring in one or two Null Rods but that's debatable.

<mtg-cite name="Minyafriend">
Not a big fan of Null Rod.Try not to get your Goyfs Furied but what can you do.
</mtg-cite>

#### Out
<mtg-cards names="Nihil Spellbomb|Daze|Orcish Bowmasters|Thoughtseize"></mtg-cards>

<mtg-todo></mtg-todo>

Spellbomb is a blank, Daze is unreliable against sol lands + Simian Spirit Guide.
Bowmasters are decent against Fable of the Mirror-Breaker and good against The One Ring but it's better to prevent that from entering in the first place.
If you need more room, shave Thoughtseize.

### Cascade Crash
<mtg-cards names="Elvish Spirit Guide|Simian Spirit Guide|Shardless Agent|Violent Outburst|Crashing Footfalls|Brazen Borrower // Petty Theft|Fire // Ice|Minsc & Boo, Timeless Heroes"></mtg-cards>

One of our best aggro matchups because Nethergoyf and Fatal Push line up well against a pair of 4/4s.
They have mainboard Force of Negation so consider casting important spells on their turn.
Be prepared to have your lands iced and your graveyard Endurance-d.

#### Sideboarding

##### In
<mtg-cards names="Consign to Memory|Hydroblast|Force of Negation|Barrowgoyf|Engineered Explosives|Sheoldred's Edict|Flusterstorm"></mtg-cards>

Postboard is even better because Consign to Memory is a clean answer to the cascade trigger.
Hydroblast is very efficient as well however they don't have that many targets: usually Fire / Ice, rarely Blood Moon and Minsc and Boo,
and Hydroblasting the Violent Outburst does not stop the cascade trigger, so I'm not sure if it's worth bringing in.
Barrowgoyf just completely outclasses their threats.
I rarely include it but if you do, Flusterstorm is amazing as well.
They can prolong the game with Brazen Borrower but pitching Spirit Guides means that they should be empty handed quickly.
Just be careful with postboard Mystical Dispute and Blood Moon if they even bring that in.

##### Out
<mtg-cards names="Nihil Spellbomb|Orcish Bowmasters|Daze"></mtg-cards>

### WR Initiative
<mtg-cards names="Cavern of Souls|Ancient Tomb|City of Traitors|Chrome Mox|Caves of Chaos Adventurer|Magus of the Moon|Seasoned Dungeoneer"></mtg-cards>

The initiative is a very unique and descriptively named mechanic.
In theory our mix of cheap threats, creature removal and free countermagic is well equipped to take back or outright prevent the namesake mechanic but that is often harder in practice than it seems, as they can have some nearly unbeatable starts especially on the play.
For example if they start off with a Chancellor of the Annex trigger, Ancient Tomb and double Spirit Guide into Caves of Chaos Adventurer, it almost impossible to come back for us even if we have Fatal Push and Nethergoyf ready.
This is one of the cases where UB Reanimator has an advantage as they can stabilize after a huge deficit with the large monsters.
However those starts are rare since the banning of the three mana White Plume Adventurer so often they only get out their initiative creature on T2 which gives you time to play a Nethergoyf and then removal to take back the initiative.
Thus I find it hard to mulligan an otherwise great hand just because it doesn't have a Force that may not even work if they have Cavern.
All of your cards do something in the matchup and most of your sideboard is relevant as well so we need to make some hard and disciplined choices in sideboarding, mulliganing and playing of the early turns.
Also as difficult as dealing with the Initiative can be, at least it is a 4 mana effect that you can sometimes come back from compared to a resolved The One Ring, which is almost unbeatable for us.

#### Sideboarding

There is quite some variance so adapt to what you see:

* most play Chalice of the Void but not all, a few also have it in the sideboard
* most splash green for Undermountain Adventurer
* some play Archon of Emeria
* Trinisphere and The One Ring are rare

##### In

<mtg-cards names="Hydroblast|Consign to Memory|Force of Negation|Barrowgoyf|Engineered Explosives|Brazen Borrower // Petty Theft"></mtg-cards>

##### Out

<mtg-cards names="Daze|Orcish Bowmasters|Nihil Spellbomb"></mtg-cards>

You can also shave Tamiyo and maybe a Ponder and Thoughtseize if you need more space.

### Lands
<mtg-cards names="Dark Depths|Thespian's Stage|Wasteland|Ghost Quarter|Urza's Saga|Maze of Ith|The Tabernacle at Pendrell Vale|Exploration|Life from the Loam|Mox Diamond"></mtg-cards>

Bad matchup but can sometimes be beaten, especially with a quick Tamiyo ultimate (if you play around Karakas) and Kaito (cannot be Mazed) as they are hard to for them to handle.
If they don't splash white and you can prevent Maze of Ith, a quick Murktide Regent can also work but ground combat with a mix of Nethergoyf and Bowmasters is less reliable due to Bojuka Bog, Tabernacle and constructs.
Sometimes you can cut them off colored mana as they have surprisingly few of that (e.g. Wasteland on Yavimaya).

<mtg-cards names="Thespian's Stage|Dark Depths|Wasteland|Forest|Urza's Saga"></mtg-cards>

Creates two triggers when used on Dark Depths, which has an intervening if-clause.
You can let the first one happen and then Wasteland the leftover Dark Depths after the legend rule takes effect to have them lose both lands.
With enough time they can protect against that by copying a basic land first, then you can't waste the Stage anymore.
Stage can also copy Urza's Saga and then copy something else the next turn to keep it permanently on chapter two.

#### Videos

<youtube-video id="dLoANQnS5nk"></youtube-video>

#### Sideboarding
Postboard it gets a little bit better because you have a lot of almost-blanks to board out and they don't gain much except maybe Choke, Endurance, Dismember and another Pithing Needle.

##### In
<mtg-cards names="Harbinger of the Seas|Force of Negation|Engineered Explosives|Brazen Borrower // Petty Theft|Sheoldred's Edict|Surgical Extraction|Tsabo's Web"></mtg-cards>

##### Out
<mtg-cards names="Fatal Push|Orcish Bowmasters"></mtg-cards>

As long as they don't play Elvish Reclaimer, Push does nothing else than removing a single construct.
If you need more room, shave Daze.
A single Barrowgoyf is also arguable as a way to survive constructs.

#### Explanation

<mtg-cards names="Harbinger of the Seas|Urza's Saga"></mtg-cards>

Most players went off Harbingers since the Urza's Saga rules, but if you are one of the Harbinger-diehards you are in luck as it still massively improves the matchup.
You only have to be careful about them getting a Saga to chapter two before Harbinger enters, so you might have to use Consign to Memory on the second chapter or Wasteland first (which admittedly is a big ask).

<mtg-cards names="Force of Negation|Life from the Loam|Crop Rotation"></mtg-cards>

Force of Negation is good because it prevents Life from the Loam from coming back.
Consider Wastelanding them on their turn if you have FoN in hand in case they have Crop Rotation, which is almost always worth a force.

<mtg-cards names="Surgical Extraction|Nihil Spellbomb|Life from the Loam"></mtg-cards>

If there is a lot of lands in your meta it may be worth it to switch one of your graveyard hate pieces to Surgical Extraction.
A single Surgical is nice against Loam and as you have so many dead cards like Push and Bowmasters it is surely better than those and can get rid of some other card as well in a pinch.
Similarly, I would also keep Nihil Spellbomb in as it can sometimes weaken Life from the Loam as there are worse cards.

<mtg-cards names="Consign to Memory|Urza's Saga|Urza's Saga|Sphere of Resistance|Bojuka Bog|Endurance|Sejiri Steppe"></mtg-cards>

Consign to Memory is not great but still better than Bowmasters and Push.
Using Consign on Dark Depths does not help as it immediately retriggers.
However it can counter an artifact, one or multiple Saga triggers at the same time.
It may also allow you to push for lethal by protecting your Nethergoyfs from a Bojuka Bog or Endurance trigger or counter the game deciding Sejiri Steppe trigger when you want to bounce or block the Marit Lage token.

<mtg-cards names="Brazen Borrower // Petty Theft|Sheoldred's Edict"></mtg-cards>

Removal is generally bad against lands but Brazen Borrower (care for Sejiri Steppe) and Sheoldred's Edict (if there is no construct token) are some of the few that can get rid of Marit Lage.

<mtg-cards names="Tsabo's Web"></mtg-cards>

You can try Tsabo's Web if there is a lot of lands (never tried it though and it's not recommended).

### GW Depths

<mtg-cards names="Carnivorous Cultivator // Enroot|Elvish Reclaimer|Knight of the Reliquary|Swords to Plowshares|Crop Rotation|Green Sun's Zenith|Thespian's Stage|Dark Depths|Wasteland"></mtg-cards>

Shares a lot of cards with the lands deck but enables both Marit Lage and its grind engine with creatures that tutor for lands.
Unless there is a Sylvan Safekeeper in play, we usually have a turn to answer each of those creatures one for one, so it is much easier to handle for Dimir Tempo than the Life from the Loam, Exploration and Urza's Saga package from the actual lands deck.
However if you don't immediately answer any of their creatures and they untap with it, they can usually protect it by tutoring for Talon Gates of Madara and Sejiri Steppe and run away with the game.
A unique angle comes with the new Carnivorous Cultivator, which you can also answer by blocking, so builds with Nethergoyf have an edge here, unless the opponent can neutralize it with Bojuka Bog.

#### Sideboarding

Like against lands, Wastelanding in their turn is important if you have Force of Negation in hand, as Crop Rotation in response to your Wasteland can otherwise be a blowout.
Unlike against lands, you have a lot less blanks preboard, so sideboarding is lighter, with a focus on answering their creatures.
If you aren't on a Nethergoyf build, you may have to keep a Bowmaster or two in to chump block Carnivorous Cultivator, they can also be useful against Sylvan Safekeeper and Dryad Arbor.

##### In
<mtg-cards names="Harbinger of the Seas|Force of Negation|Engineered Explosives|Brazen Borrower // Petty Theft|Snuff Out|Sheoldred's Edict|Tsabo's Web"></mtg-cards>

##### Out
<mtg-cards names="Daze|Orcish Bowmasters"></mtg-cards>


### Beanstalk Control Variants
<mtg-cards names="Up the Beanstalk|Leyline Binding|Swords to Plowshares|Quantum Riddler|Murktide Regent"></mtg-cards>

There are a lot of Beanstalk variations so it depends but in general I want to sideboard out Daze (games go long, they sideboard in Carpet of Flowers), Brazen Borrower and Fatal Push.
However the more targets for Fatal Push they have, the more you have to keep in: Do they play a single Tamiyo or the whole playset, do they play Phelia or Endurance as well?
Usually there is the rule of three (post board one removal for each three targets) but Tamiyo is very threatening so you may need to increase it a bit.
As long as they play some amount of creatures and/or planeswalkers, I like bringing in Sheoldred's Edict because it's quite flexible. So if they let's say play 3 Tamiyo and no other creatures I would probably bring in 2 Edict if I have them and no Fatal Push. Edict handles stuff like Phelia, Tamiyo in both modes, Murktide, Teferi, Uro and more.
If you still have Harbinger of the Seas in the sideboard, bring them in as well but be ready to fight over Carpet of Flowers.
Speaking of Carpet of Flowers, I usually like to bring in Force of Negation especially on the draw however there may not be room against very creature heavy BUG versions (especially if they are more BUG Midrange than real beanstalk). Also in the past they used to play only a single Carpet in the board which I always found strange, so again look at what they have especially if it's open decklist.
Similarly to Fatal Push, the "rule of three" also applies to Surgical Extraction and Hydroblast:

* 3 Uro or more? Surgical.
* 3 Red Cards or more? Hydroblast.
* Barrowgoyf I always like to bring in but it's a bit weaker vs white-based Beanstalk.
* Mystical Dispute is always great to bring in.
* Dauthi Voidwalker if you have it I always bring in but is especially great against BUG Beans because they use their graveyard a lot.
* Against Orion a single Daze could be reasonable and if they play Phelia as well a single Consign to Memory could keep their permanents in Exile permanently.

### BUG Beans

<mtg-cards names="Up the Beanstalk|Rakshasa's Bargain|Witherbloom Command|Orcish Bowmasters|Murktide Regent"></mtg-cards>

Super fun to play and much loved by the community but even with the new Rakshasa's Bargain it does seem to compete at the absolute top of the meta game right now so the play rate is currently not that high.
Theoretically it is built to counter Tempo decks such as UB because it has more value while still having enough threats to not being clunky, but due to the high power level of the current UB cards it is still somewhat even, as Tamiyo or Kaito can often outvalue them if they don't have multiple Beans out.
A flipped Tamiyo can easily be killed by Witherbloom Command but Kaito is very hard to stop for them, as they usually only play a single Sheoldred's Edict, so focusing on T3 Kaito is often a great path to victory, for example by starting with basic Island and Swamp so that they can't delay Kaito with Wasteland.
There are different variations with a lot of potential one or two-offs so keep in mind what they could have, such as Spell Pierce, Daze, Stifle, Wasteland or Endurance, but don't overrespect them because you are the aggressor and the chance of them having any such particular card is low.

<mtg-cite name="Minyafriend">
I do bring in Force of Negation at the very least on the draw as you will be up a card already and you really do not want Beanstalk or Carpet to resolve.
</mtg-cite>

#### Videos

From BeeExcellent's perspective:
<youtube-video id="efXSq_whdqA" t="5274"></youtube-video>

#### Sideboarding

After boarding, prevent Carpet of Flowers at all costs, then you may be able to Tempo them out or lock/kill them with your additional nonbasic hate of choice (Harbinger, Price of Progress, ...).
Fortunately they don't usually play more than one or at most two Carpets in the Sideboard, which I don't understand because this card can single handedly win vs Tempo.

##### In

<mtg-cards names="Sheoldred's Edict|Barrowgoyf|Harbinger of the Seas"></mtg-cards>

Sheoldred's Edict is much more flexible than Fatal Push because it can also kill Murktide and a flipped Tamiyo.
We don't board in Force of Negation because it's too much card disadvantage and they play a lot of creatures too.
As always, replace Harbinger with your other nonbasic hate of choice if you have it, such as Price of Progress with a red splash.
Against nonstandard variations with 3-4 Uro instead or in addition to Murktide you may board in a Surgical extraction if you have it.

##### Out

<mtg-cards names="Daze|Fatal Push|Brazen Borrower // Petty Theft"></mtg-cards>

Fatal Push is bad against most of their deck but depending on your other removal you may need to keep two in depending on how many Tamiyos and Endurances they play.

<mtg-cite name="Eco">
Brazen is fine vs Beanstalk if you're happy waiting for the Murktide to show up. You can keep it
</mtg-cite>

### White-Based (Yorion) Beanstalk Control

<mtg-cards names="Swords to Plowshares|Up the Beanstalk|Leyline Binding|Phelia, Exuberant Shepherd|Quantum Riddler"></mtg-cards>

Traditionally very creature light, nowadays it's more of an UW Phelia Riddler deck that splashes green for Beanstalk + Leyline binding by cutting Daze and Stifle and shaving or cutting Tamiyo, so veteran players need getting used to keeping much more removal in postboard.
This a hard matchup so flawless play with some creativity is required to beat them:
Sometimes you can win on time (online, board accordingly if you are both at 5 minutes or less G3), sometimes you can deck them, sometimes you can get them by holding up two Bowmasters and a few forces and get them with some crazy stack fight.
Once you get them to 1 life, you can often kill them with Orcish Bowmasters as they can't pitch cast Force of Will but take care that they don't have a timing to Swords to Plowshares their own creature.
When going for time and/or decking (harder against Yorion), note that they can turn the corner very quickly nowadays with Quantum Riddler and sometimes Murktide Regent, no Forth Eorlingas required anymore.
They may play a few Wastelands but I wouldn't play too much around it as you are the aggressor.

#### Sideboarding

##### Their Plan

<mtg-cards names="Carpet of Flowers|Wrath of the Skies|Pyroblast"></mtg-cards>

Their mainboard is already built to beat decks like ours but postboard they get even better, nullifying Daze + Wasteland with Carpet, countering our spells with Pyroblast and wiping the board with Wrath of the Skies or even Terminus.

##### In

<mtg-cards names="Sheoldred's Edict|Harbinger of the Seas|Orcish Bowmasters|Narset, Parter of Veils|Karakas|Kaito, Bane of Nightmares"></mtg-cards>

You usually don't have the room to bring in even a single Hydroblast, unless they are on a heavy red splash with 3+ Pyroblasts and you don't have much else to bring in.
Sometimes you don't have room for Barrowgoyf; while it is amazing once you attack with it, usually it is too expensive given the amount of one mana removal of the Beanstalk player.
Having 4 Bowmasters in the 75 help a lot with this matchup, as well as 2 or even 3 Kaitos, though they can often remove it in time with Leyline Binding unlike BUG Beanstalk, so be sure to cash in your Kaito card draws while you can
Karakas is also surprisingly useful, given that it bounces our and their Tamiyo, our Bilbo, their Phelia and Yorion.

##### Out

<mtg-cards names="Daze"></mtg-cards>

Daze is unreliable in a long game especially as they bring in Carpet of Flowers.
If they are on 2+ Rest in Peace, you may want to board out Nethergoyf and Barrowgoyf but that leaves you very low on threat density.
You may want to shave on Thoughtseize as it is bad in the lategame and also vs Quantum Riddler.

<youtube-video id="rvXujBKWM6g" t="4394"></youtube-video>
<youtube-video id="5TAMjgtzrok"></youtube-video>

### Jeskai Control
<mtg-todo></mtg-todo>
Very bad matchup but fortunately not widely played.
It sucks to keep Fatal Pushes in but 2 are needed against Tamiyo.

### Jeskai Wizards
<mtg-todo></mtg-todo>

<youtube-video id="rvXujBKWM6g" t="9804" ></youtube-video>

### Storm Decks
<mtg-cards names="Dark Ritual|Lotus Petal|Lion's Eye Diamond|Tendrils of Agony"></mtg-cards>

#### Storm Basics
<youtube-video id="4FTDEnHcrhk"></youtube-video>

Let's start a quick refresher on the basics:
In one of the rare cases of descriptive naming, the Legacy Storm decks are based on the Storm mechanic, which copies a spell for each spell played before it this turn.
With a tempo or midrange deck, it is important to disrupt our opponent's plans, so let's look at them.

##### Natural Tendrils

<mtg-cards names="Dark Ritual|Dark Ritual|Dark Ritual|Tendrils of Agony"></mtg-cards>

If the storm player, lets call her Susi Storm, casts 10 spells and follows with Tendrils of Agony, even countering the Tendrils will still lose the tempo player, let's call him Tobi Tempo, 20 life from the copies and probably the game.
However the perceptive viewer will notice that with a maximum hand size of 7, that is quite hard to achieve.

<mtg-cards names="Thoughtseize|Brainstorm|Dark Ritual|Dark Ritual|Dark Ritual|Tendrils of Agony"></mtg-cards>

We can be nice and helpful to our opponent by lowering our life total with Thoughtseize, Fetching, Forcing and Snuff Outing our own creatures, so they need less storm count to win.
We can also increase the Storm count by casting our own spells in the opponent's turn.
While a desperate and clever opponent may be able to achieve this so called "natural" Tendrils kill, relying on our cooperation is not a reliable game plan, so they have a few others.

##### Multiple Storm Spells

<mtg-cards names="Dark Ritual|Dark Ritual|Dark Ritual|Dark Ritual|Tendrils of Agony|Tendrils of Agony"></mtg-cards>

Susi *could* play two storm spells but that is more often seen in lower power formats like Modern than in Legacy where you have more efficient ways and you may only have a single Storm spell available.
Quick beginner question: How much life loss would 4 Dark Rituals into 2 Tendrils be?

<details>
<summary markdown="0">Answer</summary>
The first one does 10 and the second 12 for a total of 22.
</details>

<mtg-cite name="Storm copies" href="https://gatherer.wizards.com/SCG/en-us/75/tendrils-of-agony">
The copies are put directly onto the stack.
They aren't cast and won't be counted by other spells with storm cast later in the turn.
</mtg-cite>

##### Empty the Warrens
<mtg-cards names="Dark Ritual|Dark Ritual|Dark Ritual|Dark Ritual|Empty the Warrens|Tamiyo, Seasoned Scholar|Engineered Explosives"></mtg-cards>

A more realistic way to beat Tempo with a low storm count is to use a slower Storm spell that gives them more value, as we don't have a combo to finish the game in a single turn.
Traditionally, Empty the Warrens (70% share) has given Tempo decks the difficult decision on whether we should board in an otherwise useless sweeper like Pyroclasm but UB Tempo naturally counters this with a simple Tamiyo uptick, so leave Toxic Deluge in the sideboard. Engineered Explosives should always be brought in though because it can also sweep away artifact mana and construct tokens if they have Urza's Saga. Just be careful with Null Rod as I've lost to Goblins while staring at my Engineered Explosives that I can't activate or Clues that can't flip Tamiyo.

Creatures with Storm like Aeve and Stormscale Scion are rarely played nowadays so you shouldn't overrespect their possibility unless you see them but it's still important to know how they function.

<mtg-cards names="Dark Ritual|Dark Ritual|Dark Ritual|Dark Ritual|Aeve, Progenitor Ooze|Engineered Explosives"></mtg-cards>
For example, what happens when you activate an Engineered Explosives with 0 counters on it after the Susi played Aeve with storm count 4?

<details>
<summary markdown="0">Answer</summary>
Both the original Aeve and the copy tokens will survive as they all have a mana value of 5.
</details>

<mtg-cite name="Copy rules" href="https://blogs.magicjudges.org/rules/comprehensive-rules/#rule-707">
707.1. Some objects become or turn another object into a "copy" of a spell, permanent, or card. Some effects create a token that's a copy of another object. [...]


707.2. When copying an object, the copy acquires the copiable values of the original object's characteristics and, for an object on the stack, choices made when casting or activating it (mode, targets, the value of X, whether it was kicked, how it will affect multiple targets, and so on). The copiable values are the values derived from the text printed on the object (that text being name, mana cost, color indicator, card type, subtype, supertype, rules text, power, toughness, and/or loyalty) [...]
</mtg-cite>

##### Engines (section under construction)
While those examples of natural Tendrils and Aeve Tokens are really cool, it's much more practical to play another card first that lets you cast more cards. We call those cards "engines".

Some of those engines draw cards, others put them into their hand without calling it drawing, others let them play spells from exile or from the graveyard. Wherever those spells are coming from, they are usually so many that you lose if the engine resolves. So if you aren't sure which spell to put your counterspell at, an engine is usually a good target, but some of them have different ways of counterplay, so let's look at them in more detail.

###### Graveyard Recursion
Graveyard recursion allows playing previous spells again. With Yawgmoth's Will for 3 mana being banned, 4 mana seems to be what Wizards tolerates in Legacy for this effect, which often wins on the spot.

Past in Flames gives your instant and sorcery cards flashback until end of turn.
Example: Sam has an empty graveyard, a Swamp and Volcanic Island in play. How much life can she drain with a hand of Past in Flames, 3 Dark Rituals and Tendrils?

<mtg-todo>TODO: adapt storm video content to book</mtg-todo>

###### Suspended Gaea's Will
See [Suspend](#suspend).

### Black Saga Storm (~ 1% Meta game)

<mtg-cards names="Dark Ritual|Mox Opal|Lion's Eye Diamond|Beseech the Mirror|Gaea's Will|Tendrils of Agony|Echo of Eons|Orcish Bowmasters|Urza's Saga"></mtg-cards>

<youtube-video id="WEhaPr-ua-o" t="4115"></youtube-video>
<youtube-video id="V1lHxege1h0" t="3169"></youtube-video>

Super difficult to play against as they have so many different threats and you never know what they are up to this game.
Nihil Spellbomb is often bad as they keep priority between sacrificing Lion's Eye Diamond and casting Echo of Eons.
Null Rods are very strong here, then you just need to beat the huge construct tokens, Engineered Explosives is also great.

- 4 Fatal Push, 2 Nihil Spellbomb
+ FoN, Consign, EE,

Unfavored because we don't have Delver and Bolt to close out games quickly and we also don't run Counterbalance to lock up the game, so we give them lots of time.
They have compact kills like LED+Echo so just stopping them once often isn't enough and they can also kill us with large constructs if we don't immediately have Wasteland for Saga or with Echo + Bowmasters.
Can be vastly improved with 1-2 Null Rods.
Powder Keg/Filigree Sylex/Engineered Explosives also helps but Powder Keg is the best as it also kills artifact lands.
After playing this matchup a lot I realized:
Nihil Spellbomb is not good enough as it only works against Gaea's Will but not against Echo + LED due to the way priority works, so I switch them out for Grafdigger's Cage in sideboarding (which doesn't prevent Beseech but at least Echo).
Their Sagas are so deadly that I bring in 2 Harbinger of the Seas just to prevent that, it's also often a lock with Null Rod.


#### Quick Tips:
Most of the time it's correct to counter Veil of Summer as they often play that into Echo + LED.
Tamiyo is an out to Empty the Warrens goblin tokens but it's often hard to flip her if you don't have Brainstorm and have a Null Rod in play as Clues are artifacts.
 Consign to Memory can counter multiple Saga triggers

#### Play Patterns and Interactions

##### Soft Lock
<mtg-cards names="Harbinger of the Seas|Null Rod"></mtg-cards>
If they don't already have big creatures or a Saga on 2. this soft lock can only be broken by Elvish Spirit Guide + Boseiju, Who Endures or double Bowmaster trigger.

##### Nonbo
<mtg-cards names="Null Rod|Nihil Spellbomb"></mtg-cards>
Especially painful if you lose to Empty the Warrens and stop your own Tamiyo flip, I always board out Nihil Spellbomb though.

##### Stop the Wheels
<mtg-cards names="Lion's Eye Diamond|Lion's Eye Diamond|Echo of Eons|Echo of Eons|Force of Will|Faerie Macabre"></mtg-cards>
You don't get priority after a Lion's Eye Diamond activation before an Echo of Eons cast but at least you can exile one with the other on the stack and then counter the first.

#### Sideboarding

##### In
<mtg-cards names="Force of Negation|Consign to Memory|Null Rod|Engineered Explosives|Grafdigger's Cage"></mtg-cards>

If you have nonstandard countermagic like Counterbalance, Flusterstorm, Spell pierce, Mindbreak Trap and so on of course bring it all in.

##### Out
<mtg-card name="Fatal Push"></mtg-card>

##### Maybe
<mtg-cards names="Barrowgoyf|Nihil Spellbomb|Surgical Extraction|Faerie Macabre|Brazen Borrower // Petty Theft|Harbinger of the Seas|Swamp|Island"></mtg-cards>

I have played this match a lot against an excellent player and we could not come to a conclusion for the last few slots, so make your own decision based on your opponents variant, play style and play/draw.
The grave hate I rate Grafdigger's Cage >> Surgical Extraction > Faerie Macabre > Nihil Spellbomb.

#### Cards they may have MB or SB

<mtg-cards names="Orcish Bowmasters|Veil of Summer|Elvish Spirit Guide|Carpet of Flowers|Boseiju, Who Endures"></mtg-cards>

* Their Plan: Beseech + Gaea's Will, Echo + Tendrils, Echo + Bowmasters, Constructs, maybe Empty the Warrens


### ANT
<mtg-todo></mtg-todo>

Weaker and outdated storm deck in a vacuum but due to Cabal Rituals it does not fold to your Null Rod alone.

### High Tide
<mtg-cards names="Merchant Scroll|High Tide|Turnabout|Time Spiral|Mind's Desire|Force of Will|Samut, Tyrant of Naktamun"></mtg-cards>

Unique and classic mono blue Storm deck centered around basic Islands, High Tide, land untappers and countermagic.
Recently got a new printing with Samut so it is only very rare instead of extremely rare now, so still prioritize training other matchups first
Go for maximum pressure early, then sit back and defend, their threat level and resiliency is extremely dependent on Islands in play.

|Lands| Threat    | Resiliency | Lines | Notes |
|-----|-----------|-----------|-------|-------|
| 1   | none      | none      |||
| 2   |theoretical| almost none | High Tide + 2 Cloud of Faeries + Time Spiral/Mind's Desire | rare builds nut draw |
| 3   | high      | low       | High Tide + Turnabout + Time Spiral  | very weak to Daze |
| 4   | very high | high | multiple High Tides + extra spells into Mind's Desire | weak to Daze
| 5   | very high |very high | High Tide (counter war that they lose) + High Tide  + Mind's Desire, above lines + pay for Daze |
| 8   | extreme | extreme | spells into Mind's Desire |

T3 High Tide + Turnabout + Time Spiral is their preferred Storm turn against unfair decks, however vs UB Tempo, Daze on High Tide and Force on Turnabout is problematic for them.
Daze is uniquely strong here as it effectively costs them two mana on High Tide.
Discard is also very strong against them, mostly taking the High Tide.
Time Spiral also has the potential to fizzle or to draw us into too much interaction.
Mind's Desire on the other hand is very resilient and often wins with just 5+ Storm or in an emergency can hope to find another Mind's Desire or a Time Spiral.
Thus they prefer to make land drops and cantrip until you put them dead on board and force them to go off, at which point their most resilient game plan is multiple High Tides into Mind's Desire,
which does not have great pressure points for us once they have enough mana even with Daze.
T1 Tamiyo into T2 flip T5 win is your best bet but Orcish Bowmasters is also very strong as they cast lots of cantrips + Time Spiral, so they may even have mainboard Snap/Dress Down.
Going into control mode with drawing an extra card each turn off unflipped Tamiyo or Kaito or continually rebuying Force (I would probably rebuy a Force rather than uptick in most situations) and forcing every High Tide can also work,
but you do have to turn the corner eventually before the ultra late game where they can just Mind's Desire even if you counter all the High Tides.
Casting creatures may sometimes help them go off as Snap nets them mana post High Tide.

#### Sideboarding
Traditionally one of the few decks that can leave you with near blanks with our current sideboard as it plays neither creatures (rarely Cloud of Faeries or Fae of Wishes but removing them is not important) nor enough nonbasic lands, but that is currently not a problem as it has a very low play rate.
However with the recent release of Samut, Tyrant of Naktamun, our sideboard mapping has ironically become easier.
Snuff Out is your best removal spell here because they don't pressure your life total and it doesn't cost mana.
While they can theoretically cast Samut and win on the same turn without passing priority, this is only really realistic on turns 5+, so if you keep up a semi serious clock, this shouldn't be an issue.
Wasteland can at least cast Flow State and crack clues, in the rare cases they have a nonbasic like Mystic Sanctuary out it is extremely strong to set them back a land.
Consign to Memory is probably the best blank to bring in if they don't play Samut, as it pitches to Force and they may have Defense Grid.
If you do happen to have anti storm cards like Flusterstorm, Counterbalance, Dampening Sphere or even a white splash for Deafening Silence,
those are extremely strong, but often not worth running due to Storm variant's low combined play rate and little overlap against other meta decks.
If Surgical Extraction is your grave hate of choice then that is one of the rare occasions where it's not a trap to bring in;
Discarding or countering their first High Tide and extracting it from their library makes it very hard for them to win, as they need 5+ lands to net mana with Turnabout and 6+ to chain Time Spirals.
They usually shave on acceleration that leaves them down on cards after a counter war like Turnabout, maybe even Time Spiral or switch FoW for Pact of Negation, and bring in more protection against spells and Bowmasters, such as Flusterstorm, Defense Grid, Snap, Echoing Truths and Dress Down.

### Sneak and Show

<mtg-cards names="Ancient Tomb|Volcanic Island|Stock Up|Show and Tell|Sneak Attack|Emrakul, the Aeons Torn|Atraxa, Grand Unifier"></mtg-cards>

Good matchup but can easily be lost if you misidentify the critical turn after which you don't tap out anymore.
Play too passive and you get buried by their Stock Ups but play too aggressive and they just combo you out.
I like a single Sheoldred's Edict as an out to Emrakul.
Unfortunately Kaito does not count as a creature in your hand so you cannot bring it in with Show and Tell.

<youtube-video id="BfZVYhNqUw4"></youtube-video>
<youtube-video id="r_pYbcq92_c" t="1878"></youtube-video><!--2025-06-26 wingzerofnc-->
<youtube-video id="V1lHxege1h0" t="3865"></youtube-video><!-- 2025-06-27 CyNightfox-->

#### Sideboarding
##### In

<mtg-cards names="Force of Negation|Flusterstorm|Hydroblast|Surgical Extraction"></mtg-cards>

+ Hydroblast, FoN, Consign
+ 1 Sheoldred's Edict?
- Fatal Push

##### Out

<mtg-cards names="Fatal Push|Nihil Spellbomb|Baleful Strix|Barrowgoyf"></mtg-cards>

### Omni Show

<mtg-cards names="Ancient Tomb|Tropical Island|Mistrise Village|Stock Up|Show and Tell|Omniscience|Emrakul, the Aeons Torn|Atraxa, Grand Unifier"></mtg-cards>

Most common with a green splash for Veil of Summer (main and sideboard) and often postboard Carpet of Flowers.
There is also a very rare mono blue basic land variant is very hard to deal with as they ignore most of your preboard interaction (Fatal Push, Wasteland, Nihil Spellbomb) and puts you into the rare position that you may have blanks in your board after sideboarding.

#### Videos

<youtube-video id="Evb8f2Vqz0s" t="94"></youtube-video>

#### Sideboarding

##### In

<mtg-cards names="Force of Negation|Flusterstorm|Surgical Extraction"></mtg-cards>

##### Out

<mtg-cards names="Fatal Push|Nihil Spellbomb|Baleful Strix|Barrowgoyf"></mtg-cards>

##### Their Plan

<mtg-cards names="Carpet of Flowers|Veil of Summer|Defense Grid|Mistrise Village|Stock Up|Show and Tell"></mtg-cards>

We don't kill quickly, so Carpet of Flowers into Stock Up is very dangerous and can accumulate an unbeatable hand, so I almost always Force a Carpet.

### Aluren Omni Show

<mtg-cards names="Aluren|Show and Tell|Omniscience|Atraxa, Grand Unifier"></mtg-cards>

A variant of UG Omni Show described above adding a second A+B combo of Aluren + Acererak the Archlich.
Sideboarding presents difficult choices because we can stop Acererak with a Sheoldred's Edict or revolted Push but we don't have good cuts other than Snuff Out and still want to bring in Force of Negation.

### Painter
<mtg-cards names="Painter's Servant|Grindstone|Ancient Tomb|Urza's Saga|Lotus Petal|Mox Opal"></mtg-cards>

Hybrid combo deck that can also overwhelm you with construct tokens or grind you out with various engines.

#### The Combo
<mtg-cards names="Painter's Servant|Grindstone|Ancient Tomb|Urza's Saga"></mtg-cards>

As the core is all colorless, there are a lot of variants based on the colors they play.

### Red Painter
<mtg-cards names="Simian Spirit Guide|Pyroblast|Red Elemental Blast|Fable of the Mirror-Breaker|Goblin Welder|Goblin Engineer|Lightning Bolt"></mtg-cards>

Sometimes with white or black splash.

<mtg-todo></mtg-todo>

<youtube-video id="5AwtoVA4y0A" t="4128"></youtube-video>

#### Sideboarding

##### In

<mtg-cards names="Hydroblast|Blue Elemental Blast|Consign to Memory|Engineered Explosives|Sheoldred's Edict|Barrowgoyf|Emrakul, the Aeons Torn"></mtg-cards>

##### Out
<mtg-cards names="Daze|Force of Will|Orcish Bowmasters"></mtg-cards>

### Blue Painter
<mtg-todo></mtg-todo>

### UR "Painterless Painter"

<youtube-video id="je4klpq4fJU"></youtube-video>

This deck is explained really well in the above podcast by In Response.

### 8-Cast
<mtg-cards names="Ancient Tomb|Urza's Saga|Mishra's Bauble|Mox Opal|Thoughtcast|Thought Monitor|Emry, Lurker of the Loch|Kappa Cannoneer"></mtg-cards>

Fair blue artifact-Saga deck with lots of card draw that used to terrorize Brainstorm decks due to having Chalice of the Void, Force of Will and extreme grind power.
With Orcish Bowmasters, the deck is much more manageable nowadays but by no means easy.
Contemporary builds often play less than 8 of the namesakes Thoughtcast and Thought Monitor and also often leave out Chalice of the Void or move it into the sideboard.
Pinnacle Emissary is a recent and popular addition that allows early swarms of 1/1 flyer tokens, which at least can't block your Goyfs and can be weakened by Tamiyo.
Sometimes they also play an 8-Cast-Painter hybrid.

#### Sideboarding

##### In

<mtg-cards names="Null Rod|Consign to Memory|Engineered Explosives|Brazen Borrower // Petty Theft|Force of Negation|Barrowgoyf|Sheoldred's Edict"></mtg-cards>

Null Rod is extremely strong against their deck; if you can play it early and protect it, you should be strongly favored to win the game.
Engineered Explosives can be a total blowout by killing a lot of 0-mana artifacts.
If you play a lot against 8-Cast locally you can even upgrade it to Powder Keg because that destroys artifact lands as well.
Consign to Memory is obviously very strong as well, however it cannot counter colored artifacts like Kappa Cannoneer.
Sheoldred's Edict is mostly an upgrade to Fatal Push because they often only have one nontoken creature in play and this allows us to get around ward.
Brazen Borrower and Force of Negation are quite weak but may be needed as Chalice of the Void is such a beating against us.
In an open decklist tournament if they don't have Chalice, you may be able to leave them out, which makes sideboarding a lot easier.
As this deck has many variations, adapt to what you see, for example by bringing in Hydroblast if they splash for Cori-Steel Cutter in addition to Pinnacle Emissary.

##### Out
Finding cuts is hard because most of our cards do something relevant in the matchup and we have lots to bring in.
Daze is the easiest one if they are on the Ancient Tomb or Planar Nexus versions because they have so much mana but I sometimes keep it in against the rare UR versions and they don't expect that.
Nihil Spellbomb stops the overwhelming value train from Emry but it does nothing else except cantrip against the rest of their deck so I prefer to just destroying Emry.
Speaking of that, we probably need to shave a few Fatal Pushes as well even though Emry is a must-answer, because the card is mediocre against the rest of their deck, similar to Fatal Push against control with Tamiyo.
After that I may shave a Nethergoyf (hard to get through their tokens) and/or a Ponder but I'm unsure here, feel free to add your opinion here.

<mtg-cards names="Daze|Nihil Spellbomb|Fatal Push"></mtg-cards>

#### Videos

<youtube-video id="w5DLsaJbYyA" t="93" ></youtube-video>

<mtg-todo></mtg-todo>
TODO: discuss current morphing into "affinity" with more stompy elements

### Eldrazi
<mtg-todo></mtg-todo>

<mtg-cards names="Eye of Ugin|Eldrazi Temple|Lotus Petal|Kozilek's Command|Chalice of the Void|Glaring Fleshraker|Thought-Knot Seer|Eldrazi Linebreaker"></mtg-cards>

<youtube-video id="X17fCga0pWE" t="28" ></youtube-video>
<youtube-video id="GwVbDaAelSQ" t="1962"></youtube-video>

After the ban of Sowing Mycospawn, the deck is much less oppressive but still structurally favored due to Chalice of the Void and a long stream of large, potentially uncounterable threats.
It is back in popularity with red as the splash color (the primary one being colorless) due to the fast clock of Eldrazi Linebreaker.
Try to prevent Chalice of the Void as you have a lot of one drops.
They have limited removal, so then try to finish them quickly with Goyfs, Murktide and Kaito.
Orcish Bowmasters aren't great but at least provide some pressure and are a surprise blockers against their smaller creatures.

#### Sideboarding

##### In
<mtg-cards names="Consign to Memory|Barrowgoyf|Sheoldred's Edict|Force of Negation|Harbinger of the Seas|Engineered Explosives"></mtg-cards>

Consign to Memory is *the* card against Eldrazi.
Force of Negation doesn't hit much but is probably necessary against Chalice of the Void.
Harbinger of the Seas may be too slow but I would consider it at least on the play as it can reduce their amount of mana if they don't have a Glaring Fleshraker yet and they may even be unable to cast their cards due to the explicit colorless requirement.
It also turns off their 4 Cavern of Souls.

##### Out

<mtg-cards names="Nihil Spellbomb|Daze|Thoughtseize|Orcish Bowmasters"></mtg-cards>

If you need more space, shave Tamiyo.

### Planar Nexus Decks: Mystic Forge and Cloudpost Ramp
As ramp strategies they want to establish a giant mana advantage and then overwhelm you with game ending threats until you run out of Forces or they play Ugin, Eye of the Storms, and if they ever resolve The One Ring, they never run out of cards.
You can try to close out the game fast with Nethergoyf and Murktide while countering key spells but in my experience the best way to beat them is to stick Null Rod, respectively Harbingers of the Seas, and finish them after.
Similar to UB Tempo and UB Reanimator, the decks have lot of overlap, but in different numbers, that are hard to differentiate, but thankfully the same sideboard cards are good against both of them though in different degrees, so take that in mind for mulliganing post board and cantripping.
For example Null Rod is the key card vs Mystic Forge but still reasonable vs Cloudpost where Harbinger of the Seas is better.
Fatal Push is useless vs Cloudpost but may hit a Glaring Fleshraker vs Mystic Forge.

#### Common Core
<mtg-cards names="Ancient Tomb|Planar Nexus|Urza's Tower|Urza's Workshop|The One Ring|Karn, the Great Creator|Kozilek's Command|Ugin, Eye of the Storms"></mtg-cards>

#### Karn Wishboard
<mtg-cards names="Ensnaring Bridge|Mycosynth Lattice|Liquimetal Coating|Pithing Needle|Portable Hole|Soul-Guide Lantern|Tormod's Crypt"></mtg-cards>

#### Sideboarding

##### In
<mtg-cards names="Force of Negation|Consign to Memory|Harbinger of the Seas|Null Rod|Sheoldred's Edict|Brazen Borrower // Petty Theft"></mtg-cards>

##### Out
<mtg-cards names="Nihil Spellbomb|Fatal Push|Orcish Bowmasters|Daze"></mtg-cards>

Unsure if Daze is a better cut than Bowmasters (only good against the One Ring and may not be enough).

#### Mystic Forge (8%)

<mtg-cards names="Mystic Forge|Glaring Fleshraker|Manifold Key|Grim Monolith|Tezzeret, Cruel Captain"></mtg-cards>

##### Videos
<youtube-video id="Evb8f2Vqz0s" t="2302"></youtube-video>
<youtube-video id="2mo4zYBPFTs"></youtube-video>
<youtube-video id="V1lHxege1h0" t="1040"></youtube-video>

As long as it's play rate is that high, Null Rod and Consign to Memory have a lot of value in the sideboard.
Because of Glaring Fleshraker, removal may be more important than against Cloudpost but I think 2 Edicts should be enough.
If you land Null Rod, you need to be aware of Planar Nexus and Mox Opal making white mana for portable hole out of their sideboard / wishboard but they don't always play it.


#### Tezzeret, Cruel Captain
<mtg-card name="Tezzeret, Cruel Captain"></mtg-card>

Recent addition, so the number of copies varies between 0 and 4.
Together with Karn this gives them a lot of interaction against Null Rod, Tamiyo and Bowmasters.
Unlike Karn, it tutors from the main instead of sideboard so you should be safe from Portable Hole preboard.
Unlike Urza's Saga, its tutor condition is based on mana value not mana cost, allowing Portable Hole and Walking Ballista (if they have it).

##### Mainboard Tutor Targets
<mtg-cards names="Lotus Petal|Manifold Key|Voltaic Key|Mox Opal|Pithing Needle|Soul-Guide Lantern"></mtg-cards>

##### Sideboard Tutor Targets
<mtg-cards names="Portable Hole|Tormod's Crypt|Walking Ballista"></mtg-cards>


#### Cloudpost Ramp (<1%)

<mtg-cards names="Cloudpost|Glimmerpost"></mtg-cards>

Can have a green splash for Crop Rotation and sideboard Veil of Summer.
Harbinger of the Seas is the best card but try to setup a Force of Will in case they have Dismember post board.
Consign to Memory is also very strong here but they are very threat dense so you need a clock as well.
A blue splash for Stock Up and Force of Will is currently getting popular and is very hard to beat due to its extreme grind power.

##### Videos

<youtube-video id="94-4G2___5o" t="5572"></youtube-video>
<youtube-video id="94-4G2___5o" t="7968"></youtube-video>
<youtube-video id="ubp8N8VCSYQ"></youtube-video>
<youtube-video id="GwVbDaAelSQ" t="390"></youtube-video>

### Cephalid Breakfast
<mtg-cards names="Cephalid Illusionist|Nomads en-Kor|Shuko|Urza's Saga|Narcomoeba|Dread Return|Thassa's Oracle"></mtg-cards>

#### The Combo
At its heart, Cephalid Breakfast is an A+B combo with one A (Cephalid Illusionist) and two B's (Nomads en-Kor and Shuko).
Once both A and B are on the battlefield, the Illusionist can be repeatedly targeted and thus mill the owner's library in groups of three.
Cabal Therapy, if played, can provide additional protection as long as there are enough bodies to still allow Dread Return later.

#### Stopping the Combo
Illusionist + Nomads can mill at instant speed on top of your removal spells so you have to act when the second one is still on the stack.
Illusionist + Shuko can be interrupted at any time so you have the option of letting the opponent go through most of their deck so for example further fetch lands may not have targets anymore, though the exact best point is hard to determine.
Saving Force of Will for Dread Return is tempting but can backfire if they have Cabal Therapy and guess correctly.

#### Frequent Rules Misunderstandings

* Shuko does not need a second creature to equip, you can just reequip the same Illusionist over and over.
* Nomads en-Kor can use their ability even with no damage currently being dealt.
* Kaldra Compleat does not exile if the creature dies from combat damage.

#### A short history of Breakfast vs Tempo since 2023

<mtg-cards names="Stoneforge Mystic|Kaldra Compleat|Step Through|Cabal Therapy|Teferi, Time Raveler|Orim's Chant"></mtg-cards>

You may know me as an UB Tempo only player but I got my first ever MTGO trophy with Cephalid Breakfast and heavily played the deck in 2023 after Expressive Iteration was banned in March and before Bowmasters released on June, and it felt extremely strong at that time.
The prevalent build at the time included Stoneforge Mystic which could either race with Kaldra or fetch Shuko for the combo, Teferi, Time Raveler to bounce enemy Murktides and protect the combo, Orim's Chant to stop removal for the combo turn and two Underground Seas to hardcast Cabal Therapy and Dread Return in an emergency.
I felt that the matchup vs the then dominant URx Tempo variant favored them with equal experience, as a quick clock paired with Daze, Force and Wasteland is ideal vs a fragile A+B combo that can even be broken up with creature removal spells like Lightning Bolt.
On the other hand, Breakfast can slow down Tempo with white removal, stall with Teferi, draw interaction out with Stoneforge Mystic and construct tokens and protect the combo with Orim's Chant if Breakfast can amass enough mana.
It was very intricate and still testing, where mistakes in risk assessment and spell sequencing by the Tempo opponent could be punished enough to make it favored vs the average tempo player, as it asks a lot of difficult questions.
However with the release of Orcish Bowmasters the balance was broken.
No longer could an early Nomad just sit their threateningly and slow down your opponent just by existing.
Now, Bowmasters could just kill the combo creatures just as a side effect and stop Breakfast from slowly cantripping to an unbeatable hand.
When Nadu was released much later, the deck ditched Underground Seas for a green splash and became one of the worst matchups for UB Tempo because they could often just ignore Illusionist completely and just rely on their unbeatable lategame engine of Nadu.
Since the ban of Nadu I rate the matchup as very favorable again, as UB has gained so much card advantage with Tamiyo and Flow State along with Bowmasters, that you can hedge for the combo and actually include grave hate again without risking just losing to Nadu.

#### Strategy
If the Tempo player goes for early pressure and taps out for a threat, Breakfast can have a (Daze, Force) protected win as early as turn 2.
On the other hand if the Tempo player is too timid and keeps up interaction, their fair half whatever that might be (Teferi, and construct tokens, ...) can take over.
Similarly, graveyard hate can instantly win the game against an unprotected combo but can also be useless against Stoneforge Mystic and Saga constructs.
IMHO, the best strategy for Tempo is to know exactly what Breakfast is potentially capable of, which cards they typically play in which numbers and take calculated risks early.
Example: Breakfast plays T1 Ponder, no shuffle, pass OTP and we have a hand with no countermagic, a Nethergoyf and a Fatal Push.
It is impossible for Breakfast to win T2 if they didn't play Shuko or Nomad's En-Kor T1 unless they have a Lotus Petal, which they rarely play and even then only as a one or two-off.
Thus I would always jam the threat here and accept the minuscule chance of losing on the spot.
Similarly, I would currently disrespect a potential Memory's Journey unless I saw a Tropical Island.
Breakfast has a horrible mana base with three colors and Urza's Saga so Wasteland is extremely strong.
Sometimes you can just Wasteland a dual and let their Urza's Saga go away without them being able to produce a single construct as they don't usually play Ancient Tomb.

#### Don't Concede Early
One of the most frequent mistakes is to concede to Breakfast the instant the A+B combo hits the battlefield, as the deck has a lot of fail cases.
Maybe they are scared that you have interaction and wait to assembly more protection until you actually find a way to break up their combo.
Maybe they have Narcomoebas in hand and cannot create enough bodies for Dread Return.
Maybe they have Dread Return in hand and cannot even win.

#### The Ponder No-Shuffle Bluff

Playing UB Tempo vs Breakfast can be nerve-wracking for both sides, because any misstep can be instant game over.
For the Tempo player, when they get comboed out and for the Breakfast player, when they mill their whole deck and their Thassa's Oracle gets removed from the game.
Similarly, Orcish Bowmasters or creature removal late in the combo (when comboing using Shuko) can also strand the Breakfast player in a dire situation.
Thus, Breakfast can sometimes have the combo available but wait for protection if there is not too much pressure.
I once had an interesting situation where as UB Tempo my opponent had a Cephalid Illusionist on the battlefield and a Saga on 2 counters.
I had no way to stop the combo and tapped out for a Ponder which included Nihil Spellbomb (but a Fatal Push would have had the same effect).
While a Ponder shuffle had a chance of finding a way out, the shuffle would signal the opponent that I was most probably easy prey.
Misclicking the Ponder, I fat-fingered into a brilliant bluff on accident, signaling free interaction like Surgical, Faerie Macabre or Snuff Out, which caused the opponent to pass the turn with the combo in play and allowed me to play the Nihil Spellbomb.

#### Videos

<youtube-video id="cQAHgwzGWTA" t="120"></youtube-video>
<youtube-video id="w5DLsaJbYyA" t="2507" ></youtube-video>

The advice below is from the Nadu dominance era and are thus partially outdated:

Minyafriend:
Breakfast I find to be pretty good as we are fairly well equipped to deal with their creatures.
Just pay attention to what their next turn could be and if you can play around it do so.
T2-T3 are sensitive times where you can just lose games you shouldn't out of the blue if you are careless.

#### Sideboarding

Games can go long so:
Out: daze In: removal

Their manabase is shaky so it is reasonable to think OTP daze can be useful.
Just pay attention to how the opponent plays.
I rarely if ever bring it in but is Consign considerable so you don't lose to saga tokens and Thoracle trigger?
If you play Harbinger then I would not bring consigns in.
I think you can beat this deck without the Consign but I'm starting to wonder, some breakfast players are even bringing in Soul Cauldron.

<mtg-cite name="Eco">Against Breakfast, I don't bring in graveyard hate any more (keeping Nihil is good) because every card in my deck is good against them.
</mtg-cite>

##### In
<mtg-card name="Sheoldred's Edict"></mtg-card>
Sheoldred's Edict is nice because it does not target so it can sometimes trade 1 for 1 with Nadu.

##### Out
I used to board out Nethergoyfs to go for a control play style with Harbinger as the finisher but after the Saga rules change this is more risky and is also weak into Teferi uptick + combo next turn.

### Hybrid Decks

Eco:

Breakfast / Tempo DD / Reanimator sideboarding:
These decks are good because they ask tough questions of their opponent.
Against Breakfast, I don't bring in graveyard hate any more (keeping Nihil is good) because every card in my deck is good against them.
Thoughtseize, Push, Force, Bowmasters. Tempo DD with Tamiyo, Barrowgoyf and Murktide, I'll have removal spells for + Forces.
Reanimator is the same logic; graveyard hate, removal spells and Forces.


### Doomsday
<mtg-cards names="Dark Ritual|Doomsday|Thassa's Oracle"/>

*TODO: update, this was written in frog times*
Its pure combo version, Turbo Doomsday is a fast and resilient combo deck where your classic tempo plan of early threats + disruption works well.
One of the few matchups where Grixis is much better as they rarely have Wasteland to punish a greedy mana base and Pyroblast, Lightning Bolt and Molten Collapse (hits Tamiyo in both forms, and other creatures) are really good against them.
Still, we are a tempo deck and they are a combo deck so we are still favored if we play tight.
Trying out Doomsday yourself really helps to understand what they try to do and how to prevent that.

However many Doomsday pilots choose to include tempo or control elements, which changes again after sideboarding, making sideboarding and playing against them a high-skill affair. It takes more skill for them to beat you but most Doomsday players are experts, so never underestimate them and always give your best at any moment, as they might surprise you and win at any time if you make a single mistake.

Online it is really important to look them up as seeing their exact decklist is crucial to best line up your cards with theirs. In paper at least you see most of their preboard configuration after Doomsday, though they might hide some critical card on the bottom of the pile.
If I know their sideboard includes lots of creatures, I assume they are bringing them in because they are at their best versus tempo, so I assume they are cutting combo cards.
While versions are on a spectrum, here are some general archetypes:

Turbo tries cast actual Doomsday at all costs with cards like Personal Tutor, Cabal Ritual and Vexing Bauble.
Control can include The One Ring and splash green for Veil of Summer (quite good against blue-black) and white for Teferi, Time Reveler.
Tempo is currently very popular and can partially or even completely sideboard out of the combo for creatures such as Tamiyo, Murktide Regent and finally Barrowgoyf, which mostly replaced Sheoldred, the Apocalypse.

In general you want to focus on creatures removal against tempo but reduce removal and
As sideboarding depends so much on their configuration, here are some card specific tips:

Counterbalance, Orcish Bowmasters and Tamiyo are amazing against all versions and should always stay/be brought in.
Murktide Regent can be cut against turbo as it attacks on T4 at the earliest where the Doomsday player may already have won.
Creature removal obviously depends on their creatures. It's not worth bringing it in only against Thassa's Oracle and hard cast Street Wraith. However in most cases they will bring in at least some creatures, so cutting all removal is very risky. Black removal mostly hits all their creatures, though
Hard grave hate like Faerie Macabre is never worth it, though Surgical can be brought in as a hail Mary to shuffle their deck post Doomsday (or exile Doomsday after you discard or counter the first one) if they include so few creatures that you can sideboard out so much removal that you have nothing better to bring in.
Value grave hate like Nihil Spellbomb and Unlicensed Hearse is only good against Murktide Regent, though it can also sometimes shrink Barrowgoyf. Unlicensed Hearse can also grow and eventually kill them.
Force of Will may be boarded out if you think they take out the combo completely, though I still like it as it can efficiently answer Dark Ritual + X on card parity.
Force of Negation is great against turbo and control, e.g. if you see Personal Tutor, Cabal Ritual, The One Ring, Teferi, Vexing Bauble(?).
Stifle works both against Fetchlands and against the Oracle trigger, so if you have it I would always keep it.
Consign to Memory

<mtg-cite name="Eco">
Vs Doomsday you should look for Personal Tutors, Cabal Rituals and 2nd green cycler+2nd Street Wraith.
If they have those, they are focused on Combo.
If they have creatures, you can trim a Wasteland and not bring in Consign.
</mtg-cite>

### Boros Energy
<mtg-cards names="Goblin Bombardment|Guide of Souls|Ajani, Nacatl Pariah"></mtg-cards>

#### Sideboarding
Grindy go-wide aggro deck that we are disadvantaged against without board wipes, so I would currently run one or two, with Massacre being the absolute best and Toxic Deluge having more overlap if you also face non white go-wide decks like Elves.
Sometimes winnable without a board wipe if you get an engine (Tamiyo, Barrowgoyf, Kaito) into play ahead of them, then you may be able to keep their board clean and outvalue them.

##### In
Barrowgoyf is the perfect creature for matchups like this but they also have a lot to deal with it like Swords to Plowshares and Static Prison, see if you can play around Galvanic Discharge at least.

* Barrowgoyf
* removal
* Hydroblast
* Massacre, Toxic Deluge and other board wipes like Engineered Explosives if you have them

##### Out

* Daze
* Nihil Spellbomb
* Brazen Borrower

### Goblins (<1% Meta game)

<mtg-cards names="Cavern of Souls|Aether Vial|Goblin Lackey|Broadside Bombardiers|Goblin Matron|Muxus, Goblin Grandee"></mtg-cards>

If you see green-producing lands, they may be on Food Chain (rare), adapt accordingly with more countermagic.

Similar to Boros Energy in that they are a go-wide aggro strategy but their creatures are weaker individually and have better synergy, such as Lackey into Muxus.
Bring in in removal, Barrowgoyf and Blue Blasts, board wipes if you have them.
Board out Nihil Spellbomb and Daze, shave Wasteland.
If possible I would play around Blood Moon but not if it puts you too far behind as they don't always have it in the sideboard and may not bring it in.

#### Videos

<youtube-video id="94-4G2___5o" t="2565"></youtube-video>

### Death and Taxes

<mtg-cards names="Aether Vial|Stoneforge Mystic|Phelia, Exuberant Shepherd|Recruiter of the Guard|Overlord of the Balemurk|Skyclave Apparition|White Orchid Phantom|Solitude|Swords to Plowshares|Thoughtseize"></mtg-cards>

<youtube-video id="X17fCga0pWE" t="4760"></youtube-video>
<youtube-video id="r_pYbcq92_c" t="3369"></youtube-video>

The prototypical anti-tempo deck but can sometimes be beaten with a quick card advantage engine and boardwipes after sideboarding.
Be careful with the timer as the games are ultra grindy and there are lots of combat tricks to think about which your opponent will have more experience with.
Often combined with Yorion as a finisher which buries us in value by blinking all their permanents with enter the battlefield abilities.

#### Sideboarding

##### In
<mtg-cards names="Massacre|Toxic Deluge|Engineered Explosives|Consign to Memory|Barrowgoyf|Sheoldred's Edict"></mtg-cards>

Boardwipes are your best bet (and Massacre is the best of those) but I have often lost to their insane card advantage even when drawing two Massacres.

##### Out
<mtg-cards names="Force of Will|Daze|Orcish Bowmasters"></mtg-cards>

While they have absurd amounts of card advantage, it doesn't involve drawing cards, so we board out Orcish Bowmasters.
The initial Bowmaster ping alone isn't worth it because the number of one-toughness creatures in the new white-black builds is usually limited to four Recruiter of the Guard and a single Flickerwisp, which still get their ETB effect, and Lion Sash, which they can grow.
Bowmasters can still prevent those cards from being flickered or surprise block a Phelia.

<mtg-cards names="Thalia, Guardian of Thraben|Esper Sentinel|Mother of Runes|Orcish Bowmasters"></mtg-cards>

If they play an older mono white variant with more one-toughness one drops like Thalia and Mother of Runes you can keep Bowmasters in.




### Cradle Control (1% Meta game)

<youtube-video id="r_pYbcq92_c" t="7791"></youtube-video>

### Example Decklist
Austrian Challenge @ Gamestore (Linz, Austria) 1st place by Simon Ritter 2025-06-21

* 2 Forest
* 2 Bayou
* 2 Windswept Heath
* 2 Wooded Foothills
* 2 Misty Rainforest
* 2 Verdant Catacombs
* 2 Dryad Arbor
* 4 Gaea's Cradle
* 1 Lair of the Hydra
* 2 Talon Gates of Madara
* 1 Bojuka Bog
* 4 Noble Hierarch
* 4 Ignoble Hierarch
* 1 Sylvan Safekeeper
* 4 Wight of the Reliquary
* 3 Keen-Eyed Curator
* 1 Collector Ouphe
* 1 Atraxa, Grand Unifier
* 4 Thoughtseize
* 4 Once Upon a Time
* 4 Green Sun's Zenith
* 3 Natural Order
* 1 Grist, the Hunger Tide
* 4 Elvish Reclaimer

#### Sideboard
* 4 Snuff Out
* 4 Endurance
* 1 Wasteland
* 1 Urza's Saga
* 1 Pithing Needle
* 3 Force of Vigor
* 1 Gaddock Teeg

A fair Green-Black creature deck with a lands subtheme, sometimes with Natural Order for Atraxa.
Like most fair non-blue creature decks, it is structurally advantaged against blue tempo decks.
It doesn't require critical mass so they aren't stopped by Force of Will and they have mana dorks so they aren't that impacted by Daze and Wasteland.
Still I would keep Force of Will in for tempo because you are disadvantaged in the late game.
It is hard to beat for Tempo without board wipes like Rough/Tumble due to their large number of creatures.

They have a slew of combat tricks that they are probably much more experienced with than you so think twice before blocking a seemingly stupid attack.
Putting any land from their library into play with Elvish Reclaimer and Wight of the Reliquary can do the following:

<mtg-cards names="Bojuka Bog|Elvish Reclaimer|Wight of the Reliquary|Gaea's Cradle|Dryad Arbor|Talon Gates of Madara"></mtg-cards>

* Bojuka Bog can shrink your Nethergoyf
* Lands in the graveyard grow Elvish Reclaimer.
* Creatures in the graveyard grow Fiend Artisan (rarely played) and and Wight of the Reliquary
* Gaea's Cradle provides a burst of mana, e.g. for an Endurance
* Dryad Arbor can block.
* They may play Talon Gates of Madeira to phase out a creature but rarely.
* However they usually don't play Dark Depths and Maze of Ith.

* They also have Orcish Bowmaster, Endurance and (Ig)noble Hierarch so think twice before exposing your seemingly safe Kaito.

On the positive side they can't interact with countermagic outside of Veil of Summer.
Also they can't block fliers outside of Endurance and Birds of Paradise (rarely played).

They usually seem to have enough mana so I board out some Dazes and often leave the mana dorks alone though it depends on the situation.
Orcish Bowmaster is nice even though they don't draw many cards but you can kill (Ig)noble Hierarch, Birds of Paradise and so on.
Be careful not to confuse Wight and Knight: Wight sacrifices creatures and grows with them in the yard, Knight sacrifices plains or forests and grows with lands in the yard.
Grist is really confusing: You can't Force of Negation it, Grafdigger's Cage doesn't stop it from coming into play, it grows Wight. But when it's in play you can't kill it with creature removal. Grist is very dangerous because if it gets going you never get any creatures into play and you lost the game.
At least you can hit it with Orcish Bowmasters, attack it with a flyer (if Grist doesn't kill it, maybe a Brazen Borrower), but best to just counter it or the Green Sun's Zenith for 3.
They play 4 Green Sun's Zenith so it may be worth it to board in Grafdigger's Cage so they can only get Grist and a GSZ for 4 mana you can hopefully Daze or Force at that time.
Due to the low play rate it's not worth it to play sideboard hate specifically for them but there is some overlap like Toxic Deluge.
Traditionally, Submerge is often played in tempo if you expect lots of green creature decks but with black removal not caring about the toughness of creatures, UB does rarely play it.
Hard graveyard hate like Surgical Extraction is not worth it due to it being card disadvantage but graveyard hate that can also be a threat is very useful to shrink their X of the Reliquary, for example Emperor of Bones or maybe Unlicensed Hearse or even Nihil Spellbomb.
You can block a big creature with Tamiyo and then brainstorm to flip it before damage. If they have Orcish Bowmasters their trigger goes on the stack first and Tamiyo flips first and fizzles the triggers.

### Maverick (<1%)
Similar to the creature part of Cradle Control with a single Cradle and a white splash for Swords to Plowshares and Knight of the Reliquary instead of or in addition to Wight of the Reliquary.
Hard to say exactly what they play as it is pretty rare so keep your eyes open for cards like Stoneforge Mystic, Thalia, Guardian of Thraben, Mother of Runes and maybe even the Dark Depth's Combo.

They play Wastelands so start with basics to keep from falling behind in tempo.
Additional tricks:
Lands in the graveyard grow Knight of the Reliquary (+2/+2 through a Fetchland)
Karakas can bounce a legendary creature such as Tamiyo.

Sideboarding: Similar to Cradle Control
* In: Barrowgoyf, Hearse, Submerge, Emperor of Bones, Orcish Bowmasters, all the spot and mass removal, e.g. Fell, Shoot the Sheriff, Go for the Throat, Sheoldred's Edict, Toxic Deluge, Threads of Disloyalty (they have enchantment removal though), Submerge.

*TODO: update*
With the example list I would -1 Wasteland -4 Daze -1 Nihil Spellbomb +1 Hearse +1 Barrowgoyf +1 Sheoldred's Edict +1 Toxic Deluge +1 Long Goodbye +1 Brazen Borrower
Their Plan: Their plan is already good so they won't change much, probably Collector Ouphe out and Choke in.

### Elves (<1%)

<mtg-cards names="Heritage Druid|Nettle Sentinel|Glimpse of Nature|Allosaurus Shepherd|Gaea's Cradle|Green Sun's Zenith|Natural Order|Atraxa, Grand Unifier|Craterhoof Behemoth"></mtg-cards>

<youtube-video id="IhcxBU4w1v8"></youtube-video>

Marquee Legacy creature combo + value deck a long time ago that got powercrept out of the top decks over time, then Orcish Bowmasters caused most Elves players to switch to Cradle Control.
Their main Glimpse of Nature combo gets destroyed by Orcish Bowmasters so they probably board that out.
If go wide creature strategies ever become a significant factor in your meta you can crush them with 1-2 Toxic Deluge in your sideboard but the power level of UB tempo is so high that you can often win without any board wipes.
Still structurally advantaged against midrange and tempo due to them going wide, producing enough mana so Daze and Wasteland aren't as strong, having some tricks against removal and Allosaurus Shepherd turning off your countermagic.
Also if you aren't a long time Legacy player you probably lose a few games at first due to falling for their various tricks or misjudging which of their various plans they are trying to go for.

They have multiple plans though as a non-blue deck they can't always choose which one they go for, you should learn them to identify pressure points for your interaction:

#### Glimpse Combo

<mtg-cards names="Heritage Druid|Birchlore Rangers|Nettle Sentinel|Glimpse of Nature|Gaea's Cradle"></mtg-cards>

As they don't usually play Veil of Summer, Orcish Bowmasters destroys this combo.
If you don't have that, killing Heritage Druid often prevents them getting too much value.
You can also Force the Glimpse though that may be a bluff, for example if they already made their land drop to play around Daze and cannot threaten a Heritage Druid activation.
Daze on Glimpse can also be worth it if they are low on mana.

#### Grind Mode

<mtg-cards names="Allosaurus Shepherd|Elvish Visionary|Wirewood Symbiote|Eladamri, Korvecdal|Quirion Ranger|Dryad Arbor|Grist, the Hunger Tide"></mtg-cards>

They can nullify most of your interaction and try to accumulate value over time while stalling your ground offensive by bouncing Elves with Wirewood Symbiote and Dryad Arbor with Quirion Ranger.
A quick and large Murktide can often kill them before they accrue too much value.
Spot removal needs to kill Wirewood Symbiote first as it cannot bounce itself unless they make it an Elf (like Mirror Entity, which no one plays in Legacy anymore).

#### Big Creature

<mtg-cards names="Natural Order|Atraxa, Grand Unifier|Craterhoof Behemoth|Allosaurus Shepherd|Gaea's Cradle|Eladamri, Korvecdal"></mtg-cards>

Whether you can FoW or FoN a Natural Order probably decides who will win or lose that game.
If they have an Allosaurus Shepherd, you can kill it while Natural Order is on the stack and then counter.
They can also just get enough mana to hardcast Craterhoof or sometimes even Atraxa using the colored mana from Birchlore Rangers.

#### Sideboarding

##### In
<mtg-cards names="Toxic Deluge|Engineered Explosives|Sheoldred's Edict|Grafdigger's Cage|Force of Negation"></mtg-cards>

* any mass removal has extreme value
* any spot removal, even Sheoldred's Edict which often doesn't kill what you want but at least they can't use bounce tricks
* Cage stops both Green Sun's Zenith and Natural Order (except for Grist)

##### Out
<mtg-cards names="Nihil Spellbomb|Barrowgoyf|Baleful Strix|Daze"></mtg-cards>

Barrowgoyf is too easy for them to stall.
Even with Wasteland, Daze is hard to keep active on the draw due to Gaea's Cradle and Heritage Druid.
On the play you can also keep Daze in and not bring in FoN, especially if you have Cage.

##### Their Plan
<mtg-cards names="Glimpse of Nature|Endurance|Keen-Eyed Curator|Choke|Abrupt Decay"></mtg-cards>

Due to Orcish Bowmasters they probably board out Glimpse of Nature and bring in Endurance and Keen-Eyed Curator to both handle your graveyard synergies and present threats that don't need synergy.
They may also bring in Choke so fetch a basic swamp if it doesn't hinder your game plan too much.
They may also board out some or all Dryad Arbor as I feel it is not as impactful.

### Mono Black Aggro / Black Stompy (<1% Meta game)

<mtg-cards names="Moonshadow|Super Shredder|Nethergoyf|Dauthi Voidwalker|Hymn to Tourach|Barrowgoyf|Opposition Agent|Dark Ritual|Volrath's Stronghold|Wasteland"></mtg-cards>

<youtube-video id="5AwtoVA4y0A" t="2080"></youtube-video>

Grindy fair deck that aims to win a battle of attrition.
Even though Force is a two-for-one I would still keep it, sometimes you can protect an Engine like Tamiyo or Kaito long enough to outvalue them.
Be careful with fetching and brainstorming, they could Dark Ritual into Bowmaster and (postboard?) Opposition Agent.
Value-grave hate like Nihil Spellbomb is fine.
Can also have a small red splash for sideboard Pyroblast.

#### Sideboarding

<mtg-cards names="Sheoldred's Edict"></mtg-cards>

##### In

* removal
* creatures

##### Out

* Daze

### Burn
<mtg-cards names="Lava Spike|Goblin Guide|Fireblast|Monastery Swiftspear|Eidolon of the Great Revel"></mtg-cards>

Good matchup if you have enough Barrowgoyfs.
Can also race with Nethergoyf.

#### Sideboarding

##### In

<mtg-cards names="Barrowgoyf|Hydroblast|Force of Negation|Flusterstorm"></mtg-cards>

Consign to Memory against Rift bolt may also be worth it and it pitches to Force.

##### Out

<mtg-cards names="Thoughtseize|Orcish Bowmasters"></mtg-cards>

You can also shave on Wasteland but Barrowgoyf T3 is important.

Their plan:

They will bring in Pyroblast.
Sometimes they have Roiling Vortex or Ensnaring Bridge so I would keep a Brazen Borrower in if there isn't anything better.

<mtg-cards names="Pyroblast|Roiling Vortex|Ensnaring Bridge"></mtg-cards>


### Black Pox

<mtg-cards names="Smallpox|Liliana of the Veil|Karn, the Great Creator|Urza's Saga|Leyline of the Void"></mtg-cards>

Ultra grindy creatureless matchup which you may win on the clock on MTGO if they go for Ensnaring Bridge, but in paper you have to play fast and be ready to call a judge to prevent slow play.
They have lots of creature removal but struggle with planeswalkers, so going for a quick Tamiyo ultimate may help.
Ensnaring Bridge is annoying but can sometimes be handled using creative thinking.
Besides preparing a lethal attack (take Sudden Edict into account) and then using Brazen Borrower, you can for example create Kaito emblems for a few turns and Ninjutsu it from a Tamiyo or use one of the many other ways you have to shrinking and growing your creatures before and after the attack.
As the deck is rarely played competitively expect lots of variations and adapt to what you see.

#### Sideboarding

##### In

<mtg-cards names="Barrowgoyf|Brazen Borrower // Petty Theft|Sheoldred's Edict|Force of Negation"></mtg-cards>

##### Out

<mtg-cards names="Daze|Fatal Push|Orcish Bowmasters"></mtg-cards>

### BG Loam Pox

<mtg-cards names="Smallpox|Life from the Loam|Mox Diamond|Thoughtseize|Witherbloom Command|Grist, the Hunger Tide|Orcish Bowmasters|Hogaak, Arisen Necropolis|Urza's Saga|Wasteland|Eumidian Hatchery"></mtg-cards>

A mixture between lands and Pox, so a lot of similar things apply:

* Force of Negation stops Life from the Loam for good
* Kaito and to a lesser extent a flipped Tamiyo are hard for them to handle
* Fatal Push is of very limited value.
* "normal" creatures like Nethergoyf and Murktide Regent have trouble getting though.

However the deck has neither the explosive Exploration draws, the 20/20 Marit Lage, nor the extreme grind power of black Pox.
They also lack the land tutors and utility lands like Karakas, Maze of Ith and The Tabernacle at Pendrell Vale.

Unlike vs lands, Orcish Bowmasters has a lot of use here:
* to kill their Bowmasters
* to enable Kaito (most of the time return the Bowmasters, not the token)
* to prevent Hogaak from being cast if they have no other creatures, cast yours with their Bowmasters trigger on the stack, so they never have an empty stack and two creatures to cast Hogaak
* as sacrifice fodder to protect your more important creatures

Fetch basics unless you see Ghost Quarter.

#### Sideboarding

##### In

<mtg-cards names="Barrowgoyf|Brazen Borrower // Petty Theft|Sheoldred's Edict|Force of Negation|Engineered Explosives|Unlicensed Hearse"></mtg-cards>

Gravehate in general is quite important because Loam and Hogaak are the inevitability engine of their deck, however your Nihil Spellbombs should be enough, boarding in Faerie is probably overkill.

##### Out

<mtg-cards names="Daze|Fatal Push"></mtg-cards>

##### Unsure

<mtg-cards names="Harbinger of the Seas|Surgical Extraction"></mtg-cards>

#### Videos
<!--<youtube-video id="5AwtoVA4y0A" t="28"></youtube-video>-->
<youtube-video id="ztrR7xJKJFg" t="4283"></youtube-video>

### Dredge (<1% Meta game)

<mtg-cards names="Golgari Grave-Troll|Stinkweed Imp|Bridge from Below|Poxwalkers|Cabal Therapy"></mtg-cards>

<a href="https://www.mtggoldfish.com/deck/visual/7366599">Sample List</a>

A unique graveyard deck that requires very specific answers to beat but you shouldn't tune your sideboard in an open field because almost no one except MafuzVanGogh currently plays it.
After the entomb ban mainboard grave hate is way down so this deck may become a lot better.
How good the matchup is depends on the amount and type of grave hate you have.
The deck takes a few turns to really go off but is quite resilient so you need to nuke the graveyard repeatedly or clock them fast.
2-3 mainboard Nihil Spellbombs really help here.

Play carefully, focus on sideboard, mulligan, early turns.
Don't let spells through too quickly, think what you want to counter! E.g. against most other decks you often let LED resolve but here you should counter it.
Mulligan for grave hate, they are the beatdown.
If you don't have grave hate, stick early threats, counter their enabler (anything that discards cards) and try to kill them quickly.
Be careful with Thoughtseize if they are low on cards because you might win them the game by being forced to discard a dredger.
They may have a Dread Return for Thassa's Oracle combo finish.

#### Sideboarding

##### In

<mtg-cards names="Nihil Spellbomb|Grafdigger's Cage|Unlicensed Hearse|Force of Negation|Hydroblast|Barrowgoyf|Consign to Memory"></mtg-cards>

Hydroblast counters Faithless Looting, Ox of Agonas and postboard Shenanigans, but there are also versions without red so pay attention to their build, thankfully you often see a lot of cards in their graveyard.
Barrowgoyf may seem strange against a combo deck but they often kill you with a large swarm of creatures and may even board out Thassa's Oracle, and Barrowgoyf stabilizes extremely well.
One Barrowgoyf alone may not be enough if they really go off but in conjunction with a second one or something like Engineered Explosives it can often give you enough time.
Be careful of going down so low that they can finish you with Narcomoeba.
Consign to Memory only has a few targets like Lion's Eye Diamond but it's probably still worth bringing in.

##### Out

<mtg-cards names="Fatal Push|Snuff Out|Orcish Bowmasters"></mtg-cards>

Spot removal should be boarded out because it's more important to stop them from going off in the first place.
Orcish Bowmasters is useful to remove Bridge from Below but I haven't found a less useful card to cut instead.

* Their Plan: Win game 1 and hope to get one of the postboard games.


### Brews and Rare Decks

WUR Minotaurs:
<youtube-video id="5AwtoVA4y0A" t="28"></youtube-video>
BUG Reanimator Beans:
<youtube-video id="5AwtoVA4y0A" t="6697"></youtube-video>
GB Rumble Painter:
<youtube-video id="r_pYbcq92_c" t="31"></youtube-video>
GBW Cosmogoyf Helm:
<youtube-video id="ztrR7xJKJFg" t="2821"></youtube-video>
Esper Vial:
<youtube-video id="w5DLsaJbYyA" t="3585" ></youtube-video>

## How to Improve

| Extremely Important | MTGO, play a **LOT**  |
| Helpful | Local Events, Pair Playing, Focused Practice, Study Decklists, Group Training Programs, Coaching |
| Marginal Gains | Watch Gameplay Videos  |
| Just for Fun | Podcasts |
| Waste of Time | Twitter and other social media |

### Local Events
If you are fortunate enough to have local Legacy events like FNMs, those are a great place to have fun and improve!

### Buy into MTGO and play lots of Leagues!
As someone without Legacy events in my city, MTGO has been a total game changer for practice volume and matchup variety.
For over ten years, I was playing maybe once a month, now I can play every single day if I have the time and getting MTGO is my number one advice for getting better.
Even if there is a small event in a nearby city, spending 9 hours on the train and in the venue and paying the tournament entry fee, just to play 4 matches of Legacy,
is just so inefficient, when you can spend the day with your family instead and can still get a full 5 match league in at the evening or most of the day and the 5 p.m. challenge once a week.
However I still love to attend larger paper events if we can organize a trip, as it's just much more fun.

The reason I waited so long to buy into MTGO was that I did not want to support the borderline predatory business model;
paying 500+ € just to play the cards you already own in paper just seems extremely greedy in comparison to games you buy once for like 50 €, and then they even charge ~10 € per league, outrageous!
However once I bought the deck and played a few leagues, I realized that with just a slightly positive win rate you never run out of play points to play leagues,
and can even sell of excess chests to buy new cards,
so if you get over the large initial investment and play a competitive deck reasonably well, you never have to buy tickets again.
However if you are completely new to Magic, play a lot of Leagues and have a very low win rate, you burn through a lot of money, in which case it may be better to play paper with proxies or in the MTGO practice room.
I initially used the cardhoarder renting service but with 10% interest per month it is extremely costly so I recommend buying the cards as quickly as possibly.

### Focused Practice
Magic is a complex game with many different skill areas that you can't focus and don't have the time go in depth all at once,
such as mulliganing, sequencing, clock management, combat math, role assessment or bluffing.
For a long time I was way too stubborn to mulligan until I sat down and played a League just concentrating really hard on my starting hands and how they probably play out.
Start with your weakest areas ask for help if you are not sure.

### Pair Playing
Inviting a friend over or sharing your screen on a voice call while playing a League is both fun and effective!
While doing this is illegal and will get you disqualified in a Go (board game) online tournament, I have done and seen other people do it lots of time in Magic without anyone complaining, it is totally legal as far as I know.

### Analyze your Games
It can be boring, but watching your League replays or video recordings can help you find lines that you didn't see during a stressful match, plays that were correct but didn't work out and plays that were wrong but weren't punished.
Getting a basic understanding of probabilities and calculating the exact numbers with a few examples can help you get a ballpark estimate in a real game later where you can't pull out a hypergeometric calculator.
For example, assume being on the draw with two Mishra's Baubles, Force, two Ponders, a Thoughtseize and a Wasteland vs Oops or Necrodominance combo.
They will probably work through your single interaction given time, but don't always have the protected win T1.
How likely are you to find a mana source or a second Force T2?

### Study Decklists
Again, boring, but consulting e.g. <https://www.mtgtop8.com/format?f=LE> while playing a League against a deck helps learning in which matchups you need to play around Wasteland and other cards.

### Coaching
If you take improving really seriously, play a lot, ask friends, play together, analyze replays, have an open mind and still get stuck,
you can think about paying for coaching as a last step.
It's the most time efficient way to get better but also the most money inefficient one, so if you have lots of money and little time then you may also flip the order just get coaching regularly,
like you would schedule a weekly piano lesson, but as someone with limited funds I use those to send my kids to music school instead and only take coaching if I have a clear problem that I can't solve on my own.
I took two sessions with ecobaronen who is an amazing coach and found them extremely helpful.
It can however also uncover problems that you didn't even know you had.
For example, before the coachings I never even thought about how my play tells a story to the opponent, for example shuffling or not shuffling a Ponder.

### Group Training Programs
Unlike Soccer, Chess or Maths, there aren't a thousand UB Tempo summer camps you can attend.
The only training programs I know are the EU and NA Tempo Teams from ecobaronen, leading up to their respective Eternal Weekends.
Ask on the Discord if you want to know more about it.

### Watch Gameplay Videos
It's much less learning per hour than playing yourself, but you can do it while doing chores in the house, in the bathtub, on a train or wherever.
Most effective is to alternate playing, analyzing and watching other players, so you can pick up tricks and apply them in your own games.
Besides my humble offerings, the deck is sometimes covered by BoshNRoll, ecobaronen, TueBo and BeExcellent.
If you are UR-aggro-curious, I can really recommend watching Phillip aka FlipsiFlips, a very skilled, consistent and educational new content creator with great production value.

### Ask the Community
I'm not a big fan of social media and so on, and after the demise of online forums find most of the current platforms too advertisement-filled, difficult to search and time-inefficient to get better.
However Discord is at least somewhat usable for current discussions (structured long term archival still sucks IMHO) and while I don't know a specific UB Tempo community similar to the Epic Storm or Doomsday Discords,
the ecobaronen Discord (you need to be a paying Metafy member to get access) has lots of UB Tempo players that you can ask, who are very knowledgeable, up to date and helpful.
As a free alternative, if you need less of a deep-dive discussion of this deck but have more of a general question, you will probably quickly get an answer on <https://www.reddit.com/r/MTGLegacy/> as well.

### Exercises
Many Legacy players have a lot of other commitments, like job and family, which makes it hard to get enough practice games in.
These exercises allow you to practice even if you are just sitting in the tram or waiting at the doctor's office.
Also, focused practice allows you to train one area in isolation and can thus be even more effective than just playing games.

#### Mulliganing
#### First Move
On the play in the blind, how would you play those hands?
Those hands were given during the Ecobaronen EU Tempo Team EW 2025 preparation but due to it being private I won't give the "solutions" and the thoughts of the others but my own only.
Anyway, the main point is not what is right or wrong but to get you to think about the different scenarios that can happen and weigh them against each other.
Feel free to contribute your own opinions on them by editing this guide.

<ol>
<li>
<mtg-cards names="Bloodstained Mire|Ponder|Orcish Bowmasters|Daze|Thoughtseize|Tamiyo, Inquisitive Student|Wasteland"></mtg-cards>
<details>
<summary markdown="0">Kirdie's Thoughts</summary>
Marsh Flats, fetch Underground Sea, play Tamiyo.
We could lose to Wasteland but we are the Tempo deck and need to accept our role.
Starting on Thoughtseize means if they have Wasteland we are even worse off, as they are more incentivized to Wasteland us when we aren't ahead on board.
We also don't need to Thoughtseize T1 because we have Daze as protection.
Ponder T1 for lands is the cowards move that would fit better into a control deck.
We don't even know what we want to Ponder for yet besides another land.
Ponder next turn could also prepare a T3 Kaito.
Notably this is all because it's on the blind.
If we knew for example that we were facing Oops we would start with Thoughtseize instead.
</details>
</li>
<li>
<mtg-cards names="Polluted Delta|Swamp|Nihil Spellbomb|Fatal Push|Brainstorm|Thoughtseize|Tamiyo, Inquisitive Student"></mtg-cards>
<details>
<summary markdown="0">Kirdie's Thoughts</summary>
If our opponent mulls to 5 or 4 we could think about Oops and play the Spellbomb to get an instant concession into lunch break but assuming the opponent keeps 7 or 6:
This time we don't have Daze to protect both us and Tamiyo so starting on Thoughtseize seems more reasonable here.
If we are playing against combo we can take a combo piece and if we are against a fair deck we can take removal for Tamiyo.
What I don't like about this hand is that the basic swamp really limits our options on T2.
Because of our basic Swamp in hand we can think about fetching Polluted Delta for a basic island here, but then we may lose the shuffle effect after brainstorm.
Our hand is very weak to Chalice of the Void, so I think I start with Basic Swamp into Thoughtseize here.
Next turn we can play Tamiyo and Nihil Spellbomb or Push which may not be optimal in the matchup.
If they get Magus of the Moon in play despite our Thoughtseize we can get revolt by sacrificing Nihil Spellbomb.
A close second line would be to fetch basic island and play Tamiyo but if our Tamiyo gets killed we have a purely reactive hand and we also cannot stop a strong T1 play so I like T1 Thoughtseize more.
</details>
</li>
<li>
<mtg-cards names="Bloodstained Mire|Thoughtseize|Tamiyo, Inquisitive Student|Nihil Spellbomb|Ponder|Underground Sea|Force of Will"></mtg-cards>
<details>
<summary markdown="0">Kirdie's Thoughts</summary>
Similar to hand Nr. 1, I'm more inclined to start on Tamiyo if I have a free counter to protect her or us.
As Bloodstained Mire cannot fetch Island, I would start on Underground Sea + Tamiyo and force a removal spell on her.
But I could also understand starting with Underground Sea + Thoughtseize to clear the way first if we aren't comfortable Forcing a Fatal Push.
</details>
</li>
<li>
<mtg-cards names="Polluted Delta|Orcish Bowmasters|Undercity Sewers|Thoughtseize|Tamiyo, Inquisitive Student|Tamiyo, Inquisitive Student|Kaito, Bane of Nightmares"></mtg-cards>
<details>
<summary markdown="0">Kirdie's Thoughts</summary>
Fetch Underground Sea + play Tamiyo.
If she gets killed we can play another one next turn + a Thoughtseize if we draw an untapped land.
But because we have so many threats and so little interaction and might not draw land Nr 3, maybe playing the surveil land is a better move.
Thoughtseize is also a possibility.
</details>
</li>
</ol>

<details>
<summary markdown="0">Other opinions</summary>
However Eco/Andreas said that Thoughtseize on the blind T1 OTP is worth delaying Tamiyo in all those cases because it allows us to prevent strong plays from the opponent, clear the way for Tamiyo and plan out our future interaction.
</details>

#### What's The Play

##### Situations vs Oops
<a href="#whats-the-play-oops">See the Oops section</a>.

## Motivation and Outlook
I'm a big fan of long form guides and textbooks where I can just deep dive into a new topic and absorb as much as I want to whether I'm lying on the beach or standing in line at the cafeteria;
They represent some of the best educational value per time unit and are thus an obvious staple in the classroom and for a lot of subject matters like cycling, chess or cooking.
However the fast moving landscape of Magic and current business incentives rewards creators for publishing a large volume of short content about disjointed topics and entertainment-focused videos instead.
I find it frustrating and inefficient to extract educational value by searching for and jumping between Twitter posts, gameplay videos and short Patreon guides;
Even the latter don't have the space to explain the hows and the whys which is essential for a beginner to get a holistic understanding of a deck.
While I'm not a professional player or a famous content creator, I asked a lot of great players for input and hope to provide value to your learning journey, following the template of the now outdated but excellent Delver Bible by Bob Huang.
If you would still like some credentials that I'm not totally clueless and the deck is somewhat viable, here are some of my results:

* [MTGO Challenge 2nd place on 2026-08-02](https://www.mtgo.com/decklist/legacy-challenge-32-2026-08-0212849481#deck_kirdiekirdie)
* [MTGO Challenge split on 2025-07-20](https://www.mtggoldfish.com/deck/7248927#paper)
* [4/8 MTGO Challenge Top 8's 2025](https://www.mtggoldfish.com/player/kirdiekirdie)
* [11 MTGO League trophies in 2025 (1 with red splash)](https://www.mtggoldfish.com/player/kirdiekirdie)
* [7-3-1 (ID) at Eternal Weekend Prague 2024](https://mtgdecks.net/Legacy/dimir-tempo-decklist-by-konrad-hoeffner-2298804)

<mtg-todo></mtg-todo>
In the hands of better players, the deck has won some major events but never the absolute top ones like Eternal Weekend that have been won by Mystic Forge, Red Prison, Oops, Cephalid Breakfast, ... (todo)
My best guess is that to achieve the extreme win rates to top 8 those events requires a recent innovation and hard to beat cards that get banned afterwards like in the decks above: Vexing Bauble, Undercity Informer(?), Nadu, ...,
or decks that are very targeted in fighting such decks, such as RUG Delver in 2023(?).
On a positive note, this seems to keep us out of Wizard's cross hair, limiting us to splash damage and allowing us to master a fun and powerful deck for years, with Tamiyo and Flow State not even being mentioned in Wizard's ban announcements.

As I am spending a lot of time and money on this guide, my videos and related open source work, while supporting my family as a computer scientist with currently limited funding, and I am strictly against distracting you with advertisements,
contributions and donations are always very welcome.

While this guide can always be turned over by bans, new releases and meta shifts, my dream would be to get it in a complete state and publish it as printed and ebook versions as well.

[![Donations welcome](https://img.shields.io/badge/Donate_via_PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/kirdiekirdie)
**[Contributions welcome](https://github.com/KonradHoeffner/tempoguide)**

<!--
### Acknowledgements and Helpful Resources
<mtg-todo></mtg-todo>
(now included in getting better?)
* contributors
* ecobaronen discord
* ecobaronen coaching
-->


### Disclaimers
1. I refer to "UB Tempo" because that name it is most used by the community but the deck has midrange elements.
2. Stay curious and improvise. Use those guidelines only as a starting point, and adapt to the situation at hand.
3. Citations may be corrected, abbreviated, extended and updated, e.g. after bans. This is not a newspaper or scientific article, so reading experience is prioritized over accurate citation.
4. I'm not an English native speaker, corrections are welcome.
