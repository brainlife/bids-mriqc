# MRIQC (BIDS App) 26.1.1

Image quality metrics and visual reports for T1w, T2w and BOLD MRI, run as the MRIQC BIDS App.

This brainlife.io App runs the [MRIQC BIDS App](https://github.com/nipreps/mriqc)
(container `nipreps/mriqc:26.1.1`) unchanged, at participant level. It was
generated from the brainlife.io BIDS App template; all credit for the analysis goes to the
MRIQC authors. Documentation: https://mriqc.readthedocs.io

## How it runs on brainlife.io

1. The inputs are staged as a BIDS dataset (`bl2bids`).
2. The BIDS App writes its derivatives into the project's file system at
   `derivatives/mriqc-26.1.1/`, complete and BIDS-compliant.
3. Outputs that match brainlife datatypes become data objects pointing into that folder:
- `MRIQC report ({suffix})` (datatype `5e56dc330f7fa604cc3cc291`)
4. Everything else stays in the project's file system, where it can be browsed and mapped to a
   datatype later.

A subject that already has results from this App version in the project is not run again.

## Citation

Esteban O, Birman D, Schaer M, Koyejo OO, Poldrack RA, Gorgolewski KJ (2017). MRIQC: Advancing the automatic prediction of image quality in MRI from unseen sites. PLoS ONE 12(9):e0184661. doi:10.1371/journal.pone.0184661
