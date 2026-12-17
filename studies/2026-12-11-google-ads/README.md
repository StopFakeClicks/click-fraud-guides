# How often did a Google Ads visit come from an IP that had already visited the same site?

In this stopfakeclicks sample, **2,181 of 16,054 visits (13.6%)** came after an earlier visit from the same IP to the same site. Counting first visits too would give 3,631 (22.6%). The difference is 1,450 first visits.

[Full table and definitions](https://stopfakeclicks.com/guides/click-fraud-statistics-google-ads#data) · [Download the aggregate CSV](https://stopfakeclicks.com/data/google-ads-clicks-2026-12-11.csv) · [How to check an IP address](https://stopfakeclicks.com/tools/ip-checker)

## What was counted

The stopfakeclicks tag recorded visits with an ad click identifier across 11 sites from 11 October through 11 December 2026. A visit here is the first arrival with that identifier. Two sites accounted for 15,525 visits (96.7%). The observations cover a small, uneven customer sample. They cannot establish an industry average, Google billing, fraud or how many people clicked. Different visitors may share an IP address.

Group the visits by site and IP across the observation window. For every group with two or more visits, subtract one first visit.

| Visits per site and IP pair | Pairs | Visits | Visits after the first |
|---|---:|---:|---:|
| 1 | 12,423 | 12,423 | 0 |
| 2 | 1,057 | 2,114 | 1,057 |
| 3 or 4 | 312 | 1,015 | 703 |
| 5 or more | 81 | 502 | 421 |
| Total | 13,873 | 16,054 | 2,181 |

## Check the calculation

Run `python3 verify.py` from this folder. The script checks the published counts and percentages using the bundled [CSV](google-ads-clicks-2026-12-11.csv) with Python's standard library. It checks aggregate arithmetic only. Raw traffic logs, IP addresses and customer identifiers are private.

The first ten rows correspond to the website table. The last two split the first row into first visits and subsequent visits. Each percentage uses 16,054 as its denominator. Measures overlap. The under-24-hour row counts both visits in a qualifying pair, with each visit counted once even if it matches several others.

## Suggested citation

stopfakeclicks, Silver Image Creation Ltd. [Click fraud statistics from 16,054 Google Ads visits across 11 sites](https://stopfakeclicks.com/guides/click-fraud-statistics-google-ads), data through 11 December 2026. Include the sample concentration and the definition of a repeat visit when quoting a percentage.
