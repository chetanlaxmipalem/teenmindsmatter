# Teen Minds Matter: website, app & QR landing page

Plain HTML/CSS/JS. No frameworks, no build step needed to host, no cookies or tracking.

```
index.html, resources.html, get-involved.html, impact.html, 404.html  ← website
app/        ← TMM app (runs in the browser, installable, works offline after first visit)
go/         ← QR landing page + short QR routes (go/volunteer/, go/events/, go/help/ …)
links.js    ← EVERY form/social/app link lives here: edit this file to update links
build.py    ← page text, help lines, guides (run `python3 build.py` after editing)
build_go.py ← QR landing page + short routes (run via build.py)
make_qr.py  ← makes print-ready QR codes (free, optional)
assets/     ← logo, icons, fonts (SIL Open Font License), shared styles/script
```

## 1. Add your real links
Open `links.js` and paste your Google Form links (Google Forms → **Send** → link icon → copy).
Empty links show "Link coming soon" (or "This isn't open yet" on QR routes) instead of breaking.
You don't need to rebuild after editing `links.js`.

## 2. Publish for free (GitHub Pages)
1. Create a free GitHub account, then make a **public** repository named `teenmindsmatter`.
2. Upload everything in this folder, including the hidden `.nojekyll` file (**Add file → Upload files**, then **Commit**).
3. **Settings → Pages → Build and deployment**: Source **Deploy from a branch**, Branch **main**, folder **/(root)**, **Save**.
4. After about a minute it's live:
   - Website: `https://YOUR-USERNAME.github.io/teenmindsmatter/`
   - App: `https://YOUR-USERNAME.github.io/teenmindsmatter/app/`
   - QR landing: `https://YOUR-USERNAME.github.io/teenmindsmatter/go/`

Netlify also works: go to app.netlify.com/drop and drag this folder onto the page.

## 3. QR codes
**Which address to encode**
- General flyers and posters → `/go/` (a short "What do you need?" menu).
- One-purpose flyers → a short route, so people land on exactly what the flyer promised:

| Route | Sends people to | Set in `links.js` |
|---|---|---|
| `/go/volunteer/` | Volunteer Google Form | `volunteerForm` |
| `/go/events/` | Event sign-up Google Form | `eventSignupForm` |
| `/go/feedback/` | Feedback Google Form | `feedbackForm` |
| `/go/contact/` | Contact Google Form | `contactForm` |
| `/go/partner/` | Partner Google Form | `partnerForm` |
| `/go/help/` | Resources page | (fixed) |
| `/go/app/` | TMM app | `appUrl` |

Never put a Google Form link directly in a QR code. Point at `/go/…` so you can change the form later without reprinting.

**Recommended address**
- Free now: `https://YOUR-USERNAME.github.io/teenmindsmatter/go/`
- Best long term: a domain TMM owns (for example a `.org`, if one is available) connected in **Settings → Pages → Custom domain**, then print `https://YOURDOMAIN/go/`. A domain you own can move to any host later, so printed codes keep working. GitHub normally redirects the old github.io address to your custom domain, but re-test any older printed codes after switching.
- Avoid paid "dynamic QR" services. If the subscription lapses, every printed code stops working.

**Make the code (free)**
- `pip install segno`, then `python3 make_qr.py https://YOUR-ADDRESS/go/` (or `… /go/volunteer/ volunteer`). This saves an SVG (best for print) and a PNG in `qr/`.
- Or in Chrome on a computer: open the `/go/` page, then **Share → Create QR code**.

**Print it well**
- Add a label that says what scanning does and who it's from, e.g. "Scan for free teen support tools and TMM sign-ups". Print the short web address under the code for people who can't scan.
- Dark code on a light background, with a clear margin around it. Make it bigger on posters that people read from a distance.

**Test before printing (both platforms)**
1. iPhone: open the **Camera** app, point it at the printed code, and tap the yellow link banner. Check the page loads and every button goes to the right place.
2. Android: use the **Camera** app or **Google Lens** (on some phones, the QR scanner tile in Quick Settings). Repeat the same checks.
3. Try it on Wi-Fi and on mobile data, in dim light, and from the distance people will actually scan from.
4. Tap each Google Form button and confirm the form opens and accepts a test response, then delete the test response in Google Forms.

## 4. App links (only if TMM builds a native app later)
The TMM app is a web app, so QR codes work on every phone with no install, and `/go/app/` is already the web fallback. If you ever publish an App Store or Google Play app:
- iOS Universal Links: host `/.well-known/apple-app-site-association` (no `.json` extension, served over HTTPS with no redirects) listing your Team ID + bundle ID and the paths the app should open (e.g. `/go/app/*`).
- Android App Links: host `/.well-known/assetlinks.json` with your package name and the SHA-256 fingerprint of your release signing certificate.
- Phones that don't have the app installed simply open the same URL in the browser, so `/go/…` stays the fallback and nothing printed changes.
- `.nojekyll` is included so GitHub Pages will publish the `.well-known` folder.

## 5. Updating the app
If you change files in `app/` or the shared styles, bump `VERSION` in `app/sw.js` (e.g. `tmm-app-v4`) so phones get the new version.

## Keep it safe
- Re-check the help-line numbers in `build.py` each school year (the resources page says when they were last checked; update that line too).
- Only publish numbers, quotes, photos, and partner names you've verified and have permission to share.
- Forms should only ask what you need. Don't ask teens for health details, home addresses, or birthdates.
