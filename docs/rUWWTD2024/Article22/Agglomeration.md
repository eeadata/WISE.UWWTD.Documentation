(art22-agglomeration)=
# Agglomeration

**Rows:** one row per agglomeration. `thematicIdIdentifier` is the key and refers to {ref}`sp-agglomeration`.

An agglomeration is an area where the population, expressed in population equivalent (p.e.), with
or without economic activities, is concentrated enough for its urban wastewater to be collected and
conducted to one or more treatment plants or final discharge points (Article 2). The table gives
the data sets of Article 22(1), points (b) and (c): how much of the load of each agglomeration is
collected, addressed through individual systems, or neither.

The load of an agglomeration, `generatedLoad`, is calculated from the maximum average weekly load
generated in the agglomeration during the year, excluding unusual weather situations such as heavy
rain (Article 3(3)). `loadCollected`, `loadIndividualSystems` and `loadNotCollected` share it out,
and add up to 100 %. `loadIndividualSystems` is reported only for agglomerations above 2 000 p.e.,
the scope of Article 22(1)(c).

:::{attention} To be decided
* **Which agglomerations.** Articles 3 and 4 apply from 1 000 p.e., and Article 18(2) can extend
  Article 3 to agglomerations below 1 000 p.e. Which agglomerations have a row.
* **Individual systems in agglomerations of 2 000 p.e. or less.** `loadIndividualSystems` is not
  reported for them. Whether their load addressed through individual systems is counted in
  `loadNotCollected`, so that the shares still add up to 100 %, or the shares add up to less.
* **`combinedSystemShare`.** A share of what: the length of the sewers, the area served, or the load
  collected.
* **`individualSystemsRegistry`.** It is Optional. Whether it becomes Required where
  `loadIndividualSystems` is more than 0 and the agglomeration is of 1 000 p.e. and above, as
  Article 4(3) requires a registry there.
:::

:::{fieldtable} Article22/Agglomeration
:::
