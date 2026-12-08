# Roadmap

The first release covers four city bases, arrival essentials, and two itineraries. The [regional index](docs/destinations/index.md) is the coverage checklist. A city appears as a published guide once its arrival, lodging, local travel, and sightseeing sections are usable together.

| Sequence | Destination work | Planning work |
| --- | --- | --- |
| 1 | Published [Hangzhou](docs/destinations/hangzhou.md), [Suzhou](docs/destinations/suzhou.md), and [Nanjing](docs/destinations/nanjing.md). | Compare [day trips and overnight stays from Shanghai](docs/itineraries/shanghai-side-trips.md). |
| 2 | Published [Guangzhou](docs/destinations/guangzhou.md) and [Shenzhen](docs/destinations/shenzhen.md) | [Six days through both cities](docs/itineraries/guangzhou-shenzhen.md) with Hong Kong and Macao transfer options. |
| 3 | Published [Chongqing](docs/destinations/chongqing.md) and [Guilin and Yangshuo](docs/destinations/guilin-yangshuo.md). | [Compare second bases from Chengdu](docs/destinations/chengdu.md#choose-a-second-base-after-chengdu) or plan [five to seven days in Guilin and Yangshuo](docs/itineraries/guilin-yangshuo.md). |
| 4 | Published [Kunming](docs/destinations/kunming.md), [Dali](docs/destinations/dali.md), [Lijiang](docs/destinations/lijiang.md), and [Harbin](docs/destinations/harbin.md). | Compare two-day routes in [Dali](docs/destinations/dali.md#plan-two-full-days), [Lijiang](docs/destinations/lijiang.md#plan-two-full-days), and [winter Harbin](docs/destinations/harbin.md#plan-two-full-winter-days), or [check a China–Laos rail connection](docs/destinations/kunming.md#continue-to-laos-by-train). |
| 5 | Published [Shenyang](docs/destinations/shenyang.md), [Wuhan](docs/destinations/wuhan.md), [Luoyang](docs/destinations/luoyang.md), [Changsha](docs/destinations/changsha.md), [Datong](docs/destinations/datong.md), and [Pingyao](docs/destinations/pingyao.md). Continue filling gaps across central, northern, northeastern, and western mainland regions. | [Add Datong from Beijing](docs/destinations/datong.md#get-there-and-choose-a-base), [Shenyang between Harbin and Beijing](docs/destinations/harbin.md#continue-to-beijing-by-rail), [Changsha between Wuhan and Guangzhou](docs/destinations/changsha.md#plan-two-nights), or [compare Pingyao](docs/destinations/pingyao.md#check-your-mainland-entry-basis-first) and [Luoyang](docs/destinations/luoyang.md#book-the-two-rail-legs) between Xi’an and Beijing. Publish province introductions as local coverage expands. |

Dates depend on source availability. New travel areas with distinct entry procedures get their own entry pages when coverage expands.

## Maintenance cycle

1. Before editing, have an independent reviewer open the currently published version as an English-speaking, first-time visitor who has neither a destination nor a booking. Start at the homepage and try to pick a trip, identify what to prepare, and reach the first hotel with an offline backup. Record the baseline commit, click path, traveler impact, and a retest for actionable gaps. The reviewer works from the published guide before seeing the proposed changes. [Initial independent audit](docs/project/audits/2026-12-07-first-time-traveler.md)
2. Check current entry, rail, and booking sources and review public corrections. Give priority to rules that could invalidate booked trips and gaps that prevent a first-time visitor from proceeding.
3. Follow the roadmap to add or improve a small, complete batch. Include Chinese names, independent transport and booking steps, and a fallback for the main activity.
4. Review changed pages for internal links, itinerary handoffs, primary sources, and the date and scope of any volatile claims. Apply updates to all pages that rely on a changed rule and rerun the traveler scenario behind each fix.
5. Record reader-facing changes in [the changelog](CHANGELOG.md). If an official site cannot be reached or gives conflicting instructions, describe what travelers can confirm through the operator instead of advancing the verification date.

The [contribution guide](CONTRIBUTING.md) describes the structure of a publishable guide. The [project survey](docs/project/related-projects.md) records the references for the initial design.
