(art22-dischargepoint)=
# DischargePoint

**Rows:** one row per discharge point. `thematicIdIdentifier` is the key and refers to {ref}`sp-dischargepoint`.

The table says where the treated wastewater goes: the type of receiving water, and the areas it is
discharged into. From the data sets due by 31 December 2030, it links each discharge point to the
areas sensitive to eutrophication (Article 22(1)(i)) and the areas at risk from micropollutants
(Article 22(1)(j)) identified by the Member State.

:::{attention} To be decided
* **`lessSensitiveAreaCode`.** It is Required for every discharge point, but applies only to
  discharges into less sensitive areas (Article 6(2)) or subject to less stringent treatment
  (Article 6(4)). Whether it becomes Conditional, and whether Article 6(4), which covers high
  mountain regions, deep marine waters and cold climates rather than less sensitive areas, belongs
  in the same field.
* **`irrigation`.** It is Conditional, with no condition. Whether it is required where treated
  wastewater is reused for agricultural irrigation under the derogation of Article 15(1), which
  Article 22(1)(l) reports from 2030.
* **`waterBodyCode` and `sensitiveAreaCode`.** Both are marked as ideas to be confirmed.
  `sensitiveAreaCode` overlaps with `nutrientSensitiveAreaCode`: whether to keep, merge or drop
  them.
:::

:::{fieldtable} Article22/DischargePoint
:::
