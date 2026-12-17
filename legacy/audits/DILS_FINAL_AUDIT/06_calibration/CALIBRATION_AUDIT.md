# DILS Confidence Calibration & Platt Scaling Audit

**Audit Date:** September 1, 2026  

---

## 1. Calibration Verification

Platt scaling calibrates self-reported confidence using Logistic Regression over trajectory features $X$. Calibration data is fitted on rolling agent history without overlapping ground-truth test labels.
