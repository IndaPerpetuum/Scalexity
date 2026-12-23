# How to reproduce the Scalexity figures

[Return to the article](README.md)

## Run the checks

Use Python 3.12. Run these commands from the repository root. The first uses only the standard library. The plotting scripts use the packages listed in [requirements.txt](requirements.txt).

```sh
python scripts/check.py
python -m pip install -r requirements.txt
python scripts/main_graph.py
python scripts/payne_graph.py
```

The scripts read the included CSV files and write new graphs and a fossil comparison to `build/`. The original figures and data stay in place. The earlier conceptual illustration and the twelve-step drawing are archival images. The plotting scripts reproduce the two quantitative figures in the article.

## Figure 1. Three medians at fixed ages

The [revision 09 length table](data/Scalexity_Combined_323_09.csv) includes 23 earlier project entries and four blocks of observations. Each row contributes one length. Sampling reflects the sources the project selected. These medians describe this collection.

| Block | Rows | Measurement |
| --- | ---: | --- |
| Earlier project records | 23 | A mix of molecular, cellular and multicellular lengths. See the locator field for individual definitions. |
| [NIST CCCBDB](https://cccbdb.nist.gov/diatomicexpbondx.asp) | 100 | Experimental bond lengths |
| [HELCOM BSEP 106](https://helcom.fi/wp-content/uploads/2019/08/BSEP106.pdf) | 100 | Reference cell diameter classes |
| [Royal Ontario Museum](https://burgess-shale.rom.on.ca/) | 50 | Maximum fossil sizes in the Burgess Shale catalogue |
| [Dinokatalog](https://dinokatalog.com/) | 50 | Estimated dinosaur genus lengths |

The original units appear next to each source value. The analysis uses `length_m`. Rows sharing a source, genus or measurement convention may be correlated. The 200 missing age pairs belong to the bond and cell diameter tables. Some of the 23 earlier records have only project identifiers and descriptions. Their original citations still need to be traced before independent reuse.

### Calculation

1. Group by `era` and take the median length in metres in each group.
2. Pair the molecular, cellular and multicellular medians with **13.8, 1.9 and 0.563 Gyr** respectively. These inherited reference ages are fixed inputs. The last came from an earlier multicellular sample. It is not the age of *Bangiomorpha*.
3. Regress the base-10 logarithm of length on the base-10 logarithm of age with an intercept and equal weights. There are three fitted points and one residual degree of freedom.
4. Calculate R² as one minus the residual sum of squares divided by the total sum of squares of the three logged lengths. Evaluate the fitted length at each fossil age and convert metres to millimetres.
5. For the sensitivity check, exclude multicellular rows whose younger age bound is at least 1,000 Ma. Hold the reference ages fixed and repeat.

| Fit | Source rows | Slope | Intercept | Log-space R² |
| --- | ---: | ---: | ---: | ---: |
| Revision 09 | 323 | −6.5866 | −2.4910 | 0.9850 |
| Omit three early fossils | 320 | −6.7004 | −2.3882 | 0.9822 |
| Shallower slope fixed at −5 | 323 | −5.0000 | −3.1093 | 0.9279 |
| Steeper slope fixed at −8 | 323 | −8.0000 | −1.9401 | 0.9396 |

Only the first two fits appear on the main graph. The last two are illustrative alternatives. For each imposed slope the script estimates the intercept from the same three points. Several different slopes score highly on these summaries.

### Three fossil comparisons

| Project record | Age (Gyr) | Reported length (mm) | Full fit (mm) | Fit excluding all three (mm) |
| --- | ---: | ---: | ---: | ---: |
| R007 [*Qingshania*](https://doi.org/10.1126/sciadv.adk3208) | 1.635 | 0.86 | 0.127 | 0.152 |
| R011 [Gaoyuzhuang](https://doi.org/10.1038/ncomms11500) | 1.560 | 300 | 0.173 | 0.208 |
| R023 [*Bangiomorpha pubescens*](https://doi.org/10.1130/G39829.1) | 1.047 | 2 | 2.386 | 3.007 |

The first length is a fragment. The second is a reported maximum. The third is a filament maximum from Butterfield (2000) paired with a revised age from Gibson et al. (2018). The horizontal bar at *Bangiomorpha* spans 1.030 to 1.060 Gyr. The calculation uses the central estimate of 1.047 Gyr. [Full precision results](data/Fossil_check.csv) include reported-to-fitted ratios.

The graph compares these individual records with a fit to sample medians. A gap does not measure the probability of finding a fossil of that size. The complete fit also includes the three observations in its own input sample. Even the exclusion exercise was designed after examining the evidence.

## Figure 2. Volume through geological time

[Payne et al., PNAS 106, 24–27 (2009)](https://doi.org/10.1073/pnas.0806314106) deposited the [supplementary dataset in Dryad](https://doi.org/10.5061/dryad.223). The [included extract](data/payne-2009.csv) retains all 93 observations from the *Full dataset* worksheet of *Supplementary Dataset FINAL 3.xls*. Source row numbers include the original header at row 1. Taxonomic labels retain the authors' grouping, with surrounding whitespace removed.

The x coordinate is the source period midpoint in millions of years before present. The y coordinate is the published volume in cubic millimetres. Within each of the 23 distinct midpoints we highlight the largest volume recorded there. This is a period maximum. A later period may have a smaller maximum. Sampling intensity varies and body volumes depend on geometric assumptions.

These seven rows differ when the two logarithms are rounded to two decimals. The source values remain available. No assumption about which field was intended is needed to reproduce the graph.

| Source row | Genus | Reported log₁₀ | log₁₀ of listed volume |
| ---: | --- | ---: | ---: |
| 13 | *Leedsichthys* | 10.78 | 10.64 |
| 16 | *Shonisaurus* | 10.28 | 10.20 |
| 19 | *Edestus* | 9.08 | 9.16 |
| 22 | *Rhizodus* | 9.28 | 9.34 |
| 25 | *Dunkleosteus* | 9.75 | 9.62 |
| 28 | *Tolypelepis* | 4.94 | 5.56 |
| 34 | *Yunnanozoon* | 2.18 | 3.16 |

For the *Dickinsonia* example the source sheet labels three dimensions as length, width and thickness without giving individual units. The reported volume agrees with an ellipsoid with full axes 900, 550 and 5 in millimetres. The study treats thickness as an estimate. Converting its volume to a single characteristic length would require an explicit choice of shape and axis.

## The twelve functions and eight historical cases

The [comparison file](data/Scalexity_12x8_01.csv) has one row for each of the 96 pairs. Use the paired fields `transition` and `function_id` as the key. Each `case_refs` value contains one or more space-separated keys in [case references](data/case-references.csv). The same evidence summary recurs across functions for a case. Counting those repetitions as independent studies would inflate the evidence.

The matrix gives 20 anchors, 41 follow-up questions and 35 unassessed pairs. Those are reading priorities. They do not measure how complete a transition is. A stronger test would specify inclusion rules, define what counts as a failure and have independent readers score cases before learning their outcomes.

