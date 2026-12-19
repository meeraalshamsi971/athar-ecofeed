# ATHAR EcoFeed | أثر
## Tatweer Hackathon 2026 — Environment Track
### Final MVP — Judges' Guide

## 1. Live Working MVP

[Launch ATHAR EcoFeed](https://amksv46tjfqpq6yphnekfj.streamlit.app)

ATHAR EcoFeed is an interactive decision-support platform designed to help agricultural stakeholders in Al Dhafra identify, recover and redistribute agricultural residues, particularly palm fronds, through a circular economy approach.

## 2. Working Features

- **Impact Dashboard:** Calculates potential material recovery, estimated costs and economic value using adjustable assumptions.
- **Resource Map:** Visualises demonstration suppliers across Al Dhafra.
- **Smart Matching:** Matches requested materials and quantities with available suppliers based on material type, safety flags and estimated collection costs.
- **Safety Screening:** Identifies preliminary contamination and material safety concerns.
- **Impact Report:** Generates a downloadable CSV report containing environmental and economic indicators.

## 3. System Architecture

```mermaid
flowchart TD
    A[User Inputs] --> B[Python Processing]
    C[Demonstration Supplier Dataset] --> B
    B --> D[Impact Calculations]
    B --> E[Resource Mapping]
    B --> F[Smart Matching]
    B --> G[Safety Screening]
    D --> H[Interactive Dashboard]
    E --> H
    F --> H
    G --> H
    D --> I[Downloadable CSV Report]
    F --> J[Collection Plan]
```

## 4. Technical Implementation

The application is built using Python and Streamlit, with interactive charts and geographic visualisation.

The matching algorithm filters suppliers by material type and safety status, estimates collection costs using handling costs and straight-line distances, and allocates available quantities against requested demand.

Flagged materials are excluded from matching.

### Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Main application: `app.py`

Dependencies: `requirements.txt`

## 5. Innovation and Novelty

ATHAR EcoFeed combines agricultural residue mapping, cost-based resource matching, preliminary safety screening and environmental impact assessment within one interactive platform tailored to Al Dhafra.

Rather than simply listing agricultural waste, the platform helps users explore potential recovery opportunities and generate actionable collection plans for further professional assessment.

## 6. Demonstration Results

Under the default simulated scenario:

| Indicator | Result |
|---|---:|
| Monthly agricultural residues | 5,000 kg |
| Assumed recovery rate | 60% |
| Potential monthly recovery | 3,000 kg |
| Potential annual recovery | 36 tonnes |
| Estimated monthly resource value | AED 2,400 |
| Estimated monthly total cost | AED 1,050 |
| Estimated monthly net value | AED 1,350 |

These results are scenario estimates, not verified field outcomes.

## 7. Functional Testing

| Test | Observed Result |
|---|---|
| Dashboard calculation | Displays recovery and economic estimates |
| Resource map | Displays demonstration locations in Al Dhafra |
| Matching request: 2,000 kg | 2,000 kg matched |
| Matching request: 5,000 kg | 4,000 kg matched; 1,000 kg unmet |
| Safety screening with no concerns selected | Pending professional assessment |
| Visible mould selected | Material flagged for specialist assessment |
| Impact report | Report table and CSV download option displayed |
| Mobile accessibility | Application opened on a mobile device |

## 8. Preliminary User Feedback

Initial feedback was collected through direct messages.

A reviewer who accessed the application described the interface as clear and identified Smart Matching as a particularly useful feature.

Suggested improvements included:

- Arabic language support.
- Improved mobile typography and layout.
- Clearer accessibility for agricultural stakeholders.

An additional reviewer provided concept-level feedback before successfully accessing the application could be confirmed.

This feedback is preliminary and does not constitute formal agricultural validation or a confirmed institutional partnership.

## 9. What Is Real and What Is Simulated

### Working Components

- Deployed interactive web application.
- Dynamic calculations.
- Resource mapping.
- Rule-based resource matching.
- Preliminary safety screening.
- Report generation interface.

### Simulated Components

- Supplier identities and available quantities.
- Handling costs and transport assumptions.
- Recovery rates and resource values.
- Approximate town-level coordinates.

No commercial transactions, verified farm-level deployments or confirmed institutional partnerships are claimed.

## 10. Safety and Limitations

ATHAR EcoFeed does not certify agricultural residues as suitable for animal consumption.

Veterinary, laboratory and nutritional assessments are required before any material is approved for animal feeding.

Distances are geographic approximations rather than verified road distances.

## 11. Future Development

- Arabic and English language support.
- Improved mobile accessibility.
- Verified agricultural supplier onboarding.
- Field validation with agricultural stakeholders.
- Integration with professional material assessment processes.

## 12. Team

ATHAR | أثر

Tatweer Hackathon 2026 — Edition 2

Environment Track

Al Dhafra, United Arab Emirates
## 13. Supporting Evidence

Screenshots of the working MVP and preliminary user feedback are available in the repository.

[View supporting evidence](https://github.com/meeraalshamsi971/athar-ecofeed/tree/main)

The screenshots document prototype functionality and preliminary feedback, not verified field outcomes or formal partnerships.
