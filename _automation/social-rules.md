# Social posting rules (Pinterest 4 pins a day, TikTok twice a day; Threads and X stopped)

**ALL SOCIAL POSTING IS PAUSED (2026-12-02).** At Mike's request every scheduled post in
Buffer (Pinterest, TikTok, Threads) was deleted and the scheduled social refill task was
turned off. Mike is moving this Buffer account to his QuakeOdds site and unlinking the
TopMoneyApps channels, so the channel IDs below no longer apply. Do not schedule any
TopMoneyApps post in Buffer until Mike sets this up again.

**Threads is stopped (2026-12-02).** At Mike's request, after Buffer lost authorization
to post (the account may have been banned), every Threads post was deleted from Buffer
and Threads was removed from the scheduled refill. Never schedule anything on Threads
(channel ID `6b0b92ba8541f09ecbddae78`) until Mike says otherwise. The Threads sections
below are kept only as history; `social-log-threads.md` is now read-only, but still
check it (and `social-log.md`) so new pin and TikTok text never repeats an old post.
The Monarch / life-insurance daily mix and the pool rotations still apply to Pinterest.

**X is stopped (2026-11-29).** Mike disconnected the X channel in Buffer to free the
slot for TikTok. Never schedule anything on X and never call Buffer with the old X
channel ID. `social-log.md` is kept only as the history of past X posts; do not
append to it. Everything below that was written for X now applies to Threads, the
main text channel, with Threads' own log (`social-log-threads.md`) as the source of
truth.

Posts go out through Buffer (organization "My organization"). Threads channel
"top.money.apps", channel ID `6b0b92ba8541f09ecbddae78`. Buffer's free plan holds
at most 10 scheduled posts per channel at a time, so a refill run tops the queue back up.

## What a refill run does

1. `git pull --rebase origin main`.
2. In Buffer, list the Threads channel's posts with status `scheduled`. Count them and find
   the latest scheduled time. If any post has status `error`, include it in the summary.
3. Add new articles to the queue: any page in `sitemap.xml` that is not in
   `_automation/social-queue.txt` and is not excluded below goes into the queue
   right after the last article already posted, so new articles go out soon.
4. Fill the queue back up to 10 scheduled posts (about 2.5 days). Threads posts 4 times
   a day (changed from hourly on 2026-12-01 at Mike's request) at 9:00 AM, 12:00 PM,
   4:00 PM and 8:00 PM America/Chicago (`customScheduled`, `schedulingType: automatic`).
   Each new post takes the next of these slots after the latest scheduled one; if
   nothing is scheduled, start at the next of these slots after now. Never schedule
   Threads posts at other times.
5. Take articles in `social-queue.txt` order, starting after the last slug in
   `_automation/social-log-threads.md` whose cycle column is a number (pool posts, below,
   do not move this pointer). After the last article, wrap to the top and increase
   the cycle number by 1.
5a. Apply the daily mix (next section) while filling the slots.
6. Append one line per scheduled post to `social-log-threads.md`, commit
   (`Social: schedule <n> posts`) and push to `main`.
7. Finish with a short summary sent to Mike: how many posts were scheduled, the time
   range they cover, and any Buffer errors.

## Daily mix: one Monarch post and one life-insurance post every day

Every calendar day (America/Chicago) must have at least one post linking to a
Monarch page and at least one linking to a life-insurance page. These pages carry
Mike's affiliate links.

- **Monarch pool**: every page whose HTML links `monarchmoney.sjv.io`, except
  `index.html` (find them with `grep -l 'monarchmoney.sjv.io' *.html`). Rotate in
  this order, then any new pages alphabetically: `monarch-money-review.html`,
  `ynab-vs-monarch-money.html`, `monarch-vs-empower.html`,
  `copilot-vs-monarch-money.html`, `best-budgeting-apps.html`,
  `best-budgeting-app-couples.html`, `best-ai-budgeting-apps-2026.html`,
  `best-app-track-net-worth.html`, `best-budgeting-method.html`.
- **Life-insurance pool**: `life-insurance-guide.html`,
  `life-insurance-calculator.html`, `trust-and-will-review.html`, then, once
  published, every page from the "Life insurance (priority)" section of
  `_automation/topic-ideas.md` (marked `[x]`) and any other new page with
  `life-insurance` in its file name, in the order they were published.
- How to apply it: for each day you schedule posts on, check `social-log-threads.md` for
  rows dated that day with cycle `pool:life` or `pool:monarch` (and for queue rows
  that happen to be a pool page). If the day has no life-insurance post, the first
  slot you schedule that day between 9:00 AM and 8:00 PM goes to the next page in
  the life-insurance pool; if it has no Monarch post, the next such slot goes to the
  next page in the Monarch pool. With the 4-a-day schedule this normally makes 9:00 AM
  the life-insurance post and 12:00 PM the Monarch post, with 4:00 PM and 8:00 PM taking
  queue articles. Those slots replace the regular queue article for
  that hour; the queue simply continues in the following slot.
- Rotation: pick the pool page after the last one logged with that pool's cycle
  value, wrapping to the top. Skip a page that was posted (by pool or queue) in the
  previous 2 days and take the next one.
- Log pool posts with cycle `pool:monarch` or `pool:life`.
- Captions follow every rule below. Pool pages repeat often (the life-insurance
  pool every 3 days), so each post must use a different takeaway or angle than that
  page's earlier posts in `social-log-threads.md` (and the old X posts in
  `social-log.md`), and never repeat earlier text. The link
  is the article page, never the affiliate link itself.
- Life-insurance posts state facts from the page only: no claims about what anyone
  should buy, no prices or quotes not on the page, no fear-based hooks.

## Alternating link posts and no-link fact posts (from 2026-11-28)

Every other post is a "fact post" with no link, to improve reach.

- Slots alternate: link post, fact post, link post, fact post... To find where to
  resume, look at the last row in `social-log-threads.md`: if its caption column starts with
  `[fact]`, the next slot is a link post; otherwise the next slot is a fact post.
- Monarch and life-insurance pool posts always keep their link. If a pool post lands
  on what would have been a fact slot, it stays a link post and the alternation
  continues from it (the following slot is a fact post).
- A fact post uses the next article in `social-queue.txt` order, like a link post, and
  moves the queue pointer the same way. Its facts follow every rule under "Writing
  each post": only the article's Key Takeaways (or meta description and first
  paragraph), with the source named where the page names one.
- Fact post format: a curious, plain "did you know"-style fact in one to three short
  sentences, then 1–2 hashtags. No URL, no domain name, no "link in bio", no call to
  action to visit the site. At most 280 characters. Never use Acorns pages.
- Log fact posts like any other row (cycle number as usual) and start the caption
  column with `[fact]`, e.g. `[fact] Only two steps of Form W-4 are required...`.

## Writing each post

- Facts come only from the article's own Key Takeaways (or, if it has none, its
  meta description and first paragraph). These were sourced when the article was
  published. Never add a number or claim that is not on the page.
- Structure: a hook or striking fact, one or two short sentences, a blank line,
  a short call to action ending in the link (link posts only).
- Link format and length: see the Threads section below.
- Every post must be new text. On a second or later cycle, use a different angle
  and, where possible, a different takeaway than the article's earlier posts in
  `social-log-threads.md` (a question, a myth vs. fact, a surprising comparison, a
  checklist item). Never post the same text twice.
- Tone: plain, specific, curious. No clickbait that the article does not back up,
  no hype words, no promises about returns, no advice to buy or sell anything.
  At most one emoji, and usually none.
- Hashtags: none in the text on Threads (see below).

## Never post

- Pages about Acorns (Mike works there): any file with `acorns` in its name.
- Legal pages, hubs, redirect stubs, the homepage or the author page.
- Anything during a breaking news event that would make the post look tone-deaf;
  if in doubt, skip that hour and note it.

## Threads (@top.money.apps): 4 posts a day

Buffer channel "top.money.apps", service Threads, channel ID `6b0b92ba8541f09ecbddae78`.
Until 2026-11-29 Threads mirrored X; since X was stopped, Threads runs on its own
using the refill steps, daily mix and link/fact alternation above. It posted hourly until
2026-12-01; since then it posts 4 times a day at 9 AM, 12 PM, 4 PM and 8 PM CT.

- Every caption is new text, different from every earlier Threads post and every
  old X post for the same page: a different hook or a different takeaway.
- Length: at most 500 characters. Threads allows only one tag per post: put no
  hashtags in the text; set `metadata.threads.topic` to one broad topic instead
  (e.g. "Personal Finance", "Investing", "Budgeting", "Retirement", "Credit", "Taxes").
- Link posts end with the link, using
  `https://topmoneyapps.com/<file>?utm_source=threads&utm_medium=social&utm_campaign=article_cycle`.
  Fact posts have no link, no domain, no call to visit the site.
- Log Threads posts in `_automation/social-log-threads.md`
  (`| scheduled | cycle | file | buffer id | caption starts |`). It is the source of
  truth for the queue pointer, the alternation and the daily mix.
- Buffer caps scheduled posts at 10 per channel. If Buffer refuses a post because of
  the cap, stop and report the shortfall in the summary.

## Pinterest (topmoneyapps), added 2026-11-28

Buffer channel "topmoneyapps", service Pinterest, channel ID `6b0b93438541f09ecbddb15e`,
board "Financial Tools" (`boardServiceId` `703265366752396131`; use a better-fitting
board if Mike adds more and `get_channel` lists them).

- Cadence: 4 pins a day at 9:00 AM, 12:00 PM, 4:00 PM and 8:00 PM America/Chicago
  (`customScheduled`). Each refill run keeps pins scheduled through the end of the
  next calendar day (at most 8 Pinterest posts scheduled). Pinterest slots are
  scheduled separately from the Threads posts (both use 9 AM, 12 PM, 4 PM and 8 PM).
- Daily mix: the 9:00 AM pin goes to the next life-insurance pool page and the
  12:00 PM pin to the next Monarch pool page (same pools and order as above, with
  their own rotation in the Pinterest log). 4:00 PM and 8:00 PM pins take articles
  in `social-queue.txt` order with their own pointer (last numbered row in the
  Pinterest log), wrapping and increasing the cycle number like Threads.
- Every pin links to the article (no fact-only pins on Pinterest):
  `metadata.pinterest.url` = `https://topmoneyapps.com/<file>?utm_source=pinterest&utm_medium=social&utm_campaign=article_cycle`.
- Image: run
  `python3 _automation/make_pin.py <slug> "<label>" "<short title>" "<one fact>"`.
  The fact is one Key Takeaway (or a fact from the meta description / first
  paragraph when there are none), shortened only by cutting words, never changing a
  number. The title is a plain, short version of the article's title. The script
  writes `pins/<slug>-<n>.png`; open it and check it before using it. Use a
  different takeaway than that page's earlier pins.
- Publish images before creating pins: commit the new `pins/*.png`, push to `main`,
  then wait until `https://topmoneyapps.com/pins/<file>.png` returns HTTP 200
  (GitHub Pages takes a few minutes) before calling `create_post` with
  `assets: [{image: {url, metadata: {altText}}}]`. Alt text describes the image text.
- Pin `metadata.pinterest.title`: under 100 characters, search-style
  (e.g. "2026 Tax Brackets: Rates and Income Ranges"). Post text (the pin
  description): 2–3 plain sentences, under 500 characters, built only from the
  page's Key Takeaways, with natural keywords and no hashtags.
- All "Writing each post" fact rules and the "Never post" list apply. Never use
  "we tested" or similar claims from older pages.
- Log pins in `_automation/social-log-pinterest.md` (same columns as `social-log-threads.md`,
  cycle `pool:life`, `pool:monarch` or a number).

## TikTok (@topmoneyapps), added 2026-11-29

Buffer channel "topmoneyapps", service TikTok, channel ID `6b0cdba58541f09ecbeeb429`.
Goal: grow followers. Short "screen recording" videos of one striking stat, with a
reaction hook, an original lo-fi beat and a "Follow for daily money facts" banner.

- Cadence (changed 2026-12-01 at Mike's request; was one a day at 7 PM, and hourly
  before 2026-11-30): TWO videos a day, at 12:00 PM and 7:00 PM America/Chicago,
  `customScheduled`, `schedulingType: automatic`. Keep the TikTok queue filled to 10
  scheduled posts (Buffer's per-channel limit, about 5 days), each new video taking the
  next free 12 PM / 7 PM slot after the latest scheduled one. Never schedule more than
  two TikTok posts on one calendar day, or two in the same slot (check
  `social-log-tiktok.md` for the day).
- Topics: take articles in `social-queue.txt` order with TikTok's own pointer (last
  numbered row in `social-log-tiktok.md`), wrapping and increasing the cycle number.
  Use a page only if one of its Key Takeaways has a plain, striking number a general
  audience would react to (prices, bills, wages, saving, debt, spending, taxes owed).
  Otherwise log it as cycle `skip` with a reason and take the next one. No Acorns
  pages, no app reviews/comparisons, no hubs or tools. The Monarch / life-insurance
  daily mix does not apply to TikTok (links are not clickable there).
- Hook (big text at the top): at most ~60 characters, casual reaction style is fine
  ("...?!"), but it must be literally true from the takeaway: same number, same
  period, same group. Never invert or derive a stat (e.g. "64% refuse" does not mean
  "36% tip"), never round a number in a way that changes it, no advice, no
  predictions, no claims that anyone tested anything. On a repeat cycle use a
  different takeaway than that page's earlier videos.
- Make the video:
  `python3 _automation/make_tiktok.py <slug> "<text unique to that takeaway's line>" "<hook>" <out.mp4> <seed>`
  Use a new seed for every video (e.g. the next row number in the TikTok log) so the
  beat varies. Name files `<slug>-<n>.mp4`. Grab a frame at about 8.5 s
  (`ffmpeg -ss 8.5 -i out.mp4 -frames:v 1 f.png`) and look at it: the highlighted line
  must be the takeaway the hook is about, fully readable, with nothing covering it.
- Hosting: videos do NOT go on `main` (they would bloat the site). They live on the
  `tiktok-media` branch of this repo, served from
  `https://raw.githubusercontent.com/mike-vankempen/topmoneyapps/tiktok-media/videos/<file>.mp4`.
  That branch is a single rolling commit: fetch it
  (`git clone --depth 1 -b tiktok-media <origin url> /home/claude/tma-media`), add the
  new videos, delete videos older than 7 days whose posts have already gone out
  (check `social-log-tiktok.md` dates), then make one fresh orphan commit
  (`git checkout --orphan tmp && git add -A && git commit -m "TikTok media (rolling)"
  && git branch -M tmp tiktok-media`) and `git push -f origin tiktok-media`.
  Force-pushing is allowed ONLY on `tiktok-media`, never on `main`. Confirm each new
  URL returns HTTP 200 before creating the post.
- Buffer post: `assets: [{video: {url}}]`. Text (the TikTok caption): the full
  takeaway sentence with its source as written on the page, then
  "Full breakdown on topmoneyapps.com", a blank line,
  "Follow @topmoneyapps for daily money facts", and 3–4 hashtags (#money
  #personalfinance plus 1–2 topic tags). No URL (TikTok captions are not clickable).
- Log each video in `_automation/social-log-tiktok.md`
  (`| scheduled | cycle | file | buffer id | hook |`).
