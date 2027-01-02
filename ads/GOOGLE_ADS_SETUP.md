# Brainy Bubbs: YouTube ads setup (Google Ads, $30 a day)

## Ad videos (in this folder)

| File | Use |
|---|---|
| `ep15-ad30-wide.mp4` | 30 s skippable in-stream, in-feed (main ad) |
| `ep15-ad15-wide.mp4` | 15 s in-stream (A/B test against the 30 s) |
| `ep15-ad6-bumper.mp4` | 6 s bumper (reach / reminder) |
| `ep15-ad30-tall.mp4` | 30 s vertical for YouTube Shorts |
| `ep15-ad-thumb.jpg` | thumbnail for the ad videos |

Every cut opens on a bright song moment within the first second. It has parent-benefit captions ("Brush teeth without the fuss", "Calm bedtime songs"), keeps the Brainy Bubbs logo on screen, and ends on a Subscribe card. One continuous song plays underneath.

**Uploaded to the Brainy Bubbs channel as unlisted (2 Jan 2027):**
- 30 s wide: https://youtu.be/29SIAqKJmrw
- 15 s wide: https://youtu.be/iLGLdtQbqwE
- 6 s bumper: https://youtu.be/aXSBXYfkyro
- 30 s vertical (Shorts): https://youtu.be/O3nayty_ebc

**Google Ads account:** 601-110-2609 (confirmed by the owner as the Brainy Bubbs account).

Google Ads can only run videos that are on YouTube. Upload each cut to the Brainy Bubbs channel as **Unlisted**. Then the ad's click goes to the full episode "Bubbs' Busy Day" (50 min) or to the channel page.

## Campaign

- **Type:** Video. **Goal:** "Video views" (Views campaign). Formats: skippable in-stream, in-feed and Shorts.
- **Budget:** $30 a day. **Bidding:** Maximum CPV; start at about $0.04 a view.
- **Locations:** United States, United Kingdom, Canada, Australia, Ireland, New Zealand. **Language:** English.
- **Content exclusions:** Leave "made for kids" content included in ad group B. Google then shows only non-personalised ads there, which is what reaches families watching kids' videos.
- **Brand safety:** Inventory type "Limited" or "Standard". Exclude mature and sensitive content labels.

### Ad group A: Parents (audience targeting), $12 a day share
- **Detailed demographics:** Parental status is Parent. Add "Parents of Toddlers (1–3 years)" and "Parents of Preschoolers (4–5 years)".
- **Custom segment "people who searched for":** toddler songs, nursery rhymes for toddlers, learning videos for toddlers, educational videos for 2 year olds, educational videos for 3 year olds, preschool songs, potty training song, brush your teeth song for kids, bedtime songs for toddlers, morning routine for toddlers, screen time for toddlers educational.
- **Custom segment "people who watch or visit":** channels and sites like CoComelon, Super Simple Songs, Ms Rachel, Little Baby Bum, Pinkfong and Bluey.
- **Age:** 25–54.
- **Ad:** the 30 s cut, with the 15 s cut as a second ad in the same group.

### Ad group B: Kids' and family content (contextual targeting), $18 a day share
- **Topics:** Arts & Entertainment > Music & Audio > Children's Music. People & Society > Family & Relationships > Parenting. Books & Literature > Children's Literature.
- **Keywords** (match the videos the ad runs on):
  - General: kids songs, nursery rhymes, toddler songs, songs for toddlers, baby songs, preschool songs, learning songs for kids, sing along songs for kids, children songs, kids music.
  - Learning: toddler learning videos, preschool learning videos, learning videos for 2 year olds, learning videos for 3 year olds, learning videos for toddlers.
  - Song topics: abc song, alphabet song, counting songs for kids, colors song for kids, shapes song for kids, days of the week song, opposites song, five senses song, animal sounds for kids.
  - Routines and habits: brush your teeth song, wash your hands song, clean up song, potty training song, bath song, good morning song, morning routine song for kids, bedtime songs for kids, lullaby for toddlers.
  - Manners and feelings: manners song for kids, feelings song for kids, healthy food song for kids.
  - Movement: freeze dance, kids dance songs.
- **Placements (optional, after week 1):** the best-performing children's music channels from the placement report.
- **Ad:** the 30 s cut. The vertical cut runs on Shorts, and the 6 s bumper goes in a separate small reach test.

## Improving it (weekly loop)

1. **Day 3:** pause keywords or placements with a view rate under 15%, or a CPV over $0.08.
2. **Day 7:** compare the 30 s and 15 s cuts on view rate and earned subscribers. Keep the winner and make a new challenger from a different episode.
3. Move budget toward the ad group with the lower cost per earned subscriber.
4. Every episode gets its own ad cut. Rebuild them with `src/ads15.py`, swapping the clips and captions.
5. Don't spend until the Google Ads account is linked to the Brainy Bubbs YouTube channel. Without the link, views and subscribers aren't counted.

## Rules

- Never target children with personalised ads. Children are reached only through the content they watch, with non-personalised ads on made-for-kids videos.
- Ads must not urge kids, or ask parents, to buy anything. These ads only invite people to watch free videos and subscribe.

## LIVE campaign (created 2 Jan 2027 via Zapier → Google Ads API)
- Campaign: **Brainy Bubbs | YouTube | Demand Gen | Ep15 Busy Day** (id 24696180628), account 601-110-2609, AUD.
- Budget: A$30/day (budget id 16215079184). Bidding: Maximize clicks. Landing: the Brainy Bubbs YouTube channel.
- Channels: YouTube in-stream, in-feed and Shorts only (Discover, Gmail, Display switched off).
- Countries (per ad group): US, UK, Canada, Australia, Ireland, New Zealand. Language: English.
- Ad group 1 "Parents of toddlers & preschoolers" (200971509577): audience 369754331 = ages 25–54 AND (Parents of Infants/Toddlers/Preschoolers, custom search segment 1055276346 of 20 parent search terms, in-market Baby & Children's Products, Homeschooling Parents).
- Ad group 2 "Kids music & nursery rhyme fans" (202876594749): audience 369754334 = custom segment 1055276349 (18 kids-music interest terms: nursery rhymes, kids songs, cocomelon, super simple songs, pinkfong, ms rachel, blippi…).
- Ads: one video responsive ad per group with all 4 cuts, 5 headlines, 2 long headlines, 2 descriptions, square logo.
- Note: budget is shared by the campaign, not split per ad group; Google shifts spend to whichever group performs.

### Improvement loop
- Day 3: check approval, spend, views/clicks per group; fix any policy issue.
- Day 7: compare ad groups; move weak segments out; add new search terms from what works.
- Each new episode: cut new 30/15/6 s + vertical ads and add them to the ads.
