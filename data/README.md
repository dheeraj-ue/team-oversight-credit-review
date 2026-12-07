# Source data

Download the original archives from UCI and place them in this directory, or
extract them into subdirectories. The notebook discovers both formats recursively.
Raw downloads are ignored by Git and are not covered by the project's MIT license.

| Dataset | Creator | DOI | License |
| --- | --- | --- | --- |
| Default of Credit Card Clients | I-Cheng Yeh (2009) | https://doi.org/10.24432/C55S3H | CC BY 4.0 |
| Statlog (German Credit Data) | Hans Hofmann (1994) | https://doi.org/10.24432/C5NC77 | CC BY 4.0 |

Sources: [Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)
and [Statlog German Credit](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data).
License: https://creativecommons.org/licenses/by/4.0/.

Expected extracted inputs are `default of credit card clients.xls` and `german.data`.
The study renames columns, encodes targets, defines audit groups, and produces
aggregate analyses; these transformations are described in the notebook. Source
hashes are recorded in `Extra_Table_input_provenance.csv`. Original German coding
documentation has known issues; see the notebook discussion and
[South German Credit documentation](https://archive.ics.uci.edu/dataset/573/south+german+credit).
