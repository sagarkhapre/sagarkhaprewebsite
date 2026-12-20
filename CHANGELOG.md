# Changelog — sagarkhaprepodcast.in

Every change to the website is recorded here, newest first.

**How releases work**
- Every change is built on its own branch and opened as a pull request (PR). Nothing goes live until Sagar approves it.
- After a release is merged, a snapshot branch `release/vX.Y` is saved, so any version can be restored.
- To undo one change: revert its PR. To go back to an older version: restore the matching `release/` branch.
- Automatic updates (daily YouTube videos in `videos.js`, weekly Instagram reels in `reels.js`) are not listed here one by one; they appear in the GitHub commit history as "Update latest YouTube videos" and "Update Instagram reels".

---

## v2.1 — 20 Dec 2026 — Bank of Maharashtra cyber fraud post (English + Hindi)
**Added**
- New post in Tech & AI: "Hackers took ₹92 crore from Bank of Maharashtra. Is your money safe?" at `/blog/bank-of-maharashtra-cyber-fraud/`. It covers what happened (14–17 Dec), how the maker-checker and OTP attack worked, where the money came from, what we know and don't know yet, a comparison with the 2018 Cosmos Bank hack, a "what you should do" checklist (RBI zero liability rules, 1930 helpline), Sagar's take with ACP Narendra Hiware's words from the podcast, and episode links (ACP Hiware, RTO officers, Army Colonel).
- Hindi version at `/blog/bank-of-maharashtra-cyber-fraud/hi/`: Hind font, hreflang links both ways, EN/हिं switch on both pages, and a "hi" link in `posts.js`.
- Three designed graphics (timeline, how the hack worked, what to do), each with a phone version, in English and Hindi. Share image (`share.jpg`) for WhatsApp and social previews.
- Blog home, Tech & AI category page, homepage cards and `sitemap.xml` rebuilt (now 20 URLs).

## v2.0 — 14 Dec 2026 — Sponsor page
**Added**
- New sponsor page at `/sponsor/` for brands: channel numbers, growth, episode thumbnails, guest posters, where a sponsor's logo sits on set, a priced rate card, three packages, the founding sponsor offer, and a "Message Sagar on Instagram" button.
- The sponsor deck as a downloadable PDF (`/sponsor/Sagar-Khapre-Sponsor-Deck.pdf`), with a download button at the top and bottom of the page.
- Hero photo for the page (`img/sponsor-hero.jpg`).
- The page is hidden from Google (`noindex`) and isn't linked from the homepage or the sitemap, so only brands who get the link see the prices.

## v1.9 — 10 Dec 2026 — Namo Shetkari post: photos, quick summary, Hindi version
**Added**
- Hindi version of the Namo Shetkari post at `/blog/namo-shetkari-loan-waiver/hi/`: Hind font for Hindi text, hreflang links both ways, EN/हिं switch on both pages, and a "hi" link in `posts.js`.
- Four of Sagar's own farm photos in the post (women farmers collage, dry cotton field, cotton field visit, solar pump and wheat field), credited "Photo: Sagar Khapre". They're compressed and lazy-loaded.
- A "What's happening, in 30 seconds" box near the top that explains what changed, why, who is affected, the pending instalments, and a simple example.
- Blog home, category page, homepage cards and `sitemap.xml` rebuilt (now 18 URLs).

## v1.8 — 10 Dec 2026 — Namo Shetkari and loan waiver post
**Added**
- New post in Nagpur & Vidarbha: "Loan waiver or Namo Shetkari: why can't a farmer get both?" at `/blog/namo-shetkari-loan-waiver/`. It covers what was decided in the 9 Dec Assembly reply, a who-gets-what table, both sides, what it means for Vidarbha, Sagar's take, and episode links (Vidarbha farmer, Akshay Wakhare, Bhau Kadam).
- Share image (`share.jpg`) for WhatsApp and social previews.
- The post now shows on the blog home, the Nagpur & Vidarbha category page and the homepage "Latest takes", and is added to `sitemap.xml` (rebuilt with `scripts/build_blog.py`).

## v1.7 — 30 Nov 2026 — Search (SEO) improvements
**Changed**
- Shorter Google titles (under 60 characters) for all 6 posts (English and Hindi) and the 8 category pages. Headlines on the pages are unchanged.
- Shorter Google descriptions (about 120 to 145 characters) for the homepage and all 6 posts.
- Each category page now has its own description under the heading, also used for Google.
- Post cards on the blog home, category pages and the homepage "Latest takes" are now written into the page by `scripts/build_blog.py`, so Google and slow phones see them without JavaScript. They look exactly the same as before.

**Tested**
- Pixel comparison of all 16 pages at phone and laptop size against v1.6: only the category intro text differs.

**Not changed**
- Homepage photos (cricketers, officers, celebrities) left as they are: already well compressed and lazy-loaded.

## v1.6 — 30 Nov 2026 — Google Analytics
**Added**
- Google tag for Google Analytics (GTM-NTJ82HJD) right after `<head>` on every page: home, blog home, all posts (English and Hindi) and category pages. Also added to `scripts/blog_template.html`, so rebuilt blog pages keep it.
- Nothing visible changes for visitors; reader numbers show in Google Analytics (Reports → Realtime).

## v1.5 — 29 Nov 2026 — Lok Sabha seats and women's quota post (English + Hindi)
**Added**
- New post "More MPs, more women in Parliament: what does the new seat bill mean for Vidarbha?" at `/blog/lok-sabha-seats-women-quota/` (My Take): what the bill says, why it failed in April, state-wise seat table, both sides, what it means for Nagpur and Vidarbha, Sagar's take, and episode links.
- Hindi version at `/blog/lok-sabha-seats-women-quota/hi/` with an English | हिंदी switch on both pages and hreflang tags.
- Share image (`share.jpg`), episode thumbnails, blog home card with "हिंदी में पढ़ें", and both pages in the sitemap.

## v1.4.2 — 27 Nov 2026 — Same header everywhere, Hindi links, easier Hindi font
**Changed**
- All blog pages (blog home, 8 category pages, all posts) now use the same header as the home page: logo, "Sagar Khapre" and "ARE BAAP RE PODCAST" (second line hidden on phones, like the home page). The blog template is updated so future pages match.
- Hindi FSSAI page now uses the Hind font for easier reading.

**Added**
- "हिंदी में पढ़ें" button on blog cards for posts that have a Hindi version (`"hi"` field in `posts.js`).
- EN | हिं switch in the top menu bar of the FSSAI post on computers (phones keep the English | हिंदी switch at the top of the post).

## v1.4.1 — 27 Nov 2026 — Hindi version of the FSSAI post
**Added**
- Hindi version of the FSSAI / packaged food post at `/blog/fssai-bisleri-packaged-food/hi/`, in simple everyday Hindi, with the same sections, take, table and episode links.
- An "English | हिंदी" switch at the top of both versions.
- hreflang tags linking the two versions for Google; the Hindi page is added to the sitemap (`build_blog.py` now includes `hi/` and `mr/` folders when they exist).

**Unchanged**
- The English post link stays the same; only the language switch is added to it.

## v1.4 — 27 Nov 2026 — FSSAI and packaged food post
**Added**
- New post: "After the Bisleri batch and the Supreme Court order, will you still trust packaged food?" at `/blog/fssai-bisleri-packaged-food/` (Health & Myths). Covers the Supreme Court's 26 Nov order on red HIGH SUGAR / HIGH SALT / HIGH FAT front-of-pack warnings and FSSAI's stop-sale order on one Bisleri water batch (both sides), a timeline table, a "what you can check today" list, Sagar's take, a medical disclaimer and a podcast call to action (heart-health and myths episodes).
- Share image for the post.

**Changed**
- Blog home now features the new post; sitemap updated.

## v1.3.1 — 25 Nov 2026 — Vaibhav image and easier-to-read titles
**Changed**
- Vaibhav post: the BCCI X post embed is replaced by the BCCI "204 (53)" image (`bcci-204.jpg`, credited "Image: BCCI.TV"). The X widget script is removed, so the page loads faster.
- Vaibhav post is back on top of the blog (featured), with Agnikarma second.
- Post titles now use normal capitals in bold Poppins, replacing the all-caps Anton font. This applies to both posts.
- Vaibhav title now puts the question first: "Is Vaibhav Sooryavanshi the next Sachin or the next Prithvi Shaw?", with a gold stats line "28-ball 100. 52-ball 200. Age 15." under it. Page title, share title, Google headline and blog cards are updated to match.
- Agnikarma title in sentence case: "I tried Agnikarma before I interviewed the doctor. Here's my honest take."
- Mobile: smaller headline, author line kept on one line, image fits the screen.

## v1.3 — 25 Nov 2026 — Agnikarma post
**Added**
- New post: "I Tried Agnikarma Before I Interviewed the Doctor. Here's My Honest Take." at `/blog/agnikarma-vaidya-pankaj-tiwari/` (Ayurveda & Spirituality), with My take using Sagar's own words from the episode, Agnikarma vs Viddhakarma comparison, research summary, safety tips, medical disclaimer and podcast call to action (Vaidya Pankaj Tiwari episodes).
- Share image for the post.

**Changed**
- Blog home now features the Agnikarma post; Vaibhav post moves to the grid.
- Sitemap updated.

## v1.2.2 — 25 Nov 2026 — Remove highlights video
**Removed**
- "Watch the highlights" section (Willow by Cricbuzz video) from the Vaibhav post, because the video was not rendering on the live site.

## v1.2.1 — 25 Nov 2026 — BCCI photo on the Vaibhav post
**Added**
- BCCI's official X post (celebration photo after the 204) embedded as the main image under the headline, with a credit caption.

**Changed**
- The "52-ball 200 / 204" banner moved into the "The records he broke" section.

## v1.2 — 25 Nov 2026 — Blog redesign and podcast call to action
**Changed**
- Vaibhav Sooryavanshi post rewritten in a cleaner article layout: banner, hook, "My take" moved to second, records comparison bar, one pull quote, BCCI right vs wrong comparison, what he must avoid, short journey summary.
- Menu on blog pages made consistent with the homepage: gold "Blog" link and gold "Be our guest" button on every blog page.
- Author photo (studio picture) shown on the post instead of the logo.

**Added**
- Closing podcast call to action on the post: featured Faiz Fazal episode, Akshay Wakhare and Bhau Kadam episode cards, Subscribe on YouTube, Follow on Instagram, Share on WhatsApp, and follower proof.
- Official highlights video (Willow by Cricbuzz) of the U19 World Cup final 175, as the last section of the post.
- WhatsApp/LinkedIn share image for the post (`blog/vaibhav-sooryavanshi-204/share.jpg`).
- Gold reading progress bar at the top of the post.

## v1.1 — 25 Nov 2026 — Blog section
**Added**
- Blog home page at `/blog/` with category tabs and a featured latest post.
- 8 category pages at `/blog/category/<name>/`: Cricket & Sports, Health & Myths, Ayurveda & Spirituality, Astrology & Numerology, Nagpur & Vidarbha, Business & Startups, Tech & AI, My Take.
- First post: "28-Ball 100, 52-Ball 200 at 15: Is Vaibhav Sooryavanshi the Next Sachin or the Next Prithvi Shaw?" at `/blog/vaibhav-sooryavanshi-204/` (Cricket & Sports), ending with Faiz Fazal and Akshay Wakhare episode cards.
- "Blog" link in the homepage top menu and footer.
- "Latest takes" strip on the homepage showing the 3 newest posts.
- `blog/posts.js` (list of posts and categories) and `scripts/build_blog.py` (builds the blog home, category pages and sitemap).

**Changed**
- `sitemap.xml` now includes the blog home, every post and every category page.

## v1.0 — 25 Nov 2026 — Snapshot before the blog
Saved as branch `release/v1.0`. Contains everything built from 12–13 Nov 2026:
- Homepage with hero, stats, "My art" method, guest posters, episode cards, story timeline and awards.
- "Fresh episodes" section auto-updated daily from YouTube (GitHub Action).
- Instagram reels section with custom cover cards, auto-updated every Monday.
- Google Form for "Be our guest or suggest a guest" in the top-right button.
- Custom domain sagarkhaprepodcast.in, Google Search Console verification, search tags, robots.txt and sitemap.
