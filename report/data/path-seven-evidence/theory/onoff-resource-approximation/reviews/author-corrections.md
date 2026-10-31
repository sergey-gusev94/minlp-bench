# Pre-seal corrections

The initial whole-packet manifest was `70264dd90c196b7c24bc81339aa2a6946aaeae8556ba25a02aaff3d4203fc2c1`, preserved in initial-content-manifest.json. Neither reviewer accepted that binding as final.

The author added the previously omitted related measured-topic antecedents grid-counts and finite-fibers and a brief scope distinction. The original source acquisition receipt of 49 captures remains unchanged; source-addendum.json records the two later captures and the final source manifest holds 51. The reproducible acquisition script now includes them.

Reviewer B independently found that the TeX code-span filter lost spaces in displayed commands. The author had just corrected this while improving PDF layout: only spans without spaces use nolinkurl; command spans use ordinary pandoc texttt. The full fragment was regenerated, the PDF rebuilt and its text read back. The PDF now has eight pages and README was corrected. The standalone wrapper uses sloppy line-breaking to keep long code paths inside margins. These presentation/source-comparison changes require both reviewers to bind the renewed final manifest and read the added material. No theorem, algorithm or numerical fixture changed.
