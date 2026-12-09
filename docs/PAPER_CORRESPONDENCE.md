# Paper correspondence and coverage

Reference: Sepahvand et al., *Drones* 8(10), 594 (2024), DOI: [10.3390/drones8100594](https://doi.org/10.3390/drones8100594).

This is a source inventory, not a certification of equivalence between the publication and code.

| Publication component | Archive coverage | Evidence |
|---|---|---|
| §2.1–2.2: Stereo reconstruction and ORB-SLAM3 | External inputs only; incomplete | `rgbImageSubscriber.py` consumes sensor and SLAM data; neither implementation is bundled. |
| §2.3: Terrain metrics | Partial | `rgbImageSubscriber.py` contains image and point-cloud processing; discrepancies are described in `AUDIT.md`. |
| §2.4: Fuzzy landing map | Partial / inconsistent | `fuzz.py` defines a fuzzy system; the calling script has an unresolved interface mismatch. Membership definitions differ from §3. |
| §2.5: Candidate assessment | Partial | `landing.py` and `rgbImageSubscriber.py` include prototype helpers; imported modules are absent. |
| §2.6: Frame attachments | Partial | `world_to_camera_optical.py` contains transform-related code. |
| §2.7–2.9: Dynamics, visual features and IBVS controller | Not supplied | No corresponding controller or full dynamics implementation identified. |
| §3.1–3.4: Scenario results | Not reproducible from supplied files | No Gazebo worlds, launch files or original scenario logs supplied. |
| §3.5: Environmental sensitivity | Not reproducible from supplied files | No matching datasets or dedicated evaluation scripts supplied. |
| Figures 5–23: Visual results | Partial plotting support | `src/visulization/simulationFigures.py` expects external NumPy arrays, none included. |

## Evidence boundaries

The published workflow (Figure 1), control diagram (Figure 3), four scenarios (Figure 4), and evaluation metrics (Tables 2–3) describe the intended study. They do not prove that the supplied Python snapshot is the publication's final implementation. Any claim of exact reproduction would require the authors' original workspace and data, followed by independent validation.
