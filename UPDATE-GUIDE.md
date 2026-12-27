# How to update the site

There are three ways. Use whichever suits you. They all change the same file, `data/hackathons.json`, and the site address never changes.

## 1. By hand, in the browser

1. Open `data/hackathons.json` on GitHub and press the pencil icon.
2. Copy an existing event line, paste it on a new line and change the details. Every line except the last one ends with a comma.
3. Change `updated` at the top to today's date.
4. Press **Commit changes** and keep `main` selected.
5. Open the **Actions** tab. A green tick means the site is updated. A red cross means nothing changed online. Open it to see what to fix.

### What each field means

| Field | What to write |
|---|---|
| `id` | A short name with hyphens, such as `cuet-hackathon-2027`. Use each one once and don't change it later. |
| `kind` | `Hackathon`, `Datathon`, `Game jam` or `Idea contest` |
| `title`, `org` | The event's name and who runs it |
| `place` | `Dhaka`, `Chattogram`, `Khulna`, `Rajshahi`, `Sylhet`, `Barishal`, `Rangpur`, `Mymensingh`, `Online` or `Nationwide` |
| `venue`, `mode` | The exact place, and the format, such as `Online round, onsite final` |
| `who` | `University`, `School`, `Adults` (university students and professionals) or `Everyone` |
| `whoText` | Who can join, in words |
| `start`, `end`, `opens`, `deadline` | Dates written like `2027-01-31` |
| `deadlineNote` | A closing time, such as `11:59 pm` |
| `registration` | `open`, `soon` or `closed` |
| `team`, `fee`, `prize`, `note` | Short text |
| `freeToEnter` | `true` if the first round is free, otherwise `false`. No quotes. |
| `url`, `source` | The event page, and the page where you checked the details. Both start with `https://`. |
| `checked` | The date you checked it |

If something hasn't been announced, leave it as `""`. Never guess.

## 2. A friend's Claude account

Use this when the owner's Claude plan has ended. The friend needs a paid Claude plan and their own GitHub account. **Nobody should share a Claude or GitHub password.**

**The owner does this once**

1. On GitHub, open this repository, then **Settings**, **Collaborators** and **Add people**.
2. Enter the friend's GitHub username and send the invitation.

**The friend does this once**

1. Accept the invitation from GitHub.
2. Go to https://claude.ai/code/routines and create a new scheduled task. Connect GitHub if Claude asks.
3. Choose the `hackQuests` repository for the task.
4. Set a schedule, such as Sunday, Tuesday and Thursday morning.
5. Paste in everything below the line in `UPDATE-PROMPT.md`.
6. Run it once and check that the site's "last checked" date changes.

**Taking turns:** keep only one person's task switched on at a time. Before one person starts, the other pauses theirs.

## 3. Any other AI, or Claude's free plan

Give it the text in `UPDATE-PROMPT.md` and the current `data/hackathons.json`. Ask for the new lines, check them, then paste them in as in part 1.

## If something goes wrong

- **The site didn't change:** look in the **Actions** tab, then reload the page after 10 minutes. Browsers can keep an old copy for a short while.
- **A bad update went online:** open the repository's **Commits**, choose the bad one and press **Revert**.
- **A friend should no longer have access:** remove them under **Settings**, **Collaborators**.
