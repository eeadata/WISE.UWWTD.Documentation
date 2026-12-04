(art22-uwwtp)=
# UWWTP

**Rows:** one row per treatment plant. `thematicIdIdentifier` is the key and refers to {ref}`sp-uwwtp`.

The table gives the data sets of Article 22(1), points (a) and (d): the treatment in place, the
results of the monitoring of Article 21(1)(a), and the samples. The load entering a plant,
`loadEntering`, is calculated from the maximum average weekly load entering the plant during the
year, excluding unusual weather situations such as heavy rain (Article 6(5)). Loads of pollutants
take into account the data reported under Regulation (EC) No 166/2006 (E-PRTR) (Article 22(3)).

**Samples.** Annex I, Part C sets how plants are monitored:

* flow-proportional or time-based 24-hour samples, at the same point in the outlet and, where
  necessary, the inlet; time-based samples for micropollutants are 48-hour samples;
* taken at regular intervals during the year, so as to reflect dry weather flow;
* at least this number a year, by size of the plant:

:::{list-table} Minimum number of samples, Annex I, Part C, point 3
:header-rows: 1
:widths: 30 35 35

* - Size of the plant
  - Samples
  - Samples for micropollutants
* - 1 000 to 9 999 p.e.
  - One a month
  - –
* - 10 000 to 49 999 p.e.
  - Two a month
  - One a month
* - 50 000 to 149 999 p.e.
  - One a week
  - Two a month
* - 150 000 p.e. or above
  - Two a week
  - Two a month
:::

Where activity is seasonal, up to two months without samples are accepted if more samples are
taken in the months of activity, with 12 samples in the year.

**Pass or fail.** Each parameter is assessed on its own (Annex I, Part C, point 4). For the
parameters of Table 1 (BOD5, COD or TOC, total suspended solids), a maximum number of samples may
fail, set in Table 4, and a failing sample may not exceed the limit by more than 100 % (150 % for
total suspended solids). For the parameters of Table 2 (total nitrogen and total phosphorus), the
annual mean of the samples must meet the limit.

:::{attention} To be decided
* **`samplesFailed`.** The draft counts a sample as failed if it fails any parameter ("one out all
  out"), but Annex I assesses each parameter on its own, and nitrogen and phosphorus on the annual
  mean, not on failing samples. Whether to count failing samples per parameter (one field per
  parameter of Table 1), or keep one count and say which parameters it covers.
* **`samplesCollected`.** The draft counts only complete samples (organic parameters and
  nutrients). Whether a sample for organic parameters only also counts.
* **When nitrogen and phosphorus are required.** `performanceNitrogen` and `performancePhosphorus`
  depend on the `generatedLoad` of the agglomeration (10 000 p.e. or more), the nitrogen and
  phosphorus loads on the `loadEntering` of the plant (150 000 p.e. or more, or 10 000 p.e. or
  more with a discharge into a sensitive area). Whether both should follow one rule.
:::

:::{fieldtable} Article22/UWWTP
:::
