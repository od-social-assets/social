# Design kit: rules for the OneDirectory marketing agents

Every OneDirectory social visual (single images, carousels, link cards, infographics, video frames, Instagram and X images) uses this kit. Read START-HERE.md for the full designer brief and OneDirectory-Visual-Index.pdf for the look. OneDirectory-Carousel.pdf is the worked seven-slide example.

## Where things are
- Product screenshots: ../shots/ (21 current captures from onedirectory.com/images/screenshots, listed with alt text and source pages in ../shots/site-screenshots-manifest.csv). Use these, never screenshots of the live demo environment beyond what the social doc allows.
- Templates: templates/posts (6 single-image layouts), templates/carousel (7 slides), templates/backgrounds (3 surfaces). Finished examples: examples/.
- Brand: assets/wordmark.svg, fonts/ (Roboto 400 to 700), hero-curves.json.

## How to make a visual in the cloud
1. sh setup_fonts.sh  (installs Roboto so the PNG export matches)
2. python3 -I add_shot.py <screenshot-stem>  (copies a shots/ capture into assets/ as PNG)
3. Copy the kit to a working folder, edit that copy's content.json (keep layout names and required fields), then python3 -I render.py --png. rsvg-convert is used when Inkscape is missing.
4. For a carousel: python3 -I make_carousel.py builds the PDF from examples/carousel.
5. Look at every PNG at 360 px wide before it goes to the verifier. Headlines inside the 64 px guides; rebreak a headline before shrinking type.
6. Commit finished assets under media/<yyyy-mm>/, not inside design-kit/. Never overwrite the masters or examples here.

## Approved variations (Greg, 7 Dec 2026)
design-kit/OneDirectory-Variations.pdf shows approved alternative layouts. They are references, not render.py layouts: build them by copying the nearest SVG master in templates/ and editing the copy.
- Product release: original feature card (posts/01-feature); dark Console announcement (headline in white on the Console background, large menu crop below); product-first (screenshot fills the top, label, headline and wordmark below on #F6F7F9).
- Office spotlight: original office browser (posts/05-office); full-bleed city photograph with a dark gradient, white headline and the wordmark in a white pill; office postcard (#F6F7F9 card, photo on top, headline and one line below).
- Carousel cover: original field guide (carousel/01-cover); type-led opener on the Console background (white headline, second phrase in green #09D34C, one line at the bottom); directory-led opener (product collage on the hero wash, centered headline and line below).
Use a variation when a format has run 4 or more times in its original layout, or to test a hook; log which variation each post used so Agent M can compare. City photos only from the office browser screenshots in shots/ or the kit's assets, never stock or scraped photos.

## Style, fixed
Roboto 700 hero headlines (108% leading, -0.05 em), Roboto 600 section headings (115%, -0.03 em). First phrase #1E222D, second phrase #6B7280. Product tiles #F6F7F9 with a #EEF0F3 border and 32 px corners. Hero wash for launches and covers, dark Console (#1E222D, dot grid, green glow) for org chart and admin content, plain white otherwise. One headline and one product demonstration per image. One action, on the last carousel slide only, in a #323846 pill.

## Content limits (these override the kit's examples)
- Facts only from the Approved list in the OneDirectory Social: Operating System doc. The kit's sample content is layout, not approved copy.
- The 31% "average profile completeness" research card is NOT approved. Do not publish it or any statistic unless the number, sample, period and source are on the Approved list or Greg supplies them.
- Customer quotes (the Multipli card) only with wording, logo and photo Greg has approved for that post.
- Category is employee directory software. No SharePoint integration claims. Teams and Outlook claims only as the Approved list states them.
