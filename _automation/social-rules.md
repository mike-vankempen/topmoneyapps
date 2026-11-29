# X (@topmoneyapps) posting rules

Posts go out through Buffer (organization "My organization", X channel
"topmoneyapps", channel ID `6b065b458541f09ecb966de5`). Buffer's free plan holds
at most 10 scheduled posts at a time, so a refill run tops the queue back up.

## What a refill run does

1. `git pull --rebase origin main`.
2. In Buffer, list this channel's posts with status `scheduled`. Count them and find
   the latest scheduled time. If any post has status `error`, include it in the summary.
3. Add new articles to the queue: any page in `sitemap.xml` that is not in
   `_automation/social-queue.txt` and is not excluded below goes into the queue
   right after the last article already posted, so new articles go out soon.
4. Fill the queue back up to 10 scheduled posts. Each new post is scheduled one hour
   after the previous one, on the hour, in America/Chicago time (`customScheduled`,
   `schedulingType: automatic`). If nothing is scheduled, start at the next full hour.
5. Take articles in `social-queue.txt` order, starting after the last slug in
   `_automation/social-log.md` whose cycle column is a number (pool posts, below,
   do not move this pointer). After the last article, wrap to the top and increase
   the cycle number by 1.
5a. Apply the daily mix (next section) while filling the slots.
6. Append one line per scheduled post to `social-log.md`, commit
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
- How to apply it: for each day you schedule posts on, check `social-log.md` for
  rows dated that day with cycle `pool:life` or `pool:monarch` (and for queue rows
  that happen to be a pool page). If the day has no life-insurance post, the first
  slot you schedule that day between 9:00 AM and 8:00 PM goes to the next page in
  the life-insurance pool; if it has no Monarch post, the next such slot goes to the
  next page in the Monarch pool. Those slots replace the regular queue article for
  that hour; the queue simply continues in the following slot.
- Rotation: pick the pool page after the last one logged with that pool's cycle
  value, wrapping to the top. Skip a page that was posted (by pool or queue) in the
  previous 2 days and take the next one.
- Log pool posts with cycle `pool:monarch` or `pool:life`.
- Captions follow every rule below. Pool pages repeat often (the life-insurance
  pool every 3 days), so each post must use a different takeaway or angle than that
  page's earlier posts in `social-log.md`, and never repeat earlier text. The link
  is the article page, never the affiliate link itself.
- Life-insurance posts state facts from the page only: no claims about what anyone
  should buy, no prices or quotes not on the page, no fear-based hooks.

## Alternating link posts and no-link fact posts (from 2026-11-28)

Every other post is a "fact post" with no link, to improve reach on X.

- Slots alternate: link post, fact post, link post, fact post... To find where to
  resume, look at the last row in `social-log.md`: if its caption column starts with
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
  a short call to action ending in the link, then 1–2 relevant hashtags.
- Link format: `https://topmoneyapps.com/<file>?utm_source=x&utm_medium=social&utm_campaign=article_cycle`
- Length: at most 280 characters, counting the link as 23 characters.
- Every post must be new text. On a second or later cycle, use a different angle
  and, where possible, a different takeaway than the article's earlier posts in
  `social-log.md` (a question, a myth vs. fact, a surprising comparison, a
  checklist item). Never post the same text twice.
- Tone: plain, specific, curious. No clickbait that the article does not back up,
  no hype words, no promises about returns, no advice to buy or sell anything.
  At most one emoji, and usually none.
- Hashtags: 1–2, broad and relevant (#PersonalFinance, #Investing, #Taxes,
  #Retirement, #Budgeting, #Credit, #SocialSecurity...). Never trending tags
  unrelated to the post.

## Never post

- Pages about Acorns (Mike works there): any file with `acorns` in its name.
- Legal pages, hubs, redirect stubs, the homepage or the author page.
- Anything during a breaking news event that would make the post look tone-deaf;
  if in doubt, skip that hour and note it.

## Threads (@top.money.apps), added 2026-11-28

Buffer channel "top.money.apps", service Threads, channel ID `6b0b92ba8541f09ecbddae78`
(same organization as X). Threads mirrors X with its own wording.

- Every X post scheduled in a refill run gets a Threads twin at the same time: same
  article, same type (link post or `[fact]` post), same pool/cycle value. So the
  daily mix and the link/fact alternation carry over automatically. Also top up any
  X slot already scheduled in Buffer that has no Threads twin yet.
- The caption must be different text from the X caption (and from every earlier
  Threads post): a different hook or a different takeaway from the same page. All
  the rules under "Writing each post", "Alternating..." and "Never post" apply.
- Length: at most 500 characters. Threads allows only one tag per post: put no
  hashtags in the text; set `metadata.threads.topic` to one broad topic instead
  (e.g. "Personal Finance", "Investing", "Budgeting", "Retirement", "Credit").
- Link posts end with the link, using
  `https://topmoneyapps.com/<file>?utm_source=threads&utm_medium=social&utm_campaign=article_cycle`.
  Fact posts have no link, no domain, no call to visit the site.
- Log Threads posts in `_automation/social-log-threads.md` (same columns as
  `social-log.md`). The X log stays the source of truth for the queue pointer.
- Buffer's plan caps scheduled posts (limit 10). If Buffer refuses a Threads post
  because of the cap, schedule the X posts first, then as many Threads twins as fit
  (soonest first), and report the shortfall in the summary.

## Pinterest (topmoneyapps), added 2026-11-28

Buffer channel "topmoneyapps", service Pinterest, channel ID `6b0b93438541f09ecbddb15e`,
board "Financial Tools" (`boardServiceId` `703265366752396131`; use a better-fitting
board if Mike adds more and `get_channel` lists them).

- Cadence: 4 pins a day at 9:00 AM, 12:00 PM, 4:00 PM and 8:00 PM America/Chicago
  (`customScheduled`). Each refill run keeps pins scheduled through the end of the
  next calendar day (at most 8 Pinterest posts scheduled). Pinterest slots are
  separate from the X/Threads hourly slots.
- Daily mix: the 9:00 AM pin goes to the next life-insurance pool page and the
  12:00 PM pin to the next Monarch pool page (same pools and order as above, with
  their own rotation in the Pinterest log). 4:00 PM and 8:00 PM pins take articles
  in `social-queue.txt` order with their own pointer (last numbered row in the
  Pinterest log), wrapping and increasing the cycle number like X.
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
- Log pins in `_automation/social-log-pinterest.md` (same columns as `social-log.md`,
  cycle `pool:life`, `pool:monarch` or a number).
