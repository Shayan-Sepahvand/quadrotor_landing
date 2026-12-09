# Fuzzy Image-Based UAV Landing

**Research code archive | RGB-D perception · visual SLAM · image-based visual servoing**

[![Paper DOI](https://img.shields.io/badge/DOI-10.3390%2Fdrones8100594-blue)](https://doi.org/10.3390/drones8100594)
[![License file](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)
![Validation](https://img.shields.io/badge/validation-static%20checks%20only-orange)

Research companion to *A Novel Fuzzy Image-Based UAV Landing Using RGBD Data and Visual SLAM*, published in **Drones**, 2024, 8(10), 594.

**Shayan Sepahvand, Niloufar Amiri, Houman Masnavi, Iraj Mantegh, and Farrokh Janabi-Sharifi**

[Published article](https://doi.org/10.3390/drones8100594) · [Source inventory](docs/SOURCE_INVENTORY.md) · [Paper correspondence](docs/PAPER_CORRESPONDENCE.md) · [Audit](docs/AUDIT.md)

## Overview

The article investigates perception-guided landing in unfamiliar environments through a combination of RGB-D terrain assessment, fuzzy inference, sparse visual SLAM, and image-moment-based visual servoing. Its evaluation uses simulated indoor and outdoor environments. This archive includes a subset of the perception-related Python research scripts and an offline plotting script; it is **not a complete executable reproduction package**.

## Research framework

```mermaid
flowchart LR
    A[RGB-D perception] --> B[Terrain characterization]
    B --> C[Fuzzy assessment]
    D[Visual SLAM] --> E[Candidate assessment]
    C --> E
    E --> F[Image-based landing study]
    classDef missing stroke-dasharray: 5 5
    class F missing
```

Conceptual summary of the article (Figure 1). The dashed final block represents a subsystem whose controller implementation is not present in the supplied archive.

## Published evaluation

| Study | Environment | Article reference |
|---|---|---|
| Scenario 1 | Parking lot | §3.1 |
| Scenario 2 | Parking lot, different initial condition | §3.2 |
| Scenario 3 | Playground | §3.3 |
| Scenario 4 | Office | §3.4 |
| Sensitivity study | Ground materials and illumination | §3.5 |

| Reported metric | Value |
|---|---:|
| Mean zone-detection time | 1,367.43 ms |
| IBVS stabilization time | 7.81 s |
| Landing success in the reported simulated scenarios | 100% |
| Mean difference between detected positions of the two methods | 1.249 m |

Source: article, Table 2 and §3.1. These are published simulation results, **not** results independently reproduced by this repository audit. They do not establish real-world safety.

## Repository layout

```
quadrotor_landing/
├── src/                         # Original research scripts (unchanged)
│   └── visulization/            # Original spelling retained for compatibility
├── docs/                        # Source inventory, paper correspondence, audit
├── checks/                      # Static source-integrity and syntax check
├── .github/workflows/           # Static validation only
├── CITATION.cff                 # Publication metadata
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Validation and scope

The six original Python scripts are preserved byte for byte. A standard-library-only check parses their syntax without importing or executing them, and compares them with the archived SHA-256 hashes:

```bash
python3 checks/check_archive.py
```

This does not test ROS integration, numerical correctness, flight behavior, or paper-result reproducibility. Missing components and paper/code discrepancies are recorded in [the audit](docs/AUDIT.md). The archive is provided for research reference and simulated-study review, not for operating real aircraft.

## Citation

```bibtex
@article{sepahvand2024fuzzy,
  author  = {Sepahvand, Shayan and Amiri, Niloufar and Masnavi, Houman and Mantegh, Iraj and Janabi-Sharifi, Farrokh},
  title   = {A Novel Fuzzy Image-Based UAV Landing Using RGBD Data and Visual SLAM},
  journal = {Drones},
  year    = {2024},
  volume  = {8},
  number  = {10},
  pages   = {594},
  doi     = {10.3390/drones8100594}
}
```

## License and acknowledgments

The supplied MIT license is retained unchanged. Third-party components and their redistribution terms require separate confirmation. The publication acknowledges support from the National Research Council Canada (AI4L-128-1) and NSERC (2023-05542). The article is available from its publisher via the DOI above.
