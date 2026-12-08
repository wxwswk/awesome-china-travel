# Contributing

## Who the guide is for

Write all public-facing material in English for travelers visiting mainland China on a foreign passport. Assume the reader cannot read Chinese and may be visiting for the first time. Keep Chinese names, exact interface labels, and phrases to show locally where they help someone find, book, or ask for something. When an official source is available only in Chinese, explain the steps the reader needs in English.

For advice on etiquette and cultural expectations, describe the setting where a traveler may encounter a custom. Use traveler accounts for concrete experiences and official sources for safety, privacy, and venue rules.

## Correct a travel detail

Open an issue with the page link, the claim that needs attention, and the date you observed the change. Include the official notice or booking page when available. If you report a booking problem, include only the information needed to reproduce it, such as the language setting and passport category. Remove passport numbers, confirmation codes, contact details, and barcodes from public posts.

## Write a destination guide

Use an existing city page as a model and cover the following for a first-time visitor. Read a few public English-language traveler reports or videos to identify which experiences interest readers and where they get stuck. Link to relevant examples and describe those experiences as individual reports. Verify booking, prices, opening days, accessibility, and transport with official sources.

- Give a short description of the city and explain how many sightseeing days your route assumes.
- Identify practical lodging areas and how to get there from the airport or station, including similarly named stations and terminals.
- Help readers choose sights by interest, approximate time, and effort. Group activities by neighborhood or a realistic day trip, name what to reserve first, and offer a shorter walk or a backup for rain, sellouts, and closures.
- Where the city can support two routes, give families with children and adults-only groups distinct day plans. State the assumed age or pace, offer a child-focused stop and a rest block for families, and use the adults-only route for deeper visits by interest. Verify each venue’s child ticket, identity, and booking rules when they affect the plan.
- Explain the booking process when it matters for foreign passports. Link the venue or operator and date the information you actually checked.
- Include local food and practical access notes a visitor can act on. Describe specific steps, lifts, walking segments, or available assistance when you can verify them.
- Link the regional index and any route that uses the guide.

## Share a trip case or a resource

Use the [travel case template](docs/project/travel-case-template.md) to propose a route. A case should name its intended traveler, usable sightseeing days, hotel changes, key bookings, and a smaller plan for when something falls through. For a new official resource, include the traveler task it supports, any access or language requirements, and the date you checked it.

For a homepage or guide photo, choose a recognizable landmark, streetscape, meal, or landscape that helps the reader picture the outing. Use a source that permits redistribution and cropping. Crop it to **640 × 420 pixels**, write image descriptions for readers using screen readers, and check the subject and alignment at desktop and phone widths on GitHub. In guides, put the photo near the sight or meal it shows. Credit the photographer, link the license, and note any crop or resize. [Photo credit format](assets/destinations/README.md)

## Verify and submit

Prefer first-party sources for entry rules, tickets, opening details, and transit. Preserve effective dates, applicability, and exceptions. Where a schedule or fee changes often, direct travelers to the operator’s lookup for their exact date. Use a clickable source next to the relevant detail. Field observations should include when and where they applied. Use original wording and submit only material you have the right to license under the [project license](LICENSE).

Give entry updates priority over new city coverage. Check the latest dated Ministry of Foreign Affairs and National Immigration Administration notices, including underlying port tables and new amendments. Update the verification date only after reviewing the relevant sources. State which passport, trip purpose, route, and deadline each rule covers.

Before opening a pull request, follow the changed links and run `python3 scripts/check_links.py` and `git diff --check`. For a new destination, add a direct link under [Destinations](README.md#destinations) on the homepage and in the [regional index](docs/destinations/index.md). Use a text link while a credited photo is unavailable. Record public-facing changes in [the changelog](CHANGELOG.md).
