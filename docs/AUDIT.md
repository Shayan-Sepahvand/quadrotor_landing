# Initial repository audit

## Status

Static inspection only. No original source was imported or executed. All six scripts parse as Python syntax. The archive is an incomplete research snapshot; no end-to-end numerical or ROS/Gazebo tests were performed. The audit does not recommend or validate real-flight operation.

## Findings

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| A01 | Blocking | Unresolved local imports | `rgbImageSubscriber.py:12–13` imports `rev_index` and `bestORBFinder`; neither module is bundled. |
| A02 | Blocking | Fuzzy interface mismatch | `rgbImageSubscriber.py:11` imports `Mamdani1` at module level, but `fuzz.py` defines it as an instance attribute. |
| A03 | Blocking | Missing fuzzy dependency | `UPAFuzzySystems` is imported but neither supplied nor version-pinned. |
| A04 | Blocking | Incomplete simulation and controller archive | No Gazebo worlds, ROS package manifest, launch configuration or IBVS controller source. |
| A05 | High | Fuzzy membership functions differ from publication | §3 describes three input membership functions and seven output functions with triangular shapes. `fuzz.py:9–34` uses two trapezoidal memberships per input and eight output memberships, including trapezoids. |
| A06 | High | Active flatness implementation differs from Algorithm 2 | `rgbImageSubscriber.py:97–102` has the Canny operation commented out and uses binary thresholding before distance transformation. |
| A07 | High | Cluster helper contains a fixed cluster label | `landing.py:32–35` computes a cluster label but subsequently selects a literal label. This warrants review against the original study; the helper is not the imported `bestORBFinder` module. |
| A08 | High | Calibration values differ from Table 1 | The principal point values in the main script differ from those reported in the publication. Image dimensions or a different calibration may explain the difference; equivalence is unverified. |
| A09 | Medium | Interactive blocking in callback code | `rgbImageSubscriber.py:296,502` contains blocking OpenCV GUI calls; timing is therefore not independently established. |
| A10 | Medium | Plot data unavailable | `simulationFigures.py:11–15` expects external arrays under a workspace-specific path; none are provided. |
| A11 | Medium | Dependency and provenance information incomplete | Third-party helper origins and applicable licenses are not separately documented in the original snapshot. |
| A12 | Medium | Lack of numerical tests | No original test suite or baseline outputs are bundled. Syntax validation cannot establish scientific correctness. |

## Author review before any scientific change

- Confirm whether the supplied scripts are the published revision or an earlier development snapshot.
- Locate the original missing modules, simulation assets, controller and recorded evaluation outputs.
- Establish the provenance and redistribution rights for external code and datasets.
- Record the intended calibration and fuzzy-system revision without silently reconciling differences.

No issue above has been silently fixed. The original implementation and MIT license are retained as supplied. No real-world deployment claims are made.
