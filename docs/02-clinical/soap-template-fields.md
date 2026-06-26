# Veterinary SOAP Note Fields (Standard Template)

Based on industry research for veterinary clinical documentation, the standard SOAP note consists of the following fields. This structure will be used by DocSay to format the generated exports (Word/PDF).

## Patient Identification
*   **Animal Identifier:** Name or ID (entered manually by the Vet in DocSay)
*   *Note: Other demographic data (Species, Breed, Age, Sex, Weight) can be inferred by the AI from the audio or explicitly dictated.*

## 1. Subjective (S)
*What the owner reports; the patient's history and current status from the owner's perspective.*
*   **Chief Complaint:** Primary reason for the visit.
*   **History:** Duration and progression of the problem, relevant past medical history, vaccination status.
*   **Client Observations:** Appetite, water consumption, behavior changes, activity level, urination/defecation.
*   **Environment / Diet:** Indoor/outdoor, recent travel, diet changes.
*   **Current Medications:** Treatments already attempted at home.

## 2. Objective (O)
*Measurable data and clinical findings by the veterinarian.*
*   **Vitals:** Temperature, Heart Rate (HR), Respiratory Rate (RR), Weight, Body Condition Score (BCS).
*   **General Appearance:** Mentation, gait, posture.
*   **Physical Exam (System-by-System):** 
    *   EENT (Eyes, Ears, Nose, Throat)
    *   Cardiovascular & Respiratory
    *   Abdominal / Gastrointestinal
    *   Urogenital
    *   Musculoskeletal
    *   Integumentary (Skin/Coat)
    *   Neurological
    *   Lymph Nodes
*   **Diagnostics:** Immediate in-clinic test results (e.g., bloodwork, cytology, imaging).

## 3. Assessment (A)
*The veterinarian's clinical interpretation.*
*   **Problem List:** Summary of identified issues.
*   **Diagnosis / Differentials:** Primary diagnosis or a list of potential rule-outs (DDx).
*   **Prognosis:** Excellent, Good, Fair, Guarded, or Poor.

## 4. Plan (P)
*Next steps, treatments, and client instructions.*
*   **Treatment Administered:** Medications or procedures done in-clinic today.
*   **Prescriptions:** Medications to go home (Drug name, dose, route, frequency, duration). *(Note: DocSay AI will explicitly flag these in red if ambiguous).*
*   **Diagnostic Plan:** Pending or recommended tests.
*   **Client Communication:** Discussions regarding prognosis, costs, and consent.
*   **Follow-up:** Home monitoring instructions and when to return for a recheck.
