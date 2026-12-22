# Teen Minds Matter website and app

This is the website and app for Teen Minds Matter (TMM), a student-led mental health group in Cabarrus County, NC.

**See it live**
- Website: https://chetanlaxmipalem.github.io/teenmindsmatter/
- App: https://chetanlaxmipalem.github.io/teenmindsmatter/app/
- QR code page: https://chetanlaxmipalem.github.io/teenmindsmatter/go/

It's free to run. There are no ads, no accounts, no cookies, and no tracking.

---

## The one file you'll edit most: `links.js`

Every button that opens a Google Form, Instagram, or the app gets its link from `links.js`. Change a link there and it changes everywhere: the website, the app, and the QR code pages.

**To add or change a Google Form link**
1. In Google Forms, open your form and click **Send**. Click the link icon, then **Copy**.
2. On GitHub, open `links.js` and click the pencil icon (✏️) to edit it.
3. Paste the link between the quote marks. For example:
   `volunteerForm: "https://forms.gle/abc123",`
4. Click **Commit changes**. The site updates in about a minute.

If a link is left empty (`""`), the button says "Link coming soon" instead of breaking.

---

## What's in this folder

| File or folder | What it is |
|---|---|
| `index.html` | Home page |
| `resources.html` | Help lines and support info |
| `get-involved.html` | Volunteer, events, and contact forms |
| `impact.html` | What TMM has done and approximate team-reported totals |
| `docs/impact-reporting.md` | Private-record templates and public-reporting guidance |
| `toolkit.html` | Event checklists, post templates, and the impact tracker for members |
| `app/` | The TMM app (breathing, grounding, help lines) |
| `go/` | The page people land on after scanning a QR code |
| `links.js` | All the links (see above) |
| `assets/` | Logo, fonts, colors, and styling |
| `build.py`, `build_go.py` | Where the page text lives. Only needed to change wording (see below). |
| `make_qr.py` | Makes QR code images |

---

## QR codes

**Which code goes where**
- **Posters and general flyers:** use `tmm-go`. It opens a short menu: "What do you need?"
- **Volunteer flyers:** use `tmm-volunteer`. It goes straight to the volunteer form.
- **Event flyers:** use `tmm-events`. It goes straight to the event sign-up form.
- **Help or support flyers:** use `tmm-help`. It goes straight to the help lines.

The volunteer and events codes show "This isn't open yet" until the form links are added to `links.js`.

**Why the codes never need reprinting**
Each QR code points to a TMM page, not straight to a Google Form. If you switch to a new form, just update `links.js`. Every code you've already printed sends people to the new form.

**Other short links (no code made yet)**

| Link | Where it goes |
|---|---|
| `/go/feedback/` | Feedback form |
| `/go/contact/` | Contact form |
| `/go/partner/` | Form for schools or businesses that want to work with TMM |
| `/go/app/` | The TMM app |

To make a code for one of these, run `python3 make_qr.py https://chetanlaxmipalem.github.io/teenmindsmatter/go/feedback/ feedback` (you need `pip install segno` first). The easier way is in Chrome on a computer: open the page, click **Share**, then **Create QR code**.

**Printing tips**
- Use the `.svg` file. It stays sharp at any size.
- Put a line next to the code saying what it does, for example "Scan for free teen support tools and TMM sign-ups."
- Print the web address under the code for people who can't scan.
- Use a dark code on a light background, with blank space around it.
- On posters people read from far away, make the code bigger.

**Test before you print a lot of copies**
1. **iPhone:** open the Camera app, point it at a printed code, and tap the yellow link that pops up.
2. **Android:** open the Camera app or Google Lens and point it at the code.
3. Check that the page opens and every button goes where it should.
4. Try it on Wi-Fi and on cell data, in dim light, and from about as far away as people will stand.
5. Fill out each Google Form once to make sure it works, then delete that test answer in Google Forms.

Avoid paid "dynamic QR code" websites. If the subscription ends, every printed code stops working. These codes are free and don't expire.

---

## Changing the wording on the site

The page text is in `build.py` (and `build_go.py` for the QR page). After editing either one, run `python3 build.py` on a computer to remake the pages, then upload the changed `.html` files to GitHub.

If you'd rather not deal with code, send the new wording to whoever manages the site (or to Claude) and they can do it.

**If you change anything in the `app/` folder:** open `app/sw.js` and raise the version number by one (for example `tmm-app-v5` to `tmm-app-v6`). Otherwise phones that already opened the app keep showing the old version.

---

## Still to add

The site shows "Coming soon" boxes where these will go:
- Google Form links (in `links.js`)
- TMM's story and team
- Upcoming events
- Reconciled event, attendance, fundraising and partner records (the Impact page currently shows team-reported estimates)
- Quotes and partner names, only with permission
- More local support programs TMM has checked

---

## Keeping it safe and honest

- **Check the help-line numbers every school year.** They're in `build.py`. Update the "last checked" date on the resources page too.
- **Only post what's true.** Numbers need records behind them. Quotes, photos, and partner names need permission first.
- **Keep forms short.** Ask only what you need. Don't ask teens for health details, home addresses, or birthdays.

---

## Getting your own web address (optional)

The site is at `chetanlaxmipalem.github.io/teenmindsmatter`, which is free and works fine. If TMM buys its own address later (like a `.org`), connect it in GitHub under **Settings → Pages → Custom domain**. GitHub usually sends the old address to the new one, but scan your old printed codes again to be sure.

## If TMM ever makes an App Store or Google Play app

Right now the app works in any phone browser, with nothing to download. If TMM publishes a real store app later, it can be set up so the same QR links open that app on phones that have it. Search "iOS Universal Links" and "Android App Links" for how. People without the app still see the web page, so printed codes keep working.

---

## How this site was made

Chetan Laxmipalem manages the site, app, and Instagram for TMM. The pages were built with AI help (Claude). TMM members are responsible for checking every fact, number, and help line before it goes live.
