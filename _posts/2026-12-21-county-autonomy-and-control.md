---
layout: post
title: "Autonomy and Control: A Strategy Game Map of US Counties"
date: 2026-12-21 09:00:00 -0500
categories: data governance
description: Strategy games split provinces by autonomy and control. I built both measures for every US county from Census data and found they barely line up.
---

> **A note before you start:** I'm not a formal sociologist or social scientist. This is a silly post that tries
> to connect ideas from grand strategy games to the county-level data that's publicly available in the US. Treat
> the numbers as an exploration, not as research.

{% assign eu5_shot = site.static_files | where: "path", "/assets/county-autonomy/eu5_control.png" | first %}
{% if eu5_shot %}
![The control map mode in Europa Universalis V](/assets/county-autonomy/eu5_control.png)

*This is the control map mode in* Europa Universalis V*, for a Kingdom of Padua campaign. Each number is a location's
"control", in percent. 
*Game by Paradox Interactive, screenshot shown here for commentary.*
{% endif %}

## How strategy games handle this

I enjoy grand strategy games with a ton of complex, inscrutable features. I have spent hundreds of hours in EU4 and EU5, two games from Paradox Interactive, learning how these features work. It's like the popular board game Risk on performance-enhancing drugs. Grand strategy games are based on numerical models of how a soveign country works. You tweak numerical factors related to your nation and you also make decisions to try and achieve some worldly (and often colonial) goal. Along the way, the gamer should learn some lessons about the trade-offs of statecraft, some geography, and maybe even something about the horrors of colonialism.

![My Steam library page for Europa Universalis IV, showing 724.2 hours of play time](/assets/county-autonomy/eu4_play_time.jpg)

In the game, most people will try to paint a political map in their team's color, but painting the map isn't the same as effectively ruling it. Most of these games have some number in the underlying spreadsheets that state how much of a subregion's wealth and manpower actually reach your capital's grasp. Each Paradox game frames this concept a bit differently.

**Europa Universalis IV** uses a concept they call *local autonomy*. Every province has a value from 0 to 100%. High autonomy means the
province keeps more of its own taxes, production and soldiers, and the capital gets less. Lowering autonomy gives
you more money (the taxman is more effective), but it makes people angry and can set off revolts. Raising autonomy can buy peace at the cost of income. So
autonomy is a deal: the capital trades revenue for quiet peasants. Lands close to the capital army are low autonomy. Far-off colonies and newly taken land tend to sit at high autonomy, and pulling them in takes years.

**Europa Universalis V** splits the idea in two. Places still have privileges and estates that pull power away
from the crown. But it also adds another concept called *control*, which is about governing reach. Power flows out from the capital and from
administrative centers, and it fades the farther it has to travel. Roads, rivers and the sea make it travel
farther. Mountains and marshes stop it. A province can be fully yours on paper and still pay very little tax, simply because
the state's tax enforcers can't get there.

Other Paradox games have their own versions that I won't waste time on here, but so you know:
- **Crusader Kings** is all about levels of vassalage and making them happy.
- **Victoria** separates different levels of 'states', to complicate things.
- **Hearts of Iron IV** uses *compliance* and *resistance* for occupied land, hearts and minds sort of thing.

The common lesson is that holding a territory under your jurisdiction and actually running it are different things. The real world works in a similar
way. In the US, the federal government has some degree of power over all the USA's land and each individual state holds some degree of power over their land on paper. But how much an individual county runs
itself, and how far the state capital actually reaches into that county, varies a lot. **Not everyone pays their taxes in full yaknow**... We could continue to subdivide this concept even smaller than the county level, but it starts to become messy and intractable.

**This post comes from an internal curiousity. I want to know if anyone measures these concepts that I know of from a grand strategy video game for real places, real individual counties. I found that some sociologists do, but not at the scale I wanted to measure. So I
built a rough version for every county in the United States.**

## My idea: use two axes to describe state autonomy and control in the USA today like EU5 does in the game, I do not want to use only one axis

EU5 treats autonomy and control as two dimensions. More autonomy means less control. In our real-world, we can define them as:

- **Autonomy** is what a county is *allowed* to do on its own. Can it set taxes, run schools, pass its own rules?
- **Control** is what the central state can *actually* reach from the people of a county. Can it measure the number of people, collect taxes, and fully enforce the law out there?

If they are separate dimensions, you get four kinds of places, not two:

| | High control | Low control |
|---|---|---|
| **High autonomy** | Governed from multiple levels, well reached | Self-governing, far from the capital |
| **Low autonomy** | Run from the capital with little independence | Dependent on bigger gub'ment and hard to reach |

Switzerland's cantons and Germany's states sit in the top left. A region where the capital claims full power on
paper but can't enforce it sits bottom right. There are some examples in eastern Russia or Africa I could place here.

Social scientists have names for both ideas. Michael Mann separates a state's *despotic power*, what its rulers can
do without bargaining with anyone, from its *infrastructural power*, its ability to actually carry out decisions
across its territory. EU5's control is basically infrastructural power. EU4's autonomy is closer to what Charles
Tilly described in early modern Europe: rulers bargaining with local elites, trading lower tax revenue for cooperation.
That's the "revenue for quiet peasants" deal above.

## What already exists

Political scientists measure both axes in different ways, but few of their big datasets go down to the level of US counties.

**The Regional Authority Index (RAI)**, by Hooghe, Marks and Schakel, is a great numerical measure of autonomy. It scores each
level of regional government on *self-rule* (its own taxes, policy and institutions) and *shared rule* (a say in
national decisions). It does include US counties, but as a single tier per state. Every county in a state gets the
same score, and in many states counties aren't coded at all. A map of that would just be a state map.

**V-Dem** has the closest thing to EU5's control number: an expert estimate of the share of a country's territory
the state really controls. But it's one number for the whole country. So this is not as useful for the individual county level within the USA.

**Distance-decay studies** show that control fades with distance. Michalopoulos and Papaioannou found that national
institutions in Africa matter less the farther you get from the capital. Jeffrey Herbst made a similar argument
about how African states projected power. For the US, Campante and Do found that states whose capitals sit far from
where people live (think Albany or Sacramento) have more corruption, less news coverage of state politics and
worse public services. Their measure is per state, though, not per county. I don't think this is a great metric in the age of fast cars and the internet, but I want to use something.

I did not want to apply their methods to the USA at the county level, so I came up with my own metric based on the literature that already exists on this topic. 

## A first pass

My first version was simple. Each axis had two inputs, ranked as percentiles across all 3,142 counties:

- **Autonomy:** the share of revenue that local governments in the county raise themselves, from the 2022 Census of
  Governments, plus how much of all state and local revenue the state leaves to local governments.
- **Control:** straight-line distance from the county's population center to the state capital, plus the 2020
  Census self-response rate. James Scott calls a state's ability to see and count its people *legibility*; a place
  where the Census has to knock on every door is a place the state sees poorly.

Even this rough version found the main result: across counties, autonomy and control were almost uncorrelated
(r = −0.05). I also tried letting a clustering algorithm (k-means) find natural groups. It found none worth naming;
the silhouette score was about 0.22 for every number of clusters, which means counties form one continuous cloud,
not clean types.

But the first pass had a big hole. It measured money and distance, and nothing about law. A county can raise all
its own money and still need the state's permission for almost everything. So I went back to the research.

## Another pass at inventing heurstics

**Autonomy.** The [Local Autonomy Index 2.0](https://www.tandfonline.com/doi/full/10.1080/13597566.2023.2267990)
(Ladner, Keuffer and others, 2023) is the current standard for local government. It scores seven dimensions,
including legal autonomy, policy scope, financial autonomy, and *non-interference*: how much higher levels of
government leave local governments alone. The RAI's self-rule score covers similar ground.

**Control.** [Hanson and Sigman (2021)](https://websites.umich.edu/~jkhanson/resources/hanson_sigman21.pdf) measure
state capacity through extractive, coercive and administrative capacity. [Brambor and others (2020)](https://journals.sagepub.com/doi/10.1177/0010414019843432)
add *information capacity*: how well a state can count and record its people. And [Acemoglu, García-Jimeno and
Robinson (2015)](https://economics.mit.edu/sites/default/files/publications/State%20Capacity%20and%20Economic%20Development%20-%20A%20Networ.pdf)
measure local state presence by counting state employees in each municipality.

I mapped each of those dimensions to public data I could scrap from the internet for every county (no account or API key reliant data btw):

| Axis | Dimension | Indicator | Source | Varies by |
|---|---|---|---|---|
| Autonomy | Financial | Own-source share of local revenue | Census of Governments 2022 | County |
| | Financial | Local share of state + local revenue | Census of Governments 2022 | State |
| | Policy scope | Local share of state + local direct spending | Census of Governments 2022 | State |
| | Legal | Dillon's rule abolished for counties | Brookings (2003), Appendix A | State |
| | Legal | County discretionary authority rank | ACIR (1981), via Brookings | State |
| | Non-interference | Fewer tax and spending limits on local governments | CPHLR/NLC preemption data, 2022 | State |
| | Non-interference | Fewer policy areas the state preempts | CPHLR/NLC preemption data, 2022 | State |
| Control | Information | 2020 Census self-response | Census Bureau | County |
| | Information | ACS 2016–20 self-response | Census Planning Database 2022 | County |
| | Reach | Closeness to the capital (log distance) | 2020 population centers | County |
| | Administrative | State public-administration jobs per resident | BLS QCEW 2023 | County |
| | Coercive | State police jobs per resident | BLS QCEW 2023 | County |

The own-source share adds up the revenue of every local government in the county: the county itself, cities,
towns, school districts and special districts.

$$\text{own-source share} = \frac{\text{own taxes} + \text{charges} + \text{misc. revenue}}{\text{own revenue} + \text{federal aid} + \text{state aid}}$$

Utility and liquor store revenue are left out, and so is money passed between local governments. I don't think that will matter too much but maybe later work?

I also tested three more indicators and left them out. The share of local taxes that aren't property taxes, and
local debt relative to revenue, didn't line up with anything else; they track which taxes a state allows, not how
much say a place has. Federal tax returns per resident looked like a good measure of how well the state can tax
people, but its top counties were Denali, Alaska, McMullen, Texas and Teton, Wyoming. That's because of old people, age structures, and
second homes, not necessarily state reach.

### Each axis is really two

My first try combined each axis with a one-factor model, the way Hanson and Sigman do. It fit badly. A two-factor
model shows why: each axis splits into two separate dimensions.

![Two-factor loadings for every candidate indicator](/assets/county-autonomy/v2_loadings.png)

So, as the LAI metric does, I built four sub-indices, each the average of its standardized indicators, and averaged them
in pairs:

- **Autonomy = fiscal autonomy + legal autonomy**
- **Control = legibility (thanks Scott) + physical presence**

Therefore, each county then gets a percentile on each axis.

### Money and Law pull in opposite directions

The biggest finding is that **fiscal and legal autonomy are negatively correlated** (r = −0.36). Texas, Colorado,
Nebraska, Georgia and Missouri let local governments raise much of their own money, but bind counties with Dillon's
rule, tax limits and preemption. Vermont, New Mexico, Delaware, Hawaii, Oregon and Alaska do the reverse: the state
holds the money, but local governments have more legal room.

![Map of legal autonomy by county](/assets/county-autonomy/v2_legal_autonomy_map.png)

This looks odd. States often add tax limits *because* local property taxes get heavy. California's Proposition 13 in 1978 and Colorado's TABOR amendment in 1992 both came out of taxpayer revolts
against rising local taxes. So heavy local taxing tends to come first, and the state's limits follow. The causation appears to run both ways, which is somewhat confusing at times. People are irrational and messy and sometimes voters get in-front of the local/state government before they even raise taxes.

### Control

A 'presence' measure counts where the state puts their people: such as state offices and state police posts. The most controlled counties in this metric are the capitals themselves: Cole County, Missouri (Jefferson City), Lewis and Clark, Montana (Helena), Mercer, New Jersey (Trenton), Merrimack, New Hampshire (Concord) and Washington, Vermont (Montpelier). That's how control works in EU5 too for the most part. CA state has 90k employees in Sacremento, 26k in the bay area, but only 20k in LA county. This means we will find lower 'control' in LA. 

![Map of physical state presence by county](/assets/county-autonomy/v2_presence_map.png)

The bottom of the control scale is kinda meaningless right now. Among counties of 25,000 people or more, the least controlled are
Starr, Maverick and Hidalgo in Texas, Hendry in Florida and Coffee in Georgia. They rank low mostly because of
legibility: fewer households mailed back their Census forms. But we should remember that self-response rates go down with poverty, language
barriers, and unusual housing. These counties measure the people as much as the state-level. Reminder here that I use 'state' to refer to the mid-level governance unit in the USA (federal-**state**-local) as well as the wider concept of 'state'.

I will admit this measure misses the state in a key way. Since 2021, Texas's Operation Lone Star has sent a bunch of state troopers and National Guard to the Rio Grande Valley, and federal Border Patrol is everywhere
there... None of that shows up, because deployed troopers are counted where they're permanently assigned, and
federal agents aren't state employees at all. So "low control" here means "few permanent state staff and low Census
response". It doesn't mean the state is absent, and it certainly doesn't mean lawless. Blasting away a bunch of taxpayer money to police a largely ineffectual border wall does increase some idea of control there, but is not captured in this europa universalis-based number and math fun.

## Putting them together

![Continuous two-dimensional color map of autonomy and control by county](/assets/county-autonomy/v2_bivariate_map.png)

Each county's color comes from its two percentiles. Lightness shows autonomy: light counties have little, dark ones
have a lot. Hue shows control: orange counties are hard for the state to reach, blue ones are well reached, and gray
ones sit near the median.

The two axes are only weakly related (r = 0.16). Knowing how much a county governs itself tells you very little
about how well the state reaches it, so the four-quadrant picture holds. Splitting each axis at the median:

| Quadrant | Counties | Share of people | Biggest examples |
|---|---|---|---|
| Self-governing, well reached | 959 | 40% | King WA, Santa Clara CA, Manhattan, Alameda CA |
| Self-governing, far from the capital | 613 | 25% | Los Angeles, Cook IL, San Diego, Orange CA |
| Run from the capital | 613 | 18% | Maricopa AZ, Travis TX, Oakland MI, Collin TX |
| Dependent and hard to reach | 957 | 16% | Harris TX, Dallas TX, Clark NV, San Bernardino CA |

Houston and Dallas landing in "dependent" may surprise people. It's the Texas pattern at work: those counties
raise plenty of their own money, but Texas state government gives counties the least legal room of any state in this data, just
ahead of Arizona. They also rank low on legibility, mostly because fewer households answer the Census Bureau's
ongoing American Community Survey on their own. Los Angeles goes the other way. It's around the middle on tax money per resident garnered over the full tax base, but California's counties have far more legal room than Texas's, so it comes out self-governing. It's far from
Sacramento and has few state staff per resident, so its control is low in my analysis.

These quadrants are very different from my first pass. About half of all counties moved, and autonomy rankings
changed the most, because the first pass had no legal side at all.

![First pass vs. final percentiles](/assets/county-autonomy/v2_vs_v1.png)

## The extremes

Tiny counties dominate any ranking where each county counts people once. Loving County, Texas has 64 residents. So these
lists only include counties with at least 25,000 people.

**Most autonomous.** Counties in North Carolina and Kansas top the combined index: Mecklenburg (Charlotte), Granville
and Dare in North Carolina, and Douglas (Lawrence) in Kansas. Both states pair a solid local share of revenue with
relatively few legal limits on counties, so they score high on both halves.

**Least autonomous.** Arkansas holds the bottom: Johnson, Lonoke, Hot Spring, Crawford and Boone counties. Arkansas
funds most local services from the state, so its counties are near the very bottom on fiscal autonomy, and only
middling on legal room.

**Most controlled.** The capital counties: Cole MO, Lewis and Clark MT, Mercer NJ, Merrimack NH and Washington VT.

**Least controlled.** Starr, Maverick and Hidalgo in Texas, Hendry FL and Coffee GA. As above, that mostly reflects
low Census self-response, not an absent state.

| | Most | Least |
|---|---|---|
| **Autonomy** | Mecklenburg NC, Granville NC, Dare NC, Douglas KS | Johnson AR, Lonoke AR, Hot Spring AR, Crawford AR |
| **Control** | Cole MO, Lewis and Clark MT, Mercer NJ, Merrimack NH | Hendry FL, Starr TX, Coffee GA, Maverick TX |

The sub-indices have their own stories. On fiscal autonomy alone, Florida and Colorado lead: Sumter County, home of
The Villages, raises 88% of its local revenue itself, and the ski counties of Eagle (Vail) and Pitkin (Aspen) are
close. But these are better examples of *wealth* than of self-rule. State aid formulas are built to send more money
to poorer places, so rich places look "self-reliant" almost by default. And much of The Villages is run through
community development districts set up by its developer, which is privatized governance, not local democracy.

## Two people, two systems

Numbers like these are easier to understand through people. The two below are composites I made up to show how
the laws work. They are not real people, but the laws they deal with are real.

**Elena runs a small cattle operation in Presidio County, Texas.** Her county shows the Texas split clearly. On
fiscal autonomy it's in the top quarter (75th percentile): local governments there raise about half their own
revenue. On legal autonomy it's in the bottom 5%, like every Texas county. Put together, it sits at the 21st
percentile on autonomy and the 5th on control. Austin is more than 600 km away, and only 28% of households sent
back their 2020 Census forms on their own.

- *Day to day,* she barely sees the state. Texas counties have almost no power to zone land outside of towns, so
  nobody tells her what she can build on her ranch. Her property tax pays for the county roads and the local
  school.
- *But autonomy in Texas is mostly about money, not rules.* The county can tax, but it can't pass most kinds of
  local laws. When she wants something changed, she drives to the county commissioners, and they often tell her
  it's up to the Legislature.
- *Low legibility has a cost too.* When people get missed in the Census, the county loses out, because many state
  and federal funding formulas use those counts. A county the state can't see well can end up with less money than
  it should get.

**Sam teaches high school in Chittenden County, Vermont.** His county is the mirror image. It's in the bottom 1% on
fiscal autonomy but the 72nd percentile on legal autonomy; together, the 8th percentile on autonomy. On control it's
at the 98th percentile. Montpelier is about 50 km away, and three in four households answered the Census on their
own.

- *His school's budget is voted on locally, but the money comes from the state.* Vermont pays for schools out of a
  statewide Education Fund, paid for in large part by a statewide education property tax. Towns vote on their
  school budgets, but a richer town can't just outspend a poorer one; spending more per student raises that town's
  tax rate. Sam's students get funding that doesn't depend much on how rich their town is.
- *When he and his partner plan a woodworking shop on some land outside town,* they check Act 250, Vermont's
  state land-use law. Commercial projects over a set size need a state permit, so they keep the shop small. The
  state is close, and it pays attention.
- *High control makes things predictable.* Services are nearby and the rules are clear. The trade-off is that
  the money decisions are made in Montpelier, not in his town.

Neither system is simply better. Elena's county has money but few powers, and a state that can barely see it.
Sam's has powers but little money, and a state that's always close. A game would put both on one slider. Real
places mix the pieces in ways no single number captures.

## Two questions to ask about any place

The indices are rough, but they boil down to two useful questions:

1. **Who decides?** (autonomy) Does the county have the money *and* the legal power to act, or does one of them sit
   in the state capital?
2. **Who shows up?** (control) Does the state have people nearby, and can it see who lives there?

The second question also tells you how much to trust a law on paper. In a county where the state is thin on the
ground, a new state law and the same law in practice can be very different things, just like a province at 10%
control.

## What this map can't tell you

This is a blog post, not a peer-reviewed index, and the choices matter:

- **The US state isn't one capital radiating outward.** American state power runs through many layers: federal
  agencies, courts, contractors and private partners. Historians and sociologists have argued this for years (see
  Novak, Mettler, and Morgan and Campbell in the reading list). Measuring only the state capital's reach misses a
  lot of that.
- **Legibility partly measures the people, not the state.** Census self-response falls with poverty, language
  barriers, rural addresses and low trust. A better version would take those out before calling what's left
  "state reach."
- **Fiscal self-reliance partly measures wealth.** Rich places need less state aid. A better version would control
  for property values or income.
- **Legal autonomy is per state, and partly old.** The ACIR ranking is from 1980 and the Dillon's rule coding from
  2003. Every county in a state gets the same legal score.
- **Distance is not travel time.** A straight line ignores roads, mountains and ferries.
- **Some state jobs were estimated, and some are prisons.** The Bureau of Labor Statistics hides counts in small
  counties; for 434 counties (public administration) and 607 (state police) I spread each state's hidden remainder
  by population. Public administration also covers prisons, so a prison town shows more state presence.
- **The sub-indices are rough.** Their internal consistency (Cronbach's alpha) runs from 0.44 to 0.70, and I chose
  equal weights. The LAI weights some dimensions more; other weights would give somewhat different rankings.
- **Nothing here is validated against an outcome yet.** A real test would check whether control predicts something
  the theory says it should, like Census coverage errors or corruption convictions.
- **Tribal nations are missing.** Tribal governments are sovereign and aren't counted as local governments in the
  Census of Governments. State reach on tribal land is also limited by federal law. So counties that are largely
  reservation land, like McKinley NM or Oglala Lakota SD, look less autonomous and less reached than the people
  living there really are. A proper version would treat tribal nations as their own layer.
- **Percentiles are relative.** "Low control" means less than the median county. It does not mean lawless.
- **Some gaps were filled.** New York City files its finances as one government, so all five boroughs share it.
  Connecticut has no county governments, so its eight counties get the statewide value. A few remote Alaska areas
  were counted in person and have no self-response rate, and 234 Census tracts report a placeholder self-response
  of exactly 100%; those got state medians or were dropped.

## Is this just red and blue?

Any map of US counties invites the question: is it really just partisanship? The Cook Political Report's Partisan
Voting Index (PVI) is the standard measure of partisan lean, but Cook only publishes it for states and
congressional districts. So I computed a PVI-style lean for every county the same basic way: the county's
Republican share of the two-party presidential vote, minus the national share, averaged over 2020 and 2024. R+10
means 10 points more Republican than the country as a whole. (Cook's own formula may weight the two elections
differently.)

Here is that lean laid over the two-dimensional plot from above:

![Partisan lean of every county over the autonomy and control plot](/assets/county-autonomy/partisan_overlay.png)

The short answer is: a little, but not much.

- **The two axes explain about 6% of the variation in county lean** (R² = 0.06). Just knowing which state a county
  is in explains 35%. Adding all four sub-indices on top of the state only raises that to 39%.
- **The direction is consistent.** More autonomy and more control both go with a slightly more Democratic lean.
  Weighted by population, the two "self-governing" quadrants lean D+3 and D+4, while "run from the capital" leans
  R+5 and "dependent and hard to reach" leans R+7. But the *median county* in every quadrant is solidly Republican
  (R+16 to R+28), because most counties are small and rural.
- **The bluest cell is a few big cities.** The D+16 cell (fairly high autonomy, bottom fifth on control) is mostly
  Los Angeles, Cook County and Philadelphia: large Democratic counties far from their state capitals. The least
  autonomous fifth leans Republican at every level of control, from R+2 to R+15.
- **Legal autonomy is mostly a red-state, blue-state difference.** It correlates with lean across the country
  (r = −0.22) but not at all within states (r = 0.00), because it's measured per state. That fits research on
  preemption, which finds it is driven largely by conflicts between Republican-led legislatures and
  Democratic-leaning cities.
- **State presence leans a bit blue within states** (r = −0.19). Capital counties like Travis (Austin), Dane
  (Madison) and Leon (Tallahassee) lean well Democratic even in red states. But not all of them do: Cole County,
  around Jefferson City, Missouri, leans R+18.

So partisanship and the two axes overlap, mostly through state laws and big cities, but they are not the same
thing. Most of the variation in autonomy and control has nothing to do with how a county votes. The usual cautions
apply: these are counties, not people, and presidential voting is only one measure of partisanship. The arrows can
also point both ways. Partisan legislatures write preemption laws, and big cities may vote the way they do partly
because of how they are governed.

## Data and code

- [build_partisan.py](/assets/county-autonomy/build_partisan.py) and
  [county_partisan_lean.csv](/assets/county-autonomy/county_partisan_lean.csv): the PVI-style county lean and its
  comparison with the indices. County presidential results for 2020 and 2024 are from
  [Tony McGovern's compilation](https://github.com/tonmcg/US_County_Level_Election_Results_08-24); their national
  totals match the official FEC counts to within 0.03%. Alaska reports by state house district, so its boroughs
  get the statewide lean.
- [build_v2.py](/assets/county-autonomy/build_v2.py) and [maplib.py](/assets/county-autonomy/maplib.py): the final
  indices, maps and charts
- [county_autonomy_control_v2.csv](/assets/county-autonomy/county_autonomy_control_v2.csv): every indicator,
  sub-index, percentile and quadrant
- [build_map.py](/assets/county-autonomy/build_map.py) and
  [county_autonomy_control.csv](/assets/county-autonomy/county_autonomy_control.csv): the first pass, including the
  clustering test. build_v2.py reads this CSV, so run build_map.py first.
- Census Bureau, [2022 Census of Governments, finance individual unit file](https://www.census.gov/data/datasets/2022/econ/local/public-use-datasets.html)
- Census Bureau, [2020 Census self-response rates](https://www2.census.gov/programs-surveys/decennial/2020/data/2020map/2020/)
  and [2020 county population centers](https://www2.census.gov/geo/docs/reference/cenpop2020/county/)
- Census Bureau, [2022 Planning Database](https://www2.census.gov/adrm/PDB/2022/) (ACS self-response by tract)
- Census Bureau, [2020 cartographic boundary files](https://www2.census.gov/geo/tiger/GENZ2020/shp/)
- Bureau of Labor Statistics, [QCEW 2023 annual data by industry](https://data.bls.gov/cew/apps/data_views/data_views.htm)
  (NAICS 92 and 922120, state government)
- CPHLR and National League of Cities, [State Preemption Laws dataset](https://lawatlas.org/datasets/preemption-project) (Nov 2022)
- Richardson, Gough and Puentes, [*Is Home Rule the Answer?*](https://www.brookings.edu/wp-content/uploads/2016/06/dillonsrule.pdf)
  (Brookings, 2003), for Dillon's rule and the ACIR county ranking

## References Used

- Michael Mann, "The Autonomous Power of the State" (1984), on despotic and infrastructural power
- Charles Tilly, *Coercion, Capital, and European States, AD 990–1990* (1990)
- James C. Scott, *Seeing Like a State* (1998), on legibility
- Hooghe, Marks, Schakel et al., [*Measuring Regional Authority*](https://garymarks.web.unc.edu/wp-content/uploads/sites/13018/2021/03/Hooghe_Marks_Schakel_Niedzwiecki_Osterkatz_Shairrosenfield_Measuring-regional-authority_2016.pdf)
  (2016), and the [RAI-MLG codebook](https://garymarks.web.unc.edu/wp-content/uploads/sites/13018/2021/04/Codebook-RAI-MLG_april-2021.pdf)
- Ladner, Keuffer and others, [Local autonomy around the world: the LAI 2.0](https://www.tandfonline.com/doi/full/10.1080/13597566.2023.2267990),
  *Regional & Federal Studies* (2023)
- Hanson and Sigman, [Leviathan's Latent Dimensions](https://websites.umich.edu/~jkhanson/resources/hanson_sigman21.pdf),
  *Journal of Politics* (2021)
- Brambor, Goenaga, Lindvall and Teorell, [The Lay of the Land: Information Capacity and the Modern State](https://journals.sagepub.com/doi/10.1177/0010414019843432),
  *Comparative Political Studies* (2020)
- Acemoglu, García-Jimeno and Robinson, [State Capacity and Economic Development: A Network Approach](https://economics.mit.edu/sites/default/files/publications/State%20Capacity%20and%20Economic%20Development%20-%20A%20Networ.pdf),
  *American Economic Review* (2015)
- Müller-Crepon, Hunziker and Cederman, [Roads to Rule, Roads to Rebel](https://ideas.repec.org/a/sae/jocore/v65y2021i2-3p563-590.html),
  *Journal of Conflict Resolution* (2021), on travel time as state reach
- Campante and Do, [Isolated Capital Cities, Accountability and Corruption](https://www.nber.org/papers/w19027),
  *American Economic Review* (2014)
- Michalopoulos and Papaioannou, "National Institutions and Subnational Development in Africa," *Quarterly Journal
  of Economics* (2014)
- Jeffrey Herbst, *States and Power in Africa* (2000)
- William J. Novak, "The Myth of the 'Weak' American State," *American Historical Review* (2008)
- Suzanne Mettler, *The Submerged State* (2011)
- Kimberly J. Morgan and Andrea Louise Campbell, *The Delegated Welfare State* (2011)
- [V-Dem dataset](https://v-dem.net/data/the-v-dem-dataset/)
- The Cook Political Report, [Cook Partisan Voting Index](https://www.cookpolitical.com/cook-pvi)
- [Why States Preempt City Ordinances: The Case of Workers' Rights Laws](https://academic.oup.com/publius/article/54/1/121/7191231),
  *Publius: The Journal of Federalism* (2024)
