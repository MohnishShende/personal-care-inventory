# Asset mapping and provenance

All seven uploaded PNG files are preserved byte-for-byte under descriptive names. Six unique byte streams are present; `IMG_2690 2.PNG` duplicates `IMG_2690.PNG`. The overview uses the latter; the alternate overview has different bytes and pixels. Neither additional overview nor the duplicate adds products to the inventory.

| Original attachment | Repository file | Pixels | SHA-256 |
|---|---|---:|---|
| `IMG_2685.PNG` | `assets/images/body-care.png` | 2488 × 1020 | `5d8d02f247d8cb0021c0216831da936ca01d612479705934abc62fd358908687` |
| `IMG_2686.PNG` | `assets/images/face-care.png` | 552 × 1212 | `7f62af7d909ec9374db1aadbcb651820e60fb6a1412313bc8db947017b3e4f79` |
| `IMG_2687.PNG` | `assets/images/hair-care.png` | 796 × 1212 | `d2881c598dcabb5621a3c61f31932376293c04fc53dd0877ee0261a460f6b86a` |
| `IMG_2688.PNG` | `assets/images/oral-care.png` | 1130 × 1212 | `7977a6be55fd187317f1e132ccea0f93837260a25dc01ef1343460cf034e8813` |
| `IMG_2689.PNG` | `assets/images/overview-alternate.png` | 2508 × 2508 | `414398967f6ab2adca4d5b459ecb0f50c3af0b3cf41b905a6fd8a1d26bdb95cd` |
| `IMG_2690.PNG` | `assets/images/overview.png` | 2508 × 2508 | `7a061ff7838464de9610b1de52a3bca89143f4a4e9524bd2be1166c98464b051` |
| `IMG_2690 2.PNG` | `assets/images/overview-duplicate.png` | 2508 × 2508 | `7a061ff7838464de9610b1de52a3bca89143f4a4e9524bd2be1166c98464b051` |

## Original export manifest

The original checksum manifest names JPEG, PNG and TIFF exports that are not supplied under those original filenames. None of the attached PNGs matches the original manifest's overview PNG hash. Therefore the original image exports cannot be authenticated against that manifest. The supplied `Product Inventory.csv` and `README.txt` match exactly. The repository manifest separately authenticates the actual packaged bytes against this snapshot; hashes do not prove authorship or real-world product authenticity.
