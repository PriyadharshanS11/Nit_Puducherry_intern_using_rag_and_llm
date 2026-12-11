"""
Benchmark Dataset: 200 Questions across 27 Oncology Categories + 20 Cross-Category Boundaries.
Grounding: Authoritative NCCN, FIGO, ASCO, SGO, and ACOG oncology practice guidelines.

Structure:
- 180 Core Category questions across 27 categories (balanced ES, HS, EM, HM)
- 20 Blended Cross-Category Boundary questions explicitly pairing 2 categories (n=2, 50% each)
"""

from typing import List, Dict, Any

BENCHMARK_200_QUESTIONS: List[Dict[str, Any]] = [
  {
    "id": "Q001",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) Cervical Cancer (Symptoms)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 1.0,
        "role": "Primary Symptoms guidance for FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of symptoms protocol in Cervical Cancer."
  },
  {
    "id": "Q002",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under symptoms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0030",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Symptoms in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit symptoms criteria."
  },
  {
    "id": "Q003",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct symptoms approaches between FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) vs FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0042",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Symptoms)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0048",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Symptoms)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within symptoms (n=2, 50% each)."
  },
  {
    "id": "Q004",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm), FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) regarding symptoms in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0060",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Symptoms)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0066",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0072",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in symptoms (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q005",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Symptoms)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0078",
        "weight": 1.0,
        "role": "Primary Symptoms guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of symptoms protocol in Cervical Cancer."
  },
  {
    "id": "Q006",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under symptoms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0102",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Symptoms in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit symptoms criteria."
  },
  {
    "id": "Q007",
    "category": "Symptoms",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct symptoms approaches between FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P06-C0114",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Symptoms)"
      },
      {
        "chunk_id": "GYN-CERV_01-P06-C0120",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Symptoms)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within symptoms (n=2, 50% each)."
  },
  {
    "id": "Q008",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Prevention)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Prevention guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of prevention protocol in Cervical Cancer."
  },
  {
    "id": "Q009",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under prevention, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prevention in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prevention criteria."
  },
  {
    "id": "Q010",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prevention approaches between FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) vs FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0025",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Prevention)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0029",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Prevention)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prevention (n=2, 50% each)."
  },
  {
    "id": "Q011",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIA (Lower Third Vagina Involvement), FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding prevention in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0037",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIA (Lower Third Vagina Involvement) (Prevention)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0041",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0045",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in prevention (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q012",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer (Prevention)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0049",
        "weight": 1.0,
        "role": "Primary Prevention guidance for FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of prevention protocol in Cervical Cancer."
  },
  {
    "id": "Q013",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under prevention, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIA (Lower Third Vagina Involvement) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0065",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prevention in FIGO Stage IIIA (Lower Third Vagina Involvement) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prevention criteria."
  },
  {
    "id": "Q014",
    "category": "Prevention",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prevention approaches between FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0073",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Prevention)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0077",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Prevention)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prevention (n=2, 50% each)."
  },
  {
    "id": "Q015",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Diagnosis)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Diagnosis guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of diagnosis protocol in Cervical Cancer."
  },
  {
    "id": "Q016",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under diagnosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0025",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Diagnosis in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit diagnosis criteria."
  },
  {
    "id": "Q017",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct diagnosis approaches between FIGO Stage IIIA (Lower Third Vagina Involvement) and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement) vs FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0037",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIA (Lower Third Vagina Involvement) (Diagnosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0043",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Diagnosis)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within diagnosis (n=2, 50% each)."
  },
  {
    "id": "Q018",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum), FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), and FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) regarding diagnosis in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0055",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Diagnosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0061",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0067",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in diagnosis (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q019",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer (Diagnosis)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0073",
        "weight": 1.0,
        "role": "Primary Diagnosis guidance for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of diagnosis protocol in Cervical Cancer."
  },
  {
    "id": "Q020",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under diagnosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0097",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Diagnosis in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit diagnosis criteria."
  },
  {
    "id": "Q021",
    "category": "Diagnosis",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct diagnosis approaches between FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) vs FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0109",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Diagnosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P06-C0115",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Diagnosis)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within diagnosis (n=2, 50% each)."
  },
  {
    "id": "Q022",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Staging)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Staging guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of staging protocol in Cervical Cancer."
  },
  {
    "id": "Q023",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under staging, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Staging in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit staging criteria."
  },
  {
    "id": "Q024",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct staging approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Staging)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within staging (n=2, 50% each)."
  },
  {
    "id": "Q025",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding staging in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Staging)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in staging (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q026",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Staging)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Staging guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of staging protocol in Cervical Cancer."
  },
  {
    "id": "Q027",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under staging, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Staging in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit staging criteria."
  },
  {
    "id": "Q028",
    "category": "Staging",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct staging approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Staging)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0020",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within staging (n=2, 50% each)."
  },
  {
    "id": "Q029",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Treatment)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Treatment guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of treatment protocol in Cervical Cancer."
  },
  {
    "id": "Q030",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under treatment, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Treatment in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit treatment criteria."
  },
  {
    "id": "Q031",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct treatment approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Treatment)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Treatment)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within treatment (n=2, 50% each)."
  },
  {
    "id": "Q032",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding treatment in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Treatment)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in treatment (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q033",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Treatment)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Treatment guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of treatment protocol in Cervical Cancer."
  },
  {
    "id": "Q034",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under treatment, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Treatment in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit treatment criteria."
  },
  {
    "id": "Q035",
    "category": "Treatment",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct treatment approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Treatment)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0020",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Treatment)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within treatment (n=2, 50% each)."
  },
  {
    "id": "Q036",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Medications)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Medications guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of medications protocol in Cervical Cancer."
  },
  {
    "id": "Q037",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under medications, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Medications in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit medications criteria."
  },
  {
    "id": "Q038",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct medications approaches between FIGO Stage IIB (Parametrial Extension without Pelvic Wall) and FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall) vs FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Medications)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Medications)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within medications (n=2, 50% each)."
  },
  {
    "id": "Q039",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum), FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis), and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) regarding medications in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Medications)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0015",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in medications (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q040",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer (Medications)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0016",
        "weight": 1.0,
        "role": "Primary Medications guidance for FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of medications protocol in Cervical Cancer."
  },
  {
    "id": "Q041",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under medications, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0022",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Medications in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit medications criteria."
  },
  {
    "id": "Q042",
    "category": "Medications",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct medications approaches between FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) vs FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0025",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Medications)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0026",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Medications)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within medications (n=2, 50% each)."
  },
  {
    "id": "Q043",
    "category": "Management",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Management)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Management guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of management protocol in Cervical Cancer."
  },
  {
    "id": "Q044",
    "category": "Management",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under management, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Management in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit management criteria."
  },
  {
    "id": "Q045",
    "category": "Management",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct management approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Management)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Management)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within management (n=2, 50% each)."
  },
  {
    "id": "Q046",
    "category": "Management",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding management in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Management)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in management (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q047",
    "category": "Management",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Management)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Management guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of management protocol in Cervical Cancer."
  },
  {
    "id": "Q048",
    "category": "Management",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under management, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Management in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit management criteria."
  },
  {
    "id": "Q049",
    "category": "Management",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct management approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Management)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0020",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Management)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within management (n=2, 50% each)."
  },
  {
    "id": "Q050",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Mirvetuximab Soravtansine in FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) Ovarian Cancer (Genetics)?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Genetics guidance for FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of genetics protocol in Ovarian Cancer."
  },
  {
    "id": "Q051",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Mirvetuximab Soravtansine under genetics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P02-C0027",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Genetics in FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit genetics criteria."
  },
  {
    "id": "Q052",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct genetics approaches between FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) and FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) in Ovarian Cancer, highlighting key management differences.",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) vs FIGO Stage IIA (Extension to Uterus or Fallopian Tubes)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P02-C0039",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) (Genetics)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P03-C0045",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) (Genetics)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within genetics (n=2, 50% each)."
  },
  {
    "id": "Q053",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IC3 (Malignant Cells in Ascites or Peritoneal Washings), FIGO Stage IIIC (Macroscopic Peritoneal Metastases > 2 cm or Capsular Liver/Spleen), and FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) regarding genetics in Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P03-C0057",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IC3 (Malignant Cells in Ascites or Peritoneal Washings) (Genetics)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P03-C0063",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC (Macroscopic Peritoneal Metastases > 2 cm or Capsular Liver/Spleen) (Primary Debulking Surgery (PDS))"
      },
      {
        "chunk_id": "GYN-OVAR_01-P04-C0069",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in genetics (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q054",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Mirvetuximab Soravtansine in FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm) Ovarian Cancer (Genetics)?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P04-C0075",
        "weight": 1.0,
        "role": "Primary Genetics guidance for FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm) (Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of genetics protocol in Ovarian Cancer."
  },
  {
    "id": "Q055",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Mirvetuximab Soravtansine under genetics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only) Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P05-C0099",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Genetics in FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit genetics criteria."
  },
  {
    "id": "Q056",
    "category": "Genetics",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct genetics approaches between FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues) and FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) in Ovarian Cancer, highlighting key management differences.",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues) vs FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P06-C0111",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues) (Genetics)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P06-C0117",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) (Genetics)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within genetics (n=2, 50% each)."
  },
  {
    "id": "Q057",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Paclitaxel Premedication Regimen in ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) Multidisciplinary Gynecologic Oncology (Recovery)?",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P01-C0002",
        "weight": 1.0,
        "role": "Primary Recovery guidance for ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) (Palliative & Supportive Oncology Care)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of recovery protocol in Multidisciplinary Gynecologic Oncology."
  },
  {
    "id": "Q058",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Paclitaxel Premedication Regimen under recovery, what clinical thresholds and dosing adjustments are mandated in Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) Multidisciplinary Gynecologic Oncology?",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P01-C0010",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recovery in Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) (Calvert Dosing Formula and Platinum Pharmacokinetics: Palliative & Supportive Oncology Care)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recovery criteria."
  },
  {
    "id": "Q059",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct recovery approaches between ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) and ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) in Multidisciplinary Gynecologic Oncology, highlighting key management differences.",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) vs ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen",
      "Carboplatin (Calvert Formula)"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P01-C0014",
        "weight": 0.5,
        "role": "Stage 1 baseline: ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) (Recovery)"
      },
      {
        "chunk_id": "GYN-CROSS_01-P01-C0015",
        "weight": 0.5,
        "role": "Stage 2 comparative: ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) (Recovery)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within recovery (n=2, 50% each)."
  },
  {
    "id": "Q060",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols), Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium), and ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) regarding recovery in Multidisciplinary Gynecologic Oncology?",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen",
      "Carboplatin (Calvert Formula)"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P01-C0021",
        "weight": 0.34,
        "role": "Initial protocol phase: ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) (Recovery)"
      },
      {
        "chunk_id": "GYN-CROSS_01-P01-C0022",
        "weight": 0.33,
        "role": "Intermediate intervention: Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) (Palliative & Supportive Oncology Care)"
      },
      {
        "chunk_id": "GYN-CROSS_01-P02-C0024",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) (Palliative Management of Malignant Bowel Obstruction and Ascites: Precision Pharmacogenomics & Biomarker Testing)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in recovery (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q061",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Paclitaxel Premedication Regimen in ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) Multidisciplinary Gynecologic Oncology (Recovery)?",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P02-C0026",
        "weight": 1.0,
        "role": "Primary Recovery guidance for ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) (Palliative & Supportive Oncology Care)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of recovery protocol in Multidisciplinary Gynecologic Oncology."
  },
  {
    "id": "Q062",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Paclitaxel Premedication Regimen under recovery, what clinical thresholds and dosing adjustments are mandated in Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) Multidisciplinary Gynecologic Oncology?",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P02-C0034",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recovery in Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) (Calvert Dosing Formula and Platinum Pharmacokinetics: Palliative & Supportive Oncology Care)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recovery criteria."
  },
  {
    "id": "Q063",
    "category": "Recovery",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct recovery approaches between ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) and ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) in Multidisciplinary Gynecologic Oncology, highlighting key management differences.",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) vs ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen",
      "Carboplatin (Calvert Formula)"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P02-C0038",
        "weight": 0.5,
        "role": "Stage 1 baseline: ECOG Performance Status 0-1 (Fit for Multimodal Chemo-Radiotherapy / Cytoreduction) (Recovery)"
      },
      {
        "chunk_id": "GYN-CROSS_01-P02-C0039",
        "weight": 0.5,
        "role": "Stage 2 comparative: ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) (Recovery)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within recovery (n=2, 50% each)."
  },
  {
    "id": "Q064",
    "category": "Support",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) Cervical Cancer (Support)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 1.0,
        "role": "Primary Support guidance for FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of support protocol in Cervical Cancer."
  },
  {
    "id": "Q065",
    "category": "Support",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under support, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0030",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Support in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit support criteria."
  },
  {
    "id": "Q066",
    "category": "Support",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct support approaches between FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) vs FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0042",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Support)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0048",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Support)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within support (n=2, 50% each)."
  },
  {
    "id": "Q067",
    "category": "Support",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm), FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) regarding support in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0060",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Support)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0066",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0072",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in support (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q068",
    "category": "Support",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Support)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0078",
        "weight": 1.0,
        "role": "Primary Support guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of support protocol in Cervical Cancer."
  },
  {
    "id": "Q069",
    "category": "Support",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under support, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0102",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Support in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit support criteria."
  },
  {
    "id": "Q070",
    "category": "Support",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct support approaches between FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P06-C0114",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Support)"
      },
      {
        "chunk_id": "GYN-CERV_01-P06-C0120",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Support)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within support (n=2, 50% each)."
  },
  {
    "id": "Q071",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer (Epidemiology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0004",
        "weight": 1.0,
        "role": "Primary Epidemiology guidance for FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of epidemiology protocol in Cervical Cancer."
  },
  {
    "id": "Q072",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under epidemiology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0020",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Epidemiology in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit epidemiology criteria."
  },
  {
    "id": "Q073",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct epidemiology approaches between FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) and FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) vs FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0028",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Epidemiology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0032",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Epidemiology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within epidemiology (n=2, 50% each)."
  },
  {
    "id": "Q074",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) regarding epidemiology in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0040",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Epidemiology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0044",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0048",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in epidemiology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q075",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) Cervical Cancer (Epidemiology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0052",
        "weight": 1.0,
        "role": "Primary Epidemiology guidance for FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of epidemiology protocol in Cervical Cancer."
  },
  {
    "id": "Q076",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under epidemiology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0068",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Epidemiology in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit epidemiology criteria."
  },
  {
    "id": "Q077",
    "category": "Epidemiology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct epidemiology approaches between FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) and FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) vs FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0076",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Epidemiology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0080",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Epidemiology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within epidemiology (n=2, 50% each)."
  },
  {
    "id": "Q078",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Pathology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Pathology guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of pathology protocol in Cervical Cancer."
  },
  {
    "id": "Q079",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under pathology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0029",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Pathology in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit pathology criteria."
  },
  {
    "id": "Q080",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct pathology approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0043",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Pathology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0044",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Pathology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within pathology (n=2, 50% each)."
  },
  {
    "id": "Q081",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) regarding pathology in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0058",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Pathology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0071",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0072",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in pathology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q082",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Pathology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0085",
        "weight": 1.0,
        "role": "Primary Pathology guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of pathology protocol in Cervical Cancer."
  },
  {
    "id": "Q083",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under pathology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P06-C0113",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Pathology in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit pathology criteria."
  },
  {
    "id": "Q084",
    "category": "Pathology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct pathology approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P06-C0127",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Pathology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P06-C0128",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Pathology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within pathology (n=2, 50% each)."
  },
  {
    "id": "Q085",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) Uterine (Endometrial) Cancer (Classification)?",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Classification guidance for FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of classification protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q086",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab + Lenvatinib under classification, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IIA (Cervical Stromal Invasion without Parametrial Extension) Uterine (Endometrial) Cancer?",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IIA (Cervical Stromal Invasion without Parametrial Extension)",
    "expected_drugs": [
      "Pembrolizumab",
      "Lenvatinib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Classification in FIGO 2023 Stage IIA (Cervical Stromal Invasion without Parametrial Extension) (Clinical Management of Uterine Sarcomas and Leiomyosarcoma: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit classification criteria."
  },
  {
    "id": "Q087",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct classification approaches between FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) and FIGO 2023 Stage IIIA (Involvement of Adnexa / Ovaries / Fallopian Tubes) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) vs FIGO 2023 Stage IIIA (Involvement of Adnexa / Ovaries / Fallopian Tubes)",
    "expected_drugs": [
      "Lenvatinib",
      "Pembrolizumab",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (Classification)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IIIA (Involvement of Adnexa / Ovaries / Fallopian Tubes) (Classification)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within classification (n=2, 50% each)."
  },
  {
    "id": "Q088",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO 2023 Stage IIIC1 (Metastasis to Pelvic Lymph Nodes), FIGO 2023 Stage IIIC2 (Metastasis to Para-Aortic Lymph Nodes +/- Pelvic Nodes), and FIGO 2023 Stage IVA (Transmural Bladder or Rectal Mucosal Invasion) regarding classification in Uterine (Endometrial) Cancer?",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab",
      "Carboplatin",
      "Paclitaxel",
      "Doxorubicin",
      "Lenvatinib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO 2023 Stage IIIC1 (Metastasis to Pelvic Lymph Nodes) (Classification)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO 2023 Stage IIIC2 (Metastasis to Para-Aortic Lymph Nodes +/- Pelvic Nodes) (Minimally Invasive Surgical Staging)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO 2023 Stage IVA (Transmural Bladder or Rectal Mucosal Invasion) (Postmenopausal Bleeding and Early Symptom Evaluation: Systemic Combination Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in classification (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q089",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO 2023 Stage IVB (Distant Peritoneal Carcinomatosis or Distant Organ Metastases) Uterine (Endometrial) Cancer (Classification)?",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IVB (Distant Peritoneal Carcinomatosis or Distant Organ Metastases)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Classification guidance for FIGO 2023 Stage IVB (Distant Peritoneal Carcinomatosis or Distant Organ Metastases) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of classification protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q090",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab + Lenvatinib under classification, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IB (Non-Aggressive Histology with >= 50% Myometrial Invasion) Uterine (Endometrial) Cancer?",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IB (Non-Aggressive Histology with >= 50% Myometrial Invasion)",
    "expected_drugs": [
      "Pembrolizumab",
      "Lenvatinib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Classification in FIGO 2023 Stage IB (Non-Aggressive Histology with >= 50% Myometrial Invasion) (Clinical Management of Uterine Sarcomas and Leiomyosarcoma: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit classification criteria."
  },
  {
    "id": "Q091",
    "category": "Classification",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct classification approaches between FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) and FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) vs FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma)",
    "expected_drugs": [
      "Lenvatinib",
      "Pembrolizumab",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) (Classification)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0020",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (Classification)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within classification (n=2, 50% each)."
  },
  {
    "id": "Q092",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer (Prognosis)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Prognosis guidance for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of prognosis protocol in Cervical Cancer."
  },
  {
    "id": "Q093",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under prognosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prognosis in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prognosis criteria."
  },
  {
    "id": "Q094",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prognosis approaches between FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) vs FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0027",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Prognosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0031",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Prognosis)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prognosis (n=2, 50% each)."
  },
  {
    "id": "Q095",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) regarding prognosis in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0039",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Prognosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0043",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0047",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in prognosis (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q096",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIIA (Lower Third Vagina Involvement) Cervical Cancer (Prognosis)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0051",
        "weight": 1.0,
        "role": "Primary Prognosis guidance for FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of prognosis protocol in Cervical Cancer."
  },
  {
    "id": "Q097",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under prognosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0067",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prognosis in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prognosis criteria."
  },
  {
    "id": "Q098",
    "category": "Prognosis",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prognosis approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIIA (Lower Third Vagina Involvement) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0075",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Prognosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0079",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIA (Lower Third Vagina Involvement) (Prognosis)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prognosis (n=2, 50% each)."
  },
  {
    "id": "Q099",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Risk Factors)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Risk Factors guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of risk factors protocol in Cervical Cancer."
  },
  {
    "id": "Q100",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under risk factors, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Risk Factors in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit risk factors criteria."
  },
  {
    "id": "Q101",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct risk factors approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Risk Factors)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0021",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Risk Factors)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within risk factors (n=2, 50% each)."
  },
  {
    "id": "Q102",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm), and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) regarding risk factors in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0029",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Risk Factors)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0031",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0033",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in risk factors (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q103",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIIA (Lower Third Vagina Involvement) Cervical Cancer (Risk Factors)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0037",
        "weight": 1.0,
        "role": "Primary Risk Factors guidance for FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of risk factors protocol in Cervical Cancer."
  },
  {
    "id": "Q104",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under risk factors, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0049",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Risk Factors in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit risk factors criteria."
  },
  {
    "id": "Q105",
    "category": "Risk Factors",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct risk factors approaches between FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) vs FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0055",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Risk Factors)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0057",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Risk Factors)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within risk factors (n=2, 50% each)."
  },
  {
    "id": "Q106",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer (Histology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Primary Histology guidance for FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of histology protocol in Cervical Cancer."
  },
  {
    "id": "Q107",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under histology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Histology in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit histology criteria."
  },
  {
    "id": "Q108",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct histology approaches between FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) and FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) vs FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Histology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Histology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within histology (n=2, 50% each)."
  },
  {
    "id": "Q109",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm), FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), and FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) regarding histology in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0018",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Histology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0020",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in histology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q110",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Histology)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0022",
        "weight": 1.0,
        "role": "Primary Histology guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of histology protocol in Cervical Cancer."
  },
  {
    "id": "Q111",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under histology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0032",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Histology in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit histology criteria."
  },
  {
    "id": "Q112",
    "category": "Histology",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct histology approaches between FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) and FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) vs FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0034",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Histology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0038",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Histology)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within histology (n=2, 50% each)."
  },
  {
    "id": "Q113",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Screening)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Screening guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of screening protocol in Cervical Cancer."
  },
  {
    "id": "Q114",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under screening, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Screening in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit screening criteria."
  },
  {
    "id": "Q115",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct screening approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Screening)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0021",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within screening (n=2, 50% each)."
  },
  {
    "id": "Q116",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm), and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) regarding screening in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0029",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Screening)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0031",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0033",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in screening (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q117",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIIA (Lower Third Vagina Involvement) Cervical Cancer (Screening)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0037",
        "weight": 1.0,
        "role": "Primary Screening guidance for FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of screening protocol in Cervical Cancer."
  },
  {
    "id": "Q118",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under screening, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0049",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Screening in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit screening criteria."
  },
  {
    "id": "Q119",
    "category": "Screening",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct screening approaches between FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) vs FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0055",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0057",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Screening)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within screening (n=2, 50% each)."
  },
  {
    "id": "Q120",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer (Biomarkers)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Biomarkers guidance for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of biomarkers protocol in Cervical Cancer."
  },
  {
    "id": "Q121",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under biomarkers, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Biomarkers in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit biomarkers criteria."
  },
  {
    "id": "Q122",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct biomarkers approaches between FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) vs FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0027",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Biomarkers)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0031",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Biomarkers)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within biomarkers (n=2, 50% each)."
  },
  {
    "id": "Q123",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) regarding biomarkers in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0039",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Biomarkers)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0043",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0047",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in biomarkers (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q124",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIIA (Lower Third Vagina Involvement) Cervical Cancer (Biomarkers)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0051",
        "weight": 1.0,
        "role": "Primary Biomarkers guidance for FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of biomarkers protocol in Cervical Cancer."
  },
  {
    "id": "Q125",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under biomarkers, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0067",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Biomarkers in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit biomarkers criteria."
  },
  {
    "id": "Q126",
    "category": "Biomarkers",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct biomarkers approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIIA (Lower Third Vagina Involvement) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIIA (Lower Third Vagina Involvement)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0075",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Biomarkers)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0079",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIA (Lower Third Vagina Involvement) (Biomarkers)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within biomarkers (n=2, 50% each)."
  },
  {
    "id": "Q127",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer (Surgical Findings)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Primary Surgical Findings guidance for FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of surgical findings protocol in Cervical Cancer."
  },
  {
    "id": "Q128",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under surgical findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0026",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Surgical Findings in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit surgical findings criteria."
  },
  {
    "id": "Q129",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct surgical findings approaches between FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0038",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Surgical Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0044",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Findings)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within surgical findings (n=2, 50% each)."
  },
  {
    "id": "Q130",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis), FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding surgical findings in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0056",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0062",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0068",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in surgical findings (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q131",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer (Surgical Findings)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0074",
        "weight": 1.0,
        "role": "Primary Surgical Findings guidance for FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of surgical findings protocol in Cervical Cancer."
  },
  {
    "id": "Q132",
    "category": "Surgical Findings",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under surgical findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0098",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Surgical Findings in FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit surgical findings criteria."
  },
  {
    "id": "Q133",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Clinical Trials)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 1.0,
        "role": "Primary Clinical Trials guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of clinical trials protocol in Cervical Cancer."
  },
  {
    "id": "Q134",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under clinical trials, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0064",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Clinical Trials in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit clinical trials criteria."
  },
  {
    "id": "Q135",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct clinical trials approaches between FIGO Stage IIB (Parametrial Extension without Pelvic Wall) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0092",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      },
      {
        "chunk_id": "GYN-CERV_01-P05-C0106",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within clinical trials (n=2, 50% each)."
  },
  {
    "id": "Q136",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIB (Parametrial Extension without Pelvic Wall), FIGO Stage IIB (Parametrial Extension without Pelvic Wall), and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) regarding clinical trials in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P07-C0134",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      },
      {
        "chunk_id": "GYN-CERV_01-P07-C0148",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P08-C0162",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in clinical trials (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q137",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Clinical Trials)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P08-C0176",
        "weight": 1.0,
        "role": "Primary Clinical Trials guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of clinical trials protocol in Cervical Cancer."
  },
  {
    "id": "Q138",
    "category": "Clinical Trials",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under clinical trials, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P11-C0232",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Clinical Trials in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit clinical trials criteria."
  },
  {
    "id": "Q139",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer (Recurrence)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Primary Recurrence guidance for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of recurrence protocol in Cervical Cancer."
  },
  {
    "id": "Q140",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under recurrence, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0029",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recurrence in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recurrence criteria."
  },
  {
    "id": "Q141",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct recurrence approaches between FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) vs FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0041",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Recurrence)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0047",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Recurrence)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within recurrence (n=2, 50% each)."
  },
  {
    "id": "Q142",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm), FIGO Stage IIIA (Lower Third Vagina Involvement), and FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) regarding recurrence in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0059",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Recurrence)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0065",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P04-C0071",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in recurrence (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q143",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer (Recurrence)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0077",
        "weight": 1.0,
        "role": "Primary Recurrence guidance for FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of recurrence protocol in Cervical Cancer."
  },
  {
    "id": "Q144",
    "category": "Recurrence",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under recurrence, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0101",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recurrence in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recurrence criteria."
  },
  {
    "id": "Q145",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Survival Statistics)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Survival Statistics guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of survival statistics protocol in Cervical Cancer."
  },
  {
    "id": "Q146",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under survival statistics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Survival Statistics in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit survival statistics criteria."
  },
  {
    "id": "Q147",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct survival statistics approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Survival Statistics)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Survival Statistics)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within survival statistics (n=2, 50% each)."
  },
  {
    "id": "Q148",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding survival statistics in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Survival Statistics)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in survival statistics (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q149",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Survival Statistics)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Survival Statistics guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of survival statistics protocol in Cervical Cancer."
  },
  {
    "id": "Q150",
    "category": "Survival Statistics",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under survival statistics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Survival Statistics in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit survival statistics criteria."
  },
  {
    "id": "Q151",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Imaging Findings)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Imaging Findings guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of imaging findings protocol in Cervical Cancer."
  },
  {
    "id": "Q152",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under imaging findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Imaging Findings in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit imaging findings criteria."
  },
  {
    "id": "Q153",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct imaging findings approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Imaging Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Imaging Findings)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within imaging findings (n=2, 50% each)."
  },
  {
    "id": "Q154",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding imaging findings in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Imaging Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in imaging findings (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q155",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Imaging Findings)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Imaging Findings guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of imaging findings protocol in Cervical Cancer."
  },
  {
    "id": "Q156",
    "category": "Imaging Findings",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under imaging findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Imaging Findings in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit imaging findings criteria."
  },
  {
    "id": "Q157",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Niraparib in FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) Ovarian Cancer (Molecular Mechanisms)?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface)",
    "expected_drugs": [
      "Niraparib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0002",
        "weight": 1.0,
        "role": "Primary Molecular Mechanisms guidance for FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of molecular mechanisms protocol in Ovarian Cancer."
  },
  {
    "id": "Q158",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Niraparib under molecular mechanisms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only) Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only)",
    "expected_drugs": [
      "Niraparib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0008",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Molecular Mechanisms in FIGO Stage IIIA1 (Retroperitoneal Lymph Node Metastasis Only) (First-Line Platinum-Based Chemotherapy and Regimens: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit molecular mechanisms criteria."
  },
  {
    "id": "Q159",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct molecular mechanisms approaches between FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm) and FIGO Stage IVA (Pleural Effusion with Positive Cytology) in Ovarian Cancer, highlighting key management differences.",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm) vs FIGO Stage IVA (Pleural Effusion with Positive Cytology)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0010",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIIB (Macroscopic Peritoneal Metastases <= 2 cm) (Molecular Mechanisms)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0012",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IVA (Pleural Effusion with Positive Cytology) (Molecular Mechanisms)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within molecular mechanisms (n=2, 50% each)."
  },
  {
    "id": "Q160",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface), FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill), and FIGO Stage IC3 (Malignant Cells in Ascites or Peritoneal Washings) regarding molecular mechanisms in Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Mirvetuximab Soravtansine",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0015",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (Molecular Mechanisms)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0016",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Maintenance PARP Inhibitor Monotherapy)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0018",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IC3 (Malignant Cells in Ascites or Peritoneal Washings) (Symptom Triad and Patient Education in Ovarian Cancer: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in molecular mechanisms (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q161",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Niraparib in FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues) Ovarian Cancer (Molecular Mechanisms)?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues)",
    "expected_drugs": [
      "Niraparib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0020",
        "weight": 1.0,
        "role": "Primary Molecular Mechanisms guidance for FIGO Stage IIB (Extension to Other Pelvic Intraperitoneal Tissues) (Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of molecular mechanisms protocol in Ovarian Cancer."
  },
  {
    "id": "Q162",
    "category": "Molecular Mechanisms",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Niraparib under molecular mechanisms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) Ovarian Cancer?",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs)",
    "expected_drugs": [
      "Niraparib"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P02-C0026",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Molecular Mechanisms in FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) (First-Line Platinum-Based Chemotherapy and Regimens: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit molecular mechanisms criteria."
  },
  {
    "id": "Q163",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Anatomy)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 1.0,
        "role": "Primary Anatomy guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of anatomy protocol in Cervical Cancer."
  },
  {
    "id": "Q164",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under anatomy, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0024",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Anatomy in FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit anatomy criteria."
  },
  {
    "id": "Q165",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct anatomy approaches between FIGO Stage IIB (Parametrial Extension without Pelvic Wall) and FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall) vs FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0036",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Anatomy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0038",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Anatomy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within anatomy (n=2, 50% each)."
  },
  {
    "id": "Q166",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIB (Parametrial Extension without Pelvic Wall), FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), and FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) regarding anatomy in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0050",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Anatomy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0052",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0053",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in anatomy (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q167",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Anatomy)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0064",
        "weight": 1.0,
        "role": "Primary Anatomy guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of anatomy protocol in Cervical Cancer."
  },
  {
    "id": "Q168",
    "category": "Anatomy",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under anatomy, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0080",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Anatomy in FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit anatomy criteria."
  },
  {
    "id": "Q169",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Side Effects)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Side Effects guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of side effects protocol in Cervical Cancer."
  },
  {
    "id": "Q170",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under side effects, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Side Effects in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit side effects criteria."
  },
  {
    "id": "Q171",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct side effects approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Side Effects)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Side Effects)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within side effects (n=2, 50% each)."
  },
  {
    "id": "Q172",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding side effects in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Side Effects)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in side effects (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q173",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (Side Effects)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary Side Effects guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of side effects protocol in Cervical Cancer."
  },
  {
    "id": "Q174",
    "category": "Side Effects",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under side effects, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Side Effects in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit side effects criteria."
  },
  {
    "id": "Q175",
    "category": "General",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (General)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary General guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of general protocol in Cervical Cancer."
  },
  {
    "id": "Q176",
    "category": "General",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under general, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for General in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit general criteria."
  },
  {
    "id": "Q177",
    "category": "General",
    "is_blended": False,
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct general approaches between FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (General)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (General)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within general (n=2, 50% each)."
  },
  {
    "id": "Q178",
    "category": "General",
    "is_blended": False,
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) regarding general in Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0010",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (General)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in general (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q179",
    "category": "General",
    "is_blended": False,
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) Cervical Cancer (General)?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 1.0,
        "role": "Primary General guidance for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Direct single-chunk identification of general protocol in Cervical Cancer."
  },
  {
    "id": "Q180",
    "category": "General",
    "is_blended": False,
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under general, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer?",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for General in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit general criteria."
  },
  {
    "id": "Q181",
    "category": "Symptoms / Diagnosis",
    "primary_category": "Symptoms",
    "secondary_category": "Diagnosis",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the symptoms considerations for FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) with the diagnosis guidelines regarding FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) involving Cisplatin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) & FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 0.5,
        "role": "Symptoms boundary anchor: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Diagnosis boundary anchor: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Symptoms and Diagnosis in Cervical Cancer."
  },
  {
    "id": "Q182",
    "category": "Treatment / Side Effects",
    "primary_category": "Treatment",
    "secondary_category": "Side Effects",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the treatment considerations for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) with the side effects guidelines regarding FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) & FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.5,
        "role": "Treatment boundary anchor: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Side Effects boundary anchor: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Treatment and Side Effects in Cervical Cancer."
  },
  {
    "id": "Q183",
    "category": "Staging / Surgical Findings",
    "primary_category": "Staging",
    "secondary_category": "Surgical Findings",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the staging considerations for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) with the surgical findings guidelines regarding FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) & FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.5,
        "role": "Staging boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.5,
        "role": "Surgical Findings boundary anchor: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Staging and Surgical Findings in Cervical Cancer."
  },
  {
    "id": "Q184",
    "category": "Genetics / Medications",
    "primary_category": "Genetics",
    "secondary_category": "Medications",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Ovarian Cancer, synthesize the genetics considerations for FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) with the medications guidelines regarding FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) involving Carboplatin + Paclitaxel.",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) & FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P02-C0039",
        "weight": 0.5,
        "role": "Genetics boundary anchor: FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) (Primary Debulking Surgery (PDS))"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0004",
        "weight": 0.5,
        "role": "Medications boundary anchor: FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) (Neoadjuvant Chemotherapy and Interval Debulking Criteria: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Genetics and Medications in Ovarian Cancer."
  },
  {
    "id": "Q185",
    "category": "Prevention / Screening",
    "primary_category": "Prevention",
    "secondary_category": "Screening",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the prevention considerations for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) with the screening guidelines regarding FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) involving Cisplatin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) & FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0033",
        "weight": 0.5,
        "role": "Prevention boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 0.5,
        "role": "Screening boundary anchor: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Prevention and Screening in Cervical Cancer."
  },
  {
    "id": "Q186",
    "category": "Pathology / Histology",
    "primary_category": "Pathology",
    "secondary_category": "Histology",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the pathology considerations for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) with the histology guidelines regarding FIGO Stage IIB (Parametrial Extension without Pelvic Wall) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) & FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P04-C0071",
        "weight": 0.5,
        "role": "Pathology boundary anchor: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Histology boundary anchor: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Pathology and Histology in Cervical Cancer."
  },
  {
    "id": "Q187",
    "category": "Biomarkers / Clinical Trials",
    "primary_category": "Biomarkers",
    "secondary_category": "Clinical Trials",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the biomarkers considerations for FIGO Stage IIIA (Lower Third Vagina Involvement) with the clinical trials guidelines regarding FIGO Stage IIB (Parametrial Extension without Pelvic Wall) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIA (Lower Third Vagina Involvement) & FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P03-C0051",
        "weight": 0.5,
        "role": "Biomarkers boundary anchor: FIGO Stage IIIA (Lower Third Vagina Involvement) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P05-C0092",
        "weight": 0.5,
        "role": "Clinical Trials boundary anchor: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Biomarkers and Clinical Trials in Cervical Cancer."
  },
  {
    "id": "Q188",
    "category": "Recurrence / Management",
    "primary_category": "Recurrence",
    "secondary_category": "Management",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the recurrence considerations for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) with the management guidelines regarding FIGO Stage IIB (Parametrial Extension without Pelvic Wall) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) & FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0089",
        "weight": 0.5,
        "role": "Recurrence boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Management boundary anchor: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Recurrence and Management in Cervical Cancer."
  },
  {
    "id": "Q189",
    "category": "Recovery / Support",
    "primary_category": "Recovery",
    "secondary_category": "Support",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Multidisciplinary Gynecologic Oncology, synthesize the recovery considerations for Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) with the support guidelines regarding ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) involving Paclitaxel Premedication Regimen.",
    "expected_cancer_type": "Multidisciplinary Gynecologic Oncology",
    "expected_stage": "Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) & ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols)",
    "expected_drugs": [
      "Paclitaxel Premedication Regimen"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CROSS_01-P02-C0034",
        "weight": 0.5,
        "role": "Recovery boundary anchor: Cross-Cutting FIGO Staging Systems (2018 Cervix, 2021 Ovary/Vulva, 2023 Endometrium) (Palliative & Supportive Oncology Care)"
      },
      {
        "chunk_id": "GYN-CROSS_01-P01-C0018",
        "weight": 0.5,
        "role": "Support boundary anchor: ECOG Performance Status 2-4 (Dose-Attenuated or Palliative Radiotherapy Protocols) (Palliative Management of Malignant Bowel Obstruction and Ascites: Palliative & Supportive Oncology Care)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Recovery and Support in Multidisciplinary Gynecologic Oncology."
  },
  {
    "id": "Q190",
    "category": "Classification / Molecular Mechanisms",
    "primary_category": "Classification",
    "secondary_category": "Molecular Mechanisms",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Uterine (Endometrial) Cancer, synthesize the classification considerations for FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) with the molecular mechanisms guidelines regarding FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) involving Mirvetuximab Soravtansine.",
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) & FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine",
      "Paclitaxel",
      "Carboplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0019",
        "weight": 0.5,
        "role": "Classification boundary anchor: FIGO 2023 Stage IIB (Substantial Lymphovascular Space Invasion - LVSI) (Minimally Invasive Surgical Staging)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P02-C0030",
        "weight": 0.5,
        "role": "Molecular Mechanisms boundary anchor: FIGO Stage IC2 (Capsule Ruptured Before Surgery or Tumor on Ovarian Surface) (Symptom Triad and Patient Education in Ovarian Cancer: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Classification and Molecular Mechanisms in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q191",
    "category": "Anatomy / Surgical Findings",
    "primary_category": "Anatomy",
    "secondary_category": "Surgical Findings",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the anatomy considerations for FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) with the surgical findings guidelines regarding FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) & FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0095",
        "weight": 0.5,
        "role": "Anatomy boundary anchor: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P03-C0062",
        "weight": 0.5,
        "role": "Surgical Findings boundary anchor: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Anatomy and Surgical Findings in Cervical Cancer."
  },
  {
    "id": "Q192",
    "category": "Epidemiology / Risk Factors",
    "primary_category": "Epidemiology",
    "secondary_category": "Risk Factors",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the epidemiology considerations for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) with the risk factors guidelines regarding FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) involving Tisotumab Vedotin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall) & FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0092",
        "weight": 0.5,
        "role": "Epidemiology boundary anchor: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0033",
        "weight": 0.5,
        "role": "Risk Factors boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Epidemiology and Risk Factors in Cervical Cancer."
  },
  {
    "id": "Q193",
    "category": "Prognosis / Survival Statistics",
    "primary_category": "Prognosis",
    "secondary_category": "Survival Statistics",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the prognosis considerations for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) with the survival statistics guidelines regarding FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) involving Cisplatin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) & FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P05-C0099",
        "weight": 0.5,
        "role": "Prognosis boundary anchor: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 0.5,
        "role": "Survival Statistics boundary anchor: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Prognosis and Survival Statistics in Cervical Cancer."
  },
  {
    "id": "Q194",
    "category": "Imaging Findings / Staging",
    "primary_category": "Imaging Findings",
    "secondary_category": "Staging",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the imaging findings considerations for FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) with the staging guidelines regarding FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) & FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0027",
        "weight": 0.5,
        "role": "Imaging Findings boundary anchor: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.5,
        "role": "Staging boundary anchor: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Imaging Findings and Staging in Cervical Cancer."
  },
  {
    "id": "Q195",
    "category": "Medications / Side Effects",
    "primary_category": "Medications",
    "secondary_category": "Side Effects",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the medications considerations for FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) with the side effects guidelines regarding FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) involving Tisotumab Vedotin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) & FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0038",
        "weight": 0.5,
        "role": "Medications boundary anchor: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0015",
        "weight": 0.5,
        "role": "Side Effects boundary anchor: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Medications and Side Effects in Cervical Cancer."
  },
  {
    "id": "Q196",
    "category": "Treatment / Clinical Trials",
    "primary_category": "Treatment",
    "secondary_category": "Clinical Trials",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the treatment considerations for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) with the clinical trials guidelines regarding FIGO Stage IIB (Parametrial Extension without Pelvic Wall) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) & FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0031",
        "weight": 0.5,
        "role": "Treatment boundary anchor: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P10-C0218",
        "weight": 0.5,
        "role": "Clinical Trials boundary anchor: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Treatment and Clinical Trials in Cervical Cancer."
  },
  {
    "id": "Q197",
    "category": "Genetics / Biomarkers",
    "primary_category": "Genetics",
    "secondary_category": "Biomarkers",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Ovarian Cancer, synthesize the genetics considerations for FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) with the biomarkers guidelines regarding FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) involving Mirvetuximab Soravtansine.",
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) & FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P09-C0195",
        "weight": 0.5,
        "role": "Genetics boundary anchor: FIGO Stage IVB (Parenchymal Liver or Spleen Metastases / Extra-Abdominal Organs) (Primary Debulking Surgery (PDS))"
      },
      {
        "chunk_id": "GYN-OVAR_01-P03-C0066",
        "weight": 0.5,
        "role": "Biomarkers boundary anchor: FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (Symptom Triad and Patient Education in Ovarian Cancer: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Genetics and Biomarkers in Ovarian Cancer."
  },
  {
    "id": "Q198",
    "category": "Symptoms / Support",
    "primary_category": "Symptoms",
    "secondary_category": "Support",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the symptoms considerations for FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) with the support guidelines regarding FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) involving Tisotumab Vedotin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) & FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P10-C0210",
        "weight": 0.5,
        "role": "Symptoms boundary anchor: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P05-C0108",
        "weight": 0.5,
        "role": "Support boundary anchor: FIGO Stage IIIB (Pelvic Sidewall Extension or Hydronephrosis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Symptoms and Support in Cervical Cancer."
  },
  {
    "id": "Q199",
    "category": "Recurrence / Treatment",
    "primary_category": "Recurrence",
    "secondary_category": "Treatment",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the recurrence considerations for FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) with the treatment guidelines regarding FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) involving Cisplatin.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) & FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P11-C0221",
        "weight": 0.5,
        "role": "Recurrence boundary anchor: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0019",
        "weight": 0.5,
        "role": "Treatment boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Recurrence and Treatment in Cervical Cancer."
  },
  {
    "id": "Q200",
    "category": "Diagnosis / Pathology",
    "primary_category": "Diagnosis",
    "secondary_category": "Pathology",
    "is_blended": True,
    "complexity": "Blended Boundary (EM)",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "In Cervical Cancer, synthesize the diagnosis considerations for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) with the pathology guidelines regarding FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) involving Pembrolizumab.",
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) & FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P11-C0229",
        "weight": 0.5,
        "role": "Diagnosis boundary anchor: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P06-C0128",
        "weight": 0.5,
        "role": "Pathology boundary anchor: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "clinical_rationale": "Explicit cross-boundary stress test combining Diagnosis and Pathology in Cervical Cancer."
  }
]

def get_all_benchmark_200_questions() -> List[Dict[str, Any]]:
    return BENCHMARK_200_QUESTIONS
