# Scalexity | When do many parts become one?

![Three median lengths at fixed reference ages, with a second panel comparing the fitted curves to three fossils older than a billion years.](figures/Scalexity_Fossil_Check_01.png)

*Daniel Varga (Inda Perpetuum) · A developing framework for studying organization across scales*

Start with the red diamond at the top of the right-hand graph. It represents a [fossil from the Gaoyuzhuang Formation](https://doi.org/10.1038/ncomms11500), about 1.56 billion years old and up to **30 centimetres** long. At that age, the dashed line gives about **0.17 millimetres**. How can a line that fits the three points on the left so closely miss this fossil by a factor of roughly 1,700?

The line describes three sample medians. The fossil is an unusually large specimen. Comparing them tells us what we lose when we reduce a history of life to three points.

That distinction matters for the question behind Scalexity. When I raise my hand, I say *I did it*. From the perspective of a cell in my finger, I am the larger whole. From the perspective of a city, I am one of the parts. **What would a city have to do before it made sense to call it an individual?**

## Principles

My first sketches put a cell, a person and a city on the same page. I called the idea *Jumping Continuity Theory*. Scalexity grew out of those sketches and a question from [General System Theory](https://doi.org/10.1093/bjps/I.2.134). Which relationships between parts survive a change of scale?

**Here and now.** Begin with the observer. I can see the ridges on my finger. I need a microscope to see the cells. A fossil gives me a preserved shape, but I may never see how its parts exchanged signals. Every comparison needs a scale, a time window and a description of what the observer could detect.

**Two kinds of limits.** A size record can stop increasing because organisms face a physical constraint or because larger specimens rarely survive in the record. Better sampling can move the second limit. The first requires a mechanism we can test independently.

**Jumping continuity.** Imagine taking a photograph of a growing cluster once a minute, then keeping only one frame a day. A gradual change can look abrupt in the second sequence. Several changes can overlap, and earlier forms can persist. I treat continuity as a starting assumption and ask which jumps survive closer observation.

**Nested individuality.** A group becomes a candidate individual when its members sustain an outcome together over time. One useful test is to follow the group through a disturbance. A stronger test asks whether the group can give rise to another group with the same organization.

**Relative time.** A day is the same physical interval for a cell and a city. It may encompass very different numbers of repair cycles. To compare the two, measure how long recovery takes in units of a local process, then repeat the comparison with a different process as the clock.

**Recurrence across scales.** If the same pattern really recurs, we should be able to specify what repeats. For example, draw a network in which each link records a resource exchange. Change how the units are grouped. Does the same distribution of links recur more often than in a randomized network? That is a test of a particular pattern. A resemblance between two drawings is only a reason to run it.

## The 12 steps

Imagine a water main breaks under a street. A resident notices the leak. Somewhere else, a crew opens a map.

The twelve steps below are **questions about functions**. They can overlap, happen in a different order or remain unanswered. Following one repair through all twelve makes it easier to see where the analogy with a living organism starts to strain.

### I. Connection

1. **Interaction and communication.** Can one part change what another does? Trace the path from the resident's call to the dispatcher. Record who received the message, what changed and how long it took.
2. **Cooperation.** Does working together improve the outcome? Compare how quickly two crews isolate the leak when they share information and when they work independently.
3. **Aggregation.** What holds the group together? People watching the leak disperse. A repair team has members, equipment and a duty roster that persist beyond the event.

### II. Integration

4. **Interdependence.** Which parts need one another? A crew can know where to dig and still be unable to work until someone isolates the right section of pipe. Identify the dependency in each direction.
5. **Specialization.** Who does what? Mapping a buried line, operating a valve and testing water quality require different skills. Find out which roles another member can take over.
6. **Boundary and identity.** Where does the system end? Follow the pipe to the reservoir. If the water comes from another municipality, the service network and the administrative map give different answers.

### III. Individualization

7. **Self-maintenance and resource flow.** Can the system restore a measurable condition? Track the water pressure, spare parts and labour required to bring service back.
8. **Information integration and memory.** Does an earlier event change the next response? An old repair log matters if it helps the crew find a hidden valve or avoid a repeated failure.
9. **Coordination and conflict control.** Who decides which street loses water first? Different districts may have competing interests. Record who sets priorities, who can object and how the decision changes.

### IV. Continuation

10. **Collective action.** Did the parts produce a result together? Water flows again at the far end of the network. Movement is optional. A rooted plant can also [activate defences in distant leaves after a local injury](https://doi.org/10.1126/science.aat7744).
11. **Reproduction and reconstruction.** Could this system produce another functioning system? Repairing the original pipe tells us little about whether a new settlement can inherit the organization, maintain it and pass it on.
12. **Restart at the next scale.** Can the resulting whole act as a component of something larger? Several water systems may form a regional network. Test whether that network has lasting responsibilities and capabilities of its own.

The repair gives us good questions about coordination. By step 11, the evidence from the repair itself runs out. **A city can restore its water supply while the question of urban individuality remains open.**

![The twelve functions compared across four proposed levels, from early chemical organization to speculative networks of societies.](figures/twelve-steps.png)

*Read each row as a proposed comparison. The first and last rows are speculative. [Open the full-size diagram](figures/twelve-steps.png) to inspect each example.*

## What would count as a new individual?

In [Ratcliff and colleagues' yeast experiment](https://doi.org/10.1073/pnas.1115323109), daughter cells stayed attached after division. The resulting clusters grew and released smaller multicellular clusters. A researcher could follow a parent cluster and its descendants through another cycle. That observation gives step 11 a much clearer meaning than a photograph of cells touching.

Try the same question with a city. A second city may borrow a street plan, a water standard or a legal code from the first. Each may come from a different place. Which city is the parent? What exactly passed to the descendant?

This is where [Szathmáry and Maynard Smith's eight major transitions](https://doi.org/10.1038/374227a0) help. [Szathmáry's later revision](https://doi.org/10.1073/pnas.1421398112) distinguishes changes in information transmission from changes in individuality. Scalexity uses the twelve functions to examine both.

The [12 × 8 comparison](data/Scalexity_12x8_01.csv) pairs each function with each historical case. Its 96 entries are a reading guide. An *anchor* points to a relevant observation or model, a *question* identifies a follow-up, and *unassessed* leaves the comparison open. The [reference key](data/case-references.csv) connects each case to its sources.

## What the main graph measures

The horizontal axis runs from older to younger. The vertical axis measures length. Both use base-10 logarithms. Each point combines a sample median with a reference age chosen for the project.

| Group | Records | Median length | Reference age |
| --- | ---: | ---: | ---: |
| Molecular | 103 | 0.1774 nm | 13.8 billion years ago |
| Cellular | 103 | 10.5 µm | 1.9 billion years ago |
| Multicellular | 117 | 0.36 m | 563 million years ago |

The ages are fixed coordinates. For example, 13.8 billion years is a reference for the model. It does not date the individual molecular bonds. Two hundred of the [323 records](data/Scalexity_Combined_323_09.csv) have no evolutionary age. The table mixes bond lengths, cell diameters, fossil maxima and estimated body lengths.

The dashed line fits **three points**. With length *L* in metres and lookback age *A* in billions of years, the fitted equation is

> log₁₀(L) = −2.4910 − 6.5866 log₁₀(A), with R² = 0.9850 in log space.

The solid line repeats the calculation after removing the three multicellular records at least a billion years old. The multicellular median rises from 36 cm to about 54 cm. The fit still looks close, with R² = 0.9822. The age coordinates stayed fixed throughout. This is a retrospective [sensitivity check](data/Fossil_check.csv).

### Does the scale jump repeat?

One early proposal was that a characteristic length grows by a factor of **100,000** at each level. Starting with a 10 µm cell gives a 1 m organism and then a 100 km region. This is how the city entered the picture.

The actual ratios in the table are about **59,200** and **34,300**. Both fall short of the proposed factor. With only two ratios and several definitions of length, the evidence for a common multiplier is weak.

The [earlier model diagram](figures/earlier-model.png) also explored dividing successive ages by three. Its round-number assumptions differ from the sample medians above. The three reference ages in the current graph give successive ratios of 7.26 and 3.37. The elapsed intervals between them are 11.9 and 1.337 billion years. Which clock we choose changes the claim we are testing.

## What Payne measured

[Payne and colleagues](https://doi.org/10.1073/pnas.0806314106) asked how large the largest organisms became over geological time. They estimated body volume using the shapes and dimensions available for each specimen. Their paper identifies two major increases in maximum size, around 1.9 billion years ago and between 600 and 450 million years ago.

![Payne's 93 biovolume observations, with the largest volume at each of 23 period midpoints highlighted.](figures/payne-2009.png)

*The diamonds mark the largest volume in each period of the [Dryad dataset](https://doi.org/10.5061/dryad.223). The horizontal axis is linear so that the modern observations can appear at zero. Each period midpoint stands for a time interval.*

Consider *Dickinsonia*. The Scalexity file records a maximum length of about 1.41 m and an assemblage age of 557 million years. Payne's row 94 describes *Dickinsonia rex* with an estimated volume of about 1.30 million mm³. Its period midpoint is 586 million years ago. A matching genus name gives us a reason to compare the records. It cannot establish that they describe the same specimen.

The [Payne extract](data/payne-2009.csv) keeps the reported volumes and logarithms side by side. Seven reported logarithms differ from the logarithm of the volume when both are rounded to two decimal places. The graph plots the volume column directly on a logarithmic axis. [Methods and source rows](METHODS.md) document the differences.

## What could change the theory?

**Test the size rule on new samples.** Choose the measurement, age window and sampling rule before looking at the results. Compare a fixed 100,000-fold jump with a model that allows each transition its own ratio. If the shared multiplier predicts new groups poorly, drop it.

**Test the twelve functions against a simpler explanation.** Give independent readers cases of enduring groups and temporary gatherings without revealing the later outcomes. Can their assessments predict which groups leave organized descendants any better than group size and duration alone? If some functions add nothing, combine or remove them.

**Test one claim about cities.** Return to the broken pipe. Suppose an AI system can retrieve a useful repair record from a hundred old reports. Compare similar incidents with and without that search tool. Measure restoration time and repeat failures. A faster repair would support a claim about collective memory. We would still need evidence for how a city reproduces.

When I lift my hand, I say *I did it*. When the water comes back, we say *we fixed it*. Who, exactly, is **we**?

---

[Methods and reproducible calculations](METHODS.md) · [Data tables](data/) · [Editable main graph](figures/Scalexity_Fossil_Check_01.svg) · [Editable Payne graph](figures/payne-2009.svg)

