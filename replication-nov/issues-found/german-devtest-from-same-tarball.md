# German devtest was not in the extracted earlier FLORES tree

`data/flores200_dataset` is a symlink to the earlier October experiment tree. That tree
has all 204 FLORES-200 `dev` files, including `deu_Latn.dev`, but `devtest`
was only extracted for English plus the Indic languages used in the October run.

German `devtest` was taken from the same `data/flores200.tar.gz` already on
disk (downloaded earlier from
https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz). The extracted
`deu_Latn.dev` matches the tarball byte-for-byte. Files and sha256 live in
`data/flores_deu/`. The slice is the same as every other language here:
`dev` + `devtest[200:]`, n=1,809. German is a post-hoc high-resource
Latin-script control; it was not part of the pre-registered H1–H3 rules.
