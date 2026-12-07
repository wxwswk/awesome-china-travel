# First-time traveler audit · 7 December 2026

Reviewed the English guide at commit `62bcf0e7ff80ae2306b2da7924d115104bd8a7be` from a first-time visitor's perspective. The traveler speaks English, holds a non-Chinese passport, and starts with neither a destination nor a booking. This was a walkthrough of the committed Markdown and its links. The scenarios below use hypothetical travelers and leave eligibility, availability, and operator hours to the linked official sources.

## 1. Entry asks for a route before the traveler has one · High

**Reproduce.** Start at the homepage, choose **Check how you can enter**, and try to make progress with only your passport type, purpose of travel, and approximate dates. The entry guide opens by asking for the entry and exit ports, dates, and every region. Its table gives six possible entry bases and their conditions. The itinerary pages then ask the reader to confirm entry before paying for flights. [Homepage](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/README.md#start-here) · [Entry guide](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/essentials/entry.md#1-choose-your-basis-for-entry) · [Seven-day route](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/itineraries/first-week.md#what-to-book-first)

**Impact.** The reader has to infer which checks can start with passport details and which need an exact flight or route. Someone comparing a round trip with a trip that continues elsewhere can reach the end of the page with two candidate flights and no clearly recorded basis for either.

**Desired outcome.** Start with the passport and purpose for each traveler. Then ask for one or two provisional routes to test against the relevant official conditions. Before payment, prompt the reader to record the entry basis, what they checked, and any points that still need confirmation for the exact tickets. Make the visa-in-advance and unresolved paths visible from that step.

**Retest.** From the homepage, use hypothetical travelers with different passport types, rough dates, and two flight options. Each traveler should leave with a clear next step and a record of what to recheck before paying if a port, date, connection, or international segment changes.

## 2. The landing page makes short trips harder to choose · High

**Reproduce.** Start with four calendar days, including the days your flights arrive and leave. **Pick a first-trip route** offers a seven-day and a fourteen-day route, both starting in Beijing and ending in Shanghai. **Browse by region** opens a province-level list with four linked city guides and plain-text research leads. The city summaries on the homepage describe sights. The Shanghai guide itself suggests two to four full days and has a day-by-day table. [Homepage](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/README.md#pick-a-first-trip-route) · [Regional index](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/destinations/index.md) · [Shanghai short-stay plan](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/destinations/shanghai.md#plan-two-to-four-days)

**Impact.** The reader has to discover the one-city option and translate full sightseeing days into calendar days. A traveler with a Shanghai round trip can spend time trying to shorten a Beijing–Shanghai itinerary before finding a plan that fits the flight they already have.

**Desired outcome.** From the homepage, let the traveler choose a base by usable days, interests, and tolerance for hotel changes. Put a one-base example alongside the longer itineraries. Show arrival and departure explicitly, and link to the city's sightseeing days and the worksheet.

**Retest.** Start with a four-day Shanghai round trip, landing in the evening on day 1 and leaving on the morning of day 4. The traveler should pick two sightseeing days, one hotel base, and both airport transfers from the linked guide. Repeat with a traveler who has four days and has yet to pick a city. They should be able to compare the published bases and explain their choice.

## 3. The first night depends on instructions across several pages · High

**Reproduce.** Assume a 23:30 landing, a hotel booking, no working mobile data and a wallet that fails its test. **Start here** links to Payments, which describes backup cash, cards, and screenshots. Entry covers first-night documents and registration. Transport covers the official taxi queue and offline fallback. The worksheet has an offline note, and the homepage links to the bilingual travel card below its city list. The seven-day plan's day 1 tells the reader to go to the hotel, connect, and test payment. [Payments and mobile data](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/essentials/money-connectivity.md) · [Entry and accommodation](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/essentials/entry.md#2-save-the-documents-you-may-need-on-arrival) · [Local transport](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/essentials/transport.md#get-around-after-you-arrive) · [Offline note](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/planning/trip-worksheet.md#offline-note-for-arrival-day) · [Travel card](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/essentials/travel-card.md)

**Impact.** The reader has to assemble the sequence just when they may have lost access to it. Saving the wallet and data instructions alone leaves hotel check-in, arrival transport, and the details to show a driver in other pages.

**Desired outcome.** Link to one offline-ready arrival sequence from the homepage and day 1 of the itineraries. Prompt readers to save the terminal, Chinese address, hotel contact, confirmed late check-in, transport fallback and usable payment backup before flying. Include short branches for a missed last train, unavailable data, failed wallet, and private accommodation, with links to the detailed guides.

**Retest.** Save the arrival instructions and a fictional hotel’s details, then turn mobile data and Wi-Fi off. Follow the instructions from the terminal to a confirmed late check-in, including a way to show the address and ask about payment. Repeat with a private host and find the registration instructions from the same checklist.

## 4. The worksheet leaves trip readiness for the traveler to infer · Medium

**Reproduce.** Take the seven-day sample and follow **Copy the trip and budget worksheet**. The sample gives a booking order and alternatives for its day-4 train. The worksheet has blank daily and booking rows, status labels, a room-cost example, and an offline arrival note. Change the date of the train and try to determine whether the revised trip is ready to use. [Seven-day booking order](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/itineraries/first-week.md#what-to-book-first) · [Worksheet bookings](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/planning/trip-worksheet.md#bookings) · [Worksheet budget](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/planning/trip-worksheet.md#budget-in-cny)

**Impact.** The traveler can record changes, but has to infer which related hotel nights, admission slots, onward transfers, and cancellation deadlines to recheck. The status `changed` can describe a confirmed replacement or an outstanding change.

**Desired outcome.** Give the reader one completed example with clearly marked sample dates and costs, plus a short final check. The finished plan should account for every night, name the first and last transfers, show which time-sensitive bookings are confirmed or still pending, and summarize estimated versus committed cost. When a leg changes, prompt the reader to check the connected bookings before releasing existing arrangements.

**Retest.** Copy the seven-day route for an illustrative week. Mark the first train choice as unavailable, choose a hypothetical replacement, and identify the affected hotels, attraction booking, and transfer plan. A second reader should be able to tell what is confirmed, what still needs action, and what to save offline.

## 5. Direct arrivals on city guides lack an onward planning link · Medium

**Reproduce.** Open the Shanghai city guide directly, as if arriving from a search result. The final links lead to Beijing and to money and connectivity. Its transport link reaches the essentials and then the homepage. From the Shanghai guide, reaching the worksheet through guide links takes three links, and the worksheet and itineraries have no direct links from the four city guides. [Shanghai guide](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/destinations/shanghai.md) · [Xi’an guide](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/docs/destinations/xian.md) · [Homepage](https://github.com/wxwswk/awesome-china-travel/blob/62bcf0e7ff80ae2306b2da7924d115104bd8a7be/README.md#start-here)

**Impact.** A reader who has picked a city has to leave that context to find the worksheet or put the city into a sample itinerary.

**Desired outcome.** Give each published city guide a next step into an applicable route or the worksheet. Also link back to the destination comparison for someone still choosing.

**Retest.** Open Shanghai and Xi’an directly. From each, get to a suitable route or the worksheet in one click and return to the destination comparison without using the repository file tree.

## Retest of the Awesome China Travel revision

The independent reviewer repeated all five scenarios against the revised guides. The initial late-arrival retest showed that private-stay registration still depended on a second saved page. A second retest passed after the offline checklist added the registration steps and all three itineraries linked to it on day one.

| Scenario | Outcome |
| --- | --- |
| Passport and flight order | [Start from scratch](../../planning/start-here.md) separates the initial passport check from confirmation of the exact flights. |
| Four days or no city chosen | The [four-day Shanghai case](../../itineraries/four-days-shanghai.md) separates two sightseeing days from arrival and departure. The [base comparison](../../planning/start-here.md#2-choose-one-base-first) helps travelers who have yet to pick a city. |
| Late arrival without data or a working wallet | [First 24 hours](../../essentials/first-24-hours.md) gives transport and payment options and includes the private-stay process in the saved page. |
| An itinerary changes | The [trip worksheet](../../planning/trip-worksheet.md#check-the-plan-before-departure) identifies the affected bookings and which steps need another check. |
| A traveler enters from a city guide | Every published city has direct links to a relevant case and the worksheet. [Shanghai example](../../destinations/shanghai.md) |
