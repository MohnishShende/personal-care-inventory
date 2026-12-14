<div align="center">

# Personal Care Inventory

**A visual catalogue of everyday personal care products**

`10 products` · `4 categories` · `2026-12-14 snapshot`

[Overview](#visual-overview) · [Inventory](#product-inventory) · [Provenance](#provenance-and-integrity)

</div>

## Visual overview

![Illustrated overview of ten products in oral, hair, face and body care](assets/images/overview.png)

> [!NOTE]
> The supplied visuals are AI-rendered illustrations, not photographs of actual packaging. Small label text may be inaccurate. Purposes are proposed, not confirmed personal motivations or treatment recommendations. The source CSV records identification caveats.

## At a glance

```mermaid
flowchart TD
    I["Personal care · 10 products"] --> O["Oral · 3"]
    I --> H["Hair · 2"]
    I --> F["Face · 1"]
    I --> B["Body · 4"]
```

| Category | Products | Share |
| :-- | --: | --: |
| [Oral care](#oral-care) | 3 | 30% |
| [Hair care](#hair-care) | 2 | 20% |
| [Face care](#face-care) | 1 | 10% |
| [Body care](#body-care) | 4 | 40% |
| **Total** | **10** | **100%** |

## Product inventory

### Oral care

![Illustrated oral care products](assets/images/oral-care.png)

| Product | Proposed purpose | Identification notes |
| :-- | :-- | :-- |
| [Oral-B Braun electric toothbrush](https://www.oral-b.co.in/en-in/products/electric-toothbrushes/or/vitality-cross-action) | Powered brushing; plaque control | Exact model unconfirmed; two modes visible |
| [Colgate MaxFresh Plax Freshmint mouthwash](https://www.colgate.com/en-in/products/mouthwash/colgate-plax-freshmint) | Breath freshness; supplementary rinse | Freshmint and no alcohol visible; manufacturer page has inconsistent variant heading |
| [Colgate Total Plaque Release Natural Mint toothpaste](https://www.myntra.com/toothpaste-and-tooth-powder/colgate/colgate-total-plaque-release-natural-mint-toothpaste-with-amino-foam--zinc---80g/30618632/buy) | Plaque-focused brushing | Amino Foam & Zinc; 80 g visible; retailer corroboration |

### Hair care

![Illustrated hair care products](assets/images/hair-care.png)

| Product | Proposed purpose | Identification notes |
| :-- | :-- | :-- |
| [L’Oréal Professionnel Density Advanced shampoo](https://www.lorealprofessionnel.in/all-products/hair-care/scalp-advanced/density-advanced-shampoo) | Fuller-looking hair and cleansing | Manufacturer positioning; not evidence of regrowth |
| [L’Oréal Professionnel Keratin Alpha Sleek shampoo](https://www.lorealprofessionnel.in/all-products/hair-care/keratin-alpha-sleek/shampoo) | Smoothing and frizz control | Manufacturer product page |

### Face care

<p align="center"><img src="assets/images/face-care.png" width="340" alt="Illustrated facial cleanser"></p>

| Product | Proposed purpose | Identification notes |
| :-- | :-- | :-- |
| [Neutrogena Oil-Free Acne Wash](https://www.neutrogena.in/face/facial-cleansers-and-scrubs/oil-free-acne-wash-175ml) | Acne-oriented facial cleansing | 2% salicylic acid, 175 mL visible |

### Body care

![Illustrated body care products](assets/images/body-care.png)

| Product | Proposed purpose | Identification notes |
| :-- | :-- | :-- |
| [Kimirica The Gentleman Hair & Body Wash](https://www.kimirica.shop/products/gentleman-hair-and-body-wash-270-ml) | Multipurpose cleansing; musk and amber fragrance | 270 mL visible |
| [The Derma Co 2% Sali-Cinamide Anti-Acne Body Wash](https://thedermaco.com/products/2-sali-cinamide-anti-acne-body-wash-250-ml) | Exfoliation and acne-oriented body cleansing | 250 mL; label lists salicylic acid, niacinamide and benzoyl peroxide |
| [Flux Theory The Dreamer Hydrating Foam Body Wash](https://www.fluxtheory.in/products/hydrating-foam-body-wash) | Hydration-oriented cleansing; bergamot scent | 300 mL on photo and product heading; site metadata inconsistently says 250 mL |
| [Bloody Body Wash for Dirty People](https://blabliblulife.com/products/old-money-body-wash) | Fragranced body cleansing | Likely BLABLIBLU; slogan appears across multiple variants; exact variant unconfirmed |

## Additional overview images

<details>
<summary>Alternate overview (distinct supplied image)</summary>

![Alternate illustrated overview](assets/images/overview-alternate.png)

</details>

<details>
<summary>Duplicate attachment (retained for completeness; identical SHA-256)</summary>

![Byte-identical copy of the primary overview](assets/images/overview-duplicate.png)

</details>

## Provenance and integrity

- [Product inventory CSV](data/Product%20Inventory.csv) — unchanged source data, including reference URLs. Product links reproduce the supplied records; they have not been independently reverified for this repository.
- [Original export notes](provenance/README.txt) and [original checksum manifest](provenance/SHA256SUMS.txt) — preserved without modification.
- [Image mapping and verification report](provenance/ASSET-MAP.md) — original attachment names, repository paths and SHA-256 hashes.
- [Repository checksum manifest](SHA256SUMS.txt) — covers the packaged inventory, images, documentation and verification script (excludes itself).

Verify the package from the repository root using Python 3 (standard library only):

```sh
python3 scripts/verify.py
```

Alternatively, on macOS use `shasum -a 256 -c SHA256SUMS.txt`; on Linux use `sha256sum -c SHA256SUMS.txt`.

The inventory is a dated catalogue, not a prescribed routine, endorsement or claim of clinical efficacy. Brand names identify the listed products only. No redistribution license has been assumed.

---

<div align="center"><sub>Personal Care Inventory · Snapshot 2026-12-14 · Source-preserving visual archive</sub></div>
