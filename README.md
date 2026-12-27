<div align="center">

# Hackathons in Bangladesh

**A free quest log of hackathons, datathons, game jams and idea contests across Bangladesh.**

### [Open the quest log](https://hasibur-sun.github.io/hackQuests/)

<a href="https://hasibur-sun.github.io/hackQuests/"><img src="docs/preview.jpg" alt="The site's home page: a traveller with a lantern facing a ruined river fort at night, above three panels showing a character, a list of hackathons and the details of one" width="860"></a>

</div>

## What this website does

Hackathon news in Bangladesh is scattered across university sites, club pages and Facebook posts, so it's easy to hear about an event after registration has closed.

This site puts those events in one place, along with online contests that Bangladeshi teams can join. For each event it shows:

- how many days are left to register
- when and where it takes place
- who can join, and the team size
- the entry fee and the prize
- a link to the organiser's page, where you register

It's free to use, with no account and no sign-up. The design is inspired by the menus of old dark fantasy role-playing games.

## How to use it

1. **Set up your character.** Choose your class (university student, school student or professional), your region and the type of event. The list changes to match.
2. **Pick a quest.** Open an event to see its dates, fee, prize and team size.
3. **Accept it.** This saves the event in your browser and raises your level. You can also add the deadline to Google Calendar.
4. **Register.** Follow the link to the organiser's page. Accepting a quest here doesn't register you.

### The game words, in plain English

| On the site | What it means |
|---|---|
| Quest | A hackathon, datathon, game jam or idea contest |
| Gate open | You can register now |
| Gate not open yet | Announced, but registration hasn't started |
| Dungeon | The venue |
| Party size | How many people can be in a team |
| Reward | The prize |
| Cleared dungeons | Events that have finished |

### Find events near you

The dungeon map has a gate for each of the eight divisions, plus one for online events. A lit gate has something you can register for now.

<div align="center">
<img src="docs/map.jpg" alt="A sketch map of Bangladesh with a gate for each division, beside a list of finished hackathons" width="760">
</div>

## How the list stays current

- **By itself, every day:** the site works out the days left, closes registrations that have passed and moves finished events to their own list.
- **With regular updates:** the maintainers add new events and recheck existing ones, by hand or with a Claude task that searches the web.
- **With a safety check:** `tools/check.py` looks for wrong dates, missing details and broken formatting in the list.

Details come from the organiser's own page where there is one. If something hasn't been announced, the site says so instead of guessing. Each event shows where it was checked and when.

## Add or correct a hackathon

Organisers, clubs and students are all welcome to help.

- **The easy way:** [open an issue](https://github.com/Hasibur-sun/hackQuests/issues/new) with the event's name, dates and a link to the organiser's page.
- **The direct way:** edit [`data/hackathons.json`](data/hackathons.json) and send a pull request. [`UPDATE-GUIDE.md`](UPDATE-GUIDE.md) explains every field.

An event looks like this in the file, on a single line:

```json
{"id": "example-hackathon-2027", "kind": "Hackathon", "title": "Example Hackathon 2027", "org": "Example University", "place": "Sylhet", "venue": "Main campus, Sylhet", "mode": "Onsite", "who": "University", "whoText": "Undergraduates", "start": "2027-03-05", "end": "2027-03-06", "opens": "", "deadline": "2027-02-20", "deadlineNote": "11:59 pm", "registration": "open", "team": "2 to 4", "fee": "Free", "freeToEnter": true, "prize": "", "note": "", "url": "https://example.com", "source": "https://example.com", "checked": "2027-01-10"}
```

## Run it on your computer

The site is plain HTML, CSS and JavaScript, with nothing to install or build. You only need Python 3.

```bash
git clone https://github.com/Hasibur-sun/hackQuests.git
cd hackQuests
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly won't work, because browsers block it from loading the event list.

To check the list after an edit:

```bash
python3 tools/check.py
```

## What's in this repository

| File | What it does |
|---|---|
| [`index.html`](index.html) | The whole site, artwork included |
| [`data/hackathons.json`](data/hackathons.json) | The list of events, and the only file that regular updates change |
| [`tools/check.py`](tools/check.py) | Checks the list for mistakes |
| [`UPDATE-GUIDE.md`](UPDATE-GUIDE.md) | How to update the list by hand or with Claude |
| [`UPDATE-PROMPT.md`](UPDATE-PROMPT.md) | The instructions Claude follows for an update |
| [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) | Runs the check and publishes the site |

## Privacy

Your character's name and accepted quests stay in your own browser. The site has no accounts, no tracking scripts and no database. It's hosted on GitHub Pages and loads its fonts from Google Fonts, so both services receive the usual technical details of a page visit.

## Please note

- Organisers can change dates, fees and rules. Always confirm on their page before you pay or book travel.
- The list isn't complete. Events announced only on Facebook are easy to miss, so please [tell us about them](https://github.com/Hasibur-sun/hackQuests/issues/new).
- This is an independent project. It isn't run or endorsed by any of the organisers listed.

---

<div align="center">

Made in Bangladesh by [Hasibur-sun](https://github.com/Hasibur-sun)

</div>
