# OneDirectory social design kit

Give this folder to the designer or agent. The published examples have final-sized PNGs under examples/. The SVG masters have live type, vector shapes and embedded product imagery, so they can be opened individually in a vector editor. Install the included Roboto weights for matching typography. Content and layout settings live in content.json and render.py.

## Choose a composition

| Communication goal | Master | What makes it work |
|---|---|---|
| Introduce a release | posts/01-feature | Name the change. Show the real menu or control that proves it. |
| Share one research finding | posts/02-research | Set one percentage above the finding. Each green cell represents one percentage point. Keep scope and source visible. |
| Tell a customer story | posts/03-customer | Match the client's panel colour, approved logo and case-study photograph. Keep the 62/38 split. |
| Introduce a question or article | posts/04-editorial | Center a short hook over the homepage wash and place product proof below. |
| Spotlight an office | posts/05-office | Lead with the actual office browser. Name one place beneath the visual. |
| Make a landscape link card | posts/06-link | Use the site's dark and muted headline pairing beside a profile screenshot. |
| Teach a multi-step task | carousel/01–07 | Open with the hero, organize three routes in cards, show the product, and finish with one invitation. |
| Build a background | backgrounds/01–03 | Use Console for admin content, hero for a launch, or the neutral bento tile for a product insert. |

## Adapt a template

1. Duplicate the kit. Edit the chosen record in content.json. The title array specifies intentional line breaks. The label is the short upper-right descriptor. The detail is a single sentence on one line, except on the research card where it wraps to two lines.
2. Keep the existing layout name and its required fields. To replace a screenshot or photo, add a PNG in assets/ and put the filename without its extension in image. Use a current demo-tenant capture. For statistical artwork update value, filled, title, source and detail together. Use an integer from 0 to 100 for filled; if the measure is not a percentage, choose a different visual.
3. Run **python render.py** with Python 3 to rebuild standalone SVGs. Run **python render.py --png** with Inkscape installed to rebuild PNGs too. The script resolves paths relative to itself. For a one-off visual edit, work directly in a copy of the SVG so rerendering preserves your version.
4. Check the actual export at 360 px wide. Rebreak a headline before shrinking type. Keep headlines inside the left and right 64 px guides. Make the product action recognizable at feed size. Crop into the relevant control if the viewer needs to read it. Put secondary details in the post caption.
5. The carousel PDF supplied with the kit is the worked example. After making changes run **python make_carousel.py** with Pillow installed to package the seven refreshed portrait PNGs into a new document. Keep slide order numeric.

## Visual rules

Use the homepage component that fits the message. Keep the official light-background wordmark at its existing proportions. The SVG text is editable. Roboto 400, 500, 600 and 700 are supplied.

| Website treatment | CSS reference | Social adaptation |
|---|---|---|
| Desktop hero | 70–74 px Roboto 700, 108% line height, −0.05 em tracking | Retain leading and tracking at larger display sizes. Use balanced line lengths. These social layouts share a left alignment. |
| Section introduction | 42 px Roboto 600, 115% leading, −0.03 em tracking | Use #1E222D for the opening thought and #6B7280 for the next phrase. |
| Feature tile | #F6F7F9 surface, 1 px #EEF0F3 border, 20 px corner, 32 px desktop padding | Social adaptations use a 2 px border, 32 px corners and 24–30 px screenshot inset. |
| Product crop | 12 px inner radius; bleed variant opens at right and bottom | Place the full screenshot proportionally inside the visual stage. Verify the named control stays visible. |
| Hero wash | Green #09D34C at 21% on the left, blue #0096FF at 25% on the right, teal #14B8A6 at 12% in the middle | Use the bundled backdrop and hero-curves.json. The five paths are frozen from the homepage SVG. |
| Console | #1E222D, a faint dot grid and a soft green glow | Use the dark field for the org-chart demonstration and admin content. White type and muted grey secondary type match the website Console section. |
| Customer story | Customer-specific colour and real photo; desktop split 62/38 | Multipli uses #008264 and its white logo. Replace colour, customer_logo, image, excerpt and attribution together for another customer. |
| Primary action | #323846 pill, white Roboto 700 | Put one action on the closing card. A PDF graphic requires the destination URL in the accompanying copy. |

Screen measurements above are desktop CSS pixels. Social canvas sizes and compositions are adaptations. Source stylesheet: https://www.onedirectory.com/css/site.min.css

## Starting briefs

- **Feature launch** — “Use 01-feature for an IT admin. Headline the change to office pages. Use the approved office-page screenshot and a sentence explaining what the admin can do. Return SVG, PNG, caption and alt text.”
- **Research** — “Use 02-research with the approved percentage, audience, sampling period and source supplied below. Describe the measured population accurately. If the denominator or period is missing, flag the gap before publishing.”
- **Customer proof** — “Use 03-customer. Select one contiguous excerpt from this approved customer story, preserve the wording, and credit the organization. Put the story link in the caption.”
- **Carousel** — “Adapt the seven-slide deck for new hires trying to find their regional team. Give each demonstration one action and one matching product crop. End with a single invitation. Deliver the PDF and all seven PNGs.”

## Source notes

The homepage provides the official logo, interface crops, pale product surfaces, curved linework, Roboto typography and the Multipli Credit Union quote. Office artwork uses the demo office browser. The Multipli photograph and white logo are from the same homepage customer-story panel. The percentage is the average across the Microsoft 365 tenants in OneDirectory's own published analysis. The post does not establish a market-wide benchmark or specify the sample size. Use the original study for any expanded claims.

- Homepage and product imagery — https://www.onedirectory.com/
- Source image directory — https://www.onedirectory.com/images/screenshots/ (individual source filenames match the PNG stems with a .webp extension)
- Wordmark — https://www.onedirectory.com/images/logo-onedirectory.svg
- Multiple Org Charts announcement and linked public post examples — https://www.linkedin.com/posts/vinewave_orgchart-employeedirectory-microsoft365-activity-7510609653458698241-MqO2
- People section announcement — https://www.linkedin.com/posts/vinewave_the-employee-directory-is-built-for-your-activity-7496176858724667392-eGtp
- LinkedIn reference sample — the public multiple-charts post shows a close crop of the Console; the linked directory report preview uses a white/pale-green surface, bold headline and product cards; the mistakes article preview uses a green-toned illustration. These are individual public examples. The company feed itself could not be inspected in chronological order.

## Composition and review

Keep the logo at x=72, y=66 on a 1080 px canvas, at 260 px wide. Use x=72 for labels, captions and the domain footer. Large headlines start a few pixels left to optically align the letterforms. The illustration or product stage may extend to x=48. Keep one dominant headline and one product demonstration per slide. Use #6B7280 for the secondary headline phrase. The org-chart slide uses white and #9CA3AF against #1E222D.

Read each PNG at 360 px wide before export. The headline, visual subject and attribution should be recognizable. Detailed interface labels are supporting evidence. If a reader must read a control label, choose a source capture framed around that control. Keep the 7-slide sequence in order to preserve its pacing.

The 31% research artwork represents the published sample. Verify the original study and context before publishing the card. The 100-cell grid encodes the percentage exactly. Its source line and sample description are editable.
