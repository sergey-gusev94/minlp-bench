# Reviewer B finding on the initial packet

Initial content-manifest SHA256: `70264dd90c196b7c24bc81339aa2a6946aaeae8556ba25a02aaff3d4203fc2c1`.

Before final acceptance I found that `checks/tex-code.lua` replaced every inline code span with `nolinkurl`, including command strings containing spaces. The recorded PDF text collapsed spaces, for example showing `pandocdevelopment.md-fmarkdown...` instead of a runnable command. I sent the finding to the author and requested that spans containing spaces retain ordinary Pandoc code rendering, followed by regeneration, build, readback and a renewed hash binding.

The final filter now applies `nolinkurl` only to code without spaces. The final eight-page readback shows command spaces correctly; the final verification independently reproduces the LaTeX bytes. This finding is resolved in the final manifest `65f973c58f2fc276e0a514389bab6dd1eaa30056ea23389bfa1b49bec41fea05`. No mathematical algorithm or numerical fixture was changed for this finding. I did not accept the initial binding as a final packet.
