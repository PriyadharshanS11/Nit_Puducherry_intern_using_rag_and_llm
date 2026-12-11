"""
Benchmark Dataset: 108 Reverse-Engineered Questions across 27 Oncology Categories.
Exactly 4 questions per category:
- Easy Single-Chunk (ES): n=1, 100%
- Hard Single-Chunk (HS): n=1, 100%
- Easy Multi-Chunk (EM): 2 <= n <= 3, sum=100%
- Hard Multi-Chunk (HM): 3 <= n <= 5, sum=100%
"""

from typing import List, Dict, Any

BENCHMARK_108_QUESTIONS: List[Dict[str, Any]] = [
  {
    "id": "Q001",
    "category": "Symptoms",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) Cervical Cancer (Symptoms)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 1.0,
        "role": "Primary Symptoms guidance for FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct single-chunk identification of symptoms protocol in Cervical Cancer."
  },
  {
    "id": "Q002",
    "category": "Symptoms",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Tisotumab Vedotin under symptoms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Symptoms in FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit symptoms criteria."
  },
  {
    "id": "Q003",
    "category": "Symptoms",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct symptoms approaches between FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) and FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Symptoms)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Symptoms)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) vs FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within symptoms (n=2, 50% each)."
  },
  {
    "id": "Q004",
    "category": "Symptoms",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm), FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis), and FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) regarding symptoms in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0006",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIA1 (Vaginal Involvement Upper 2/3, < 4 cm) (Symptoms)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0012",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC2 (Para-Aortic Lymph Node Metastasis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0018",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in symptoms (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q005",
    "category": "Prevention",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Prevention)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Prevention guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of prevention protocol in Cervical Cancer."
  },
  {
    "id": "Q006",
    "category": "Prevention",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under prevention, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prevention in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prevention criteria."
  },
  {
    "id": "Q007",
    "category": "Prevention",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prevention approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Prevention)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Prevention)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prevention (n=2, 50% each)."
  },
  {
    "id": "Q008",
    "category": "Prevention",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), and FIGO Stage IIIA (Lower Third Vagina Involvement) regarding prevention in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Prevention)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0009",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIA (Lower Third Vagina Involvement) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in prevention (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q009",
    "category": "Diagnosis",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Diagnosis)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Diagnosis guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of diagnosis protocol in Cervical Cancer."
  },
  {
    "id": "Q010",
    "category": "Diagnosis",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under diagnosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Diagnosis in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit diagnosis criteria."
  },
  {
    "id": "Q011",
    "category": "Diagnosis",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct diagnosis approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Diagnosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Diagnosis)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within diagnosis (n=2, 50% each)."
  },
  {
    "id": "Q012",
    "category": "Diagnosis",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm), and FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) regarding diagnosis in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Diagnosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0013",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IVA (Mucosal Invasion of Bladder or Rectum) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in diagnosis (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q013",
    "category": "Staging",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Staging)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Staging guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of staging protocol in Cervical Cancer."
  },
  {
    "id": "Q014",
    "category": "Staging",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under staging, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Staging in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit staging criteria."
  },
  {
    "id": "Q015",
    "category": "Staging",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct staging approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Staging)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within staging (n=2, 50% each)."
  },
  {
    "id": "Q016",
    "category": "Staging",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding staging in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Staging)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in staging (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q017",
    "category": "Treatment",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Treatment)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Treatment guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of treatment protocol in Cervical Cancer."
  },
  {
    "id": "Q018",
    "category": "Treatment",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under treatment, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Treatment in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit treatment criteria."
  },
  {
    "id": "Q019",
    "category": "Treatment",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct treatment approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Treatment)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Treatment)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within treatment (n=2, 50% each)."
  },
  {
    "id": "Q020",
    "category": "Treatment",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding treatment in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Treatment)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in treatment (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q021",
    "category": "Medications",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Medications)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Medications guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of medications protocol in Cervical Cancer."
  },
  {
    "id": "Q022",
    "category": "Medications",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under medications, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0004",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Medications in FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit medications criteria."
  },
  {
    "id": "Q023",
    "category": "Medications",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct medications approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Medications)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0004",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Medications)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within medications (n=2, 50% each)."
  },
  {
    "id": "Q024",
    "category": "Medications",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm), and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) regarding medications in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Medications)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0004",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB2 (Invasive Carcinoma >= 2 cm to < 4 cm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in medications (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q025",
    "category": "Management",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Management)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Management guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of management protocol in Cervical Cancer."
  },
  {
    "id": "Q026",
    "category": "Management",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under management, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Management in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit management criteria."
  },
  {
    "id": "Q027",
    "category": "Management",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct management approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Management)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Management)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within management (n=2, 50% each)."
  },
  {
    "id": "Q028",
    "category": "Management",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding management in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Management)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in management (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q029",
    "category": "Genetics",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Niraparib in FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) Ovarian Cancer (Genetics)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0002",
        "weight": 1.0,
        "role": "Primary Genetics guidance for FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface)",
    "expected_drugs": [
      "Niraparib"
    ],
    "clinical_rationale": "Direct single-chunk identification of genetics protocol in Ovarian Cancer."
  },
  {
    "id": "Q030",
    "category": "Genetics",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Mirvetuximab Soravtansine under genetics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Genetics in FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit genetics criteria."
  },
  {
    "id": "Q031",
    "category": "Genetics",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct genetics approaches between FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) and FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) in Ovarian Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (Genetics)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Genetics)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) vs FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill)",
    "expected_drugs": [
      "Niraparib",
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within genetics (n=2, 50% each)."
  },
  {
    "id": "Q032",
    "category": "Genetics",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface), FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill), and FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) regarding genetics in Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0002",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (Genetics)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Primary Debulking Surgery (PDS))"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0006",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) (Symptom Triad and Patient Education in Ovarian Cancer: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Niraparib",
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in genetics (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q033",
    "category": "Recovery",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Recovery)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Recovery guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of recovery protocol in Cervical Cancer."
  },
  {
    "id": "Q034",
    "category": "Recovery",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under recovery, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recovery in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recovery criteria."
  },
  {
    "id": "Q035",
    "category": "Recovery",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct recovery approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Recovery)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Recovery)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within recovery (n=2, 50% each)."
  },
  {
    "id": "Q036",
    "category": "Recovery",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding recovery in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Recovery)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in recovery (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q037",
    "category": "Support",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Doxorubicin in FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) Uterine (Endometrial) Cancer (Support)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Support guidance for FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus)",
    "expected_drugs": [
      "Doxorubicin"
    ],
    "clinical_rationale": "Direct single-chunk identification of support protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q038",
    "category": "Support",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Carboplatin + Paclitaxel under support, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0007",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Support in FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (FIGO 2023 Molecular Subtypes in Endometrial Cancer: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit support criteria."
  },
  {
    "id": "Q039",
    "category": "Support",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct support approaches between FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) and FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Support)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (Support)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) vs FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma)",
    "expected_drugs": [
      "Paclitaxel",
      "Doxorubicin",
      "Carboplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within support (n=2, 50% each)."
  },
  {
    "id": "Q040",
    "category": "Support",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus), FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma), and FIGO 2023 Stage IIIC2 (Metastasis to Para-Aortic Lymph Nodes +/- Pelvic Nodes) regarding support in Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Support)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0007",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (Minimally Invasive Surgical Staging)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0011",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO 2023 Stage IIIC2 (Metastasis to Para-Aortic Lymph Nodes +/- Pelvic Nodes) (Clinical Management of Uterine Sarcomas and Leiomyosarcoma: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Doxorubicin",
      "Carboplatin",
      "Pembrolizumab",
      "Paclitaxel",
      "Lenvatinib"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in support (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q041",
    "category": "Epidemiology",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Epidemiology)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Epidemiology guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of epidemiology protocol in Cervical Cancer."
  },
  {
    "id": "Q042",
    "category": "Epidemiology",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under epidemiology, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Epidemiology in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit epidemiology criteria."
  },
  {
    "id": "Q043",
    "category": "Epidemiology",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct epidemiology approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Epidemiology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Epidemiology)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within epidemiology (n=2, 50% each)."
  },
  {
    "id": "Q044",
    "category": "Epidemiology",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding epidemiology in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Epidemiology)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in epidemiology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q045",
    "category": "Pathology",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) Uterine (Endometrial) Cancer (Pathology)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Pathology guidance for FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "clinical_rationale": "Direct single-chunk identification of pathology protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q046",
    "category": "Pathology",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Doxorubicin under pathology, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Pathology in FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Adjuvant Radiation Strategies: Vaginal Cuff vs Pelvic Fields: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus)",
    "expected_drugs": [
      "Doxorubicin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit pathology criteria."
  },
  {
    "id": "Q047",
    "category": "Pathology",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct pathology approaches between FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) and FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Pathology)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Pathology)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) vs FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus)",
    "expected_drugs": [
      "Paclitaxel",
      "Doxorubicin",
      "Carboplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within pathology (n=2, 50% each)."
  },
  {
    "id": "Q048",
    "category": "Pathology",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp), FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus), and FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) regarding pathology in Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Pathology)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Minimally Invasive Surgical Staging)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0007",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO 2023 Stage IIC (Aggressive Histology: Serous, Clear Cell, or Carcinosarcoma) (FIGO 2023 Molecular Subtypes in Endometrial Cancer: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Paclitaxel",
      "Doxorubicin",
      "Carboplatin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in pathology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q049",
    "category": "Classification",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) Uterine (Endometrial) Cancer (Classification)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Classification guidance for FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "clinical_rationale": "Direct single-chunk identification of classification protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q050",
    "category": "Classification",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Doxorubicin under classification, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Classification in FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Adjuvant Radiation Strategies: Vaginal Cuff vs Pelvic Fields: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus)",
    "expected_drugs": [
      "Doxorubicin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit classification criteria."
  },
  {
    "id": "Q051",
    "category": "Classification",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct classification approaches between FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) and FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Classification)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Classification)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) vs FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus)",
    "expected_drugs": [
      "Paclitaxel",
      "Doxorubicin",
      "Carboplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within classification (n=2, 50% each)."
  },
  {
    "id": "Q052",
    "category": "Classification",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp), FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus), and FIGO 2023 Stage IIA (Cervical Stromal Invasion without Parametrial Extension) regarding classification in Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Classification)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Minimally Invasive Surgical Staging)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0005",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO 2023 Stage IIA (Cervical Stromal Invasion without Parametrial Extension) (Clinical Management of Uterine Sarcomas and Leiomyosarcoma: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Doxorubicin",
      "Carboplatin",
      "Pembrolizumab",
      "Paclitaxel",
      "Lenvatinib"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in classification (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q053",
    "category": "Prognosis",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer (Prognosis)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Prognosis guidance for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct single-chunk identification of prognosis protocol in Cervical Cancer."
  },
  {
    "id": "Q054",
    "category": "Prognosis",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under prognosis, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Prognosis in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit prognosis criteria."
  },
  {
    "id": "Q055",
    "category": "Prognosis",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct prognosis approaches between FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Prognosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Prognosis)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within prognosis (n=2, 50% each)."
  },
  {
    "id": "Q056",
    "category": "Prognosis",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm), FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm), and FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) regarding prognosis in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Prognosis)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab",
      "Cisplatin",
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in prognosis (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q057",
    "category": "Risk Factors",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Risk Factors)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Risk Factors guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of risk factors protocol in Cervical Cancer."
  },
  {
    "id": "Q058",
    "category": "Risk Factors",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under risk factors, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Risk Factors in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit risk factors criteria."
  },
  {
    "id": "Q059",
    "category": "Risk Factors",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct risk factors approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Risk Factors)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Risk Factors)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within risk factors (n=2, 50% each)."
  },
  {
    "id": "Q060",
    "category": "Risk Factors",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) regarding risk factors in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Risk Factors)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in risk factors (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q061",
    "category": "Histology",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) Uterine (Endometrial) Cancer (Histology)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Histology guidance for FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "clinical_rationale": "Direct single-chunk identification of histology protocol in Uterine (Endometrial) Cancer."
  },
  {
    "id": "Q062",
    "category": "Histology",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab + Lenvatinib under histology, what clinical thresholds and dosing adjustments are mandated in FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion) Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Histology in FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion) (Sentinel Lymph Node Mapping Techniques and Ultrastaging: Systemic Combination Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion)",
    "expected_drugs": [
      "Pembrolizumab",
      "Lenvatinib"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit histology criteria."
  },
  {
    "id": "Q063",
    "category": "Histology",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct histology approaches between FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) and FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion) in Uterine (Endometrial) Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Histology)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion) (Histology)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) vs FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion)",
    "expected_drugs": [
      "Paclitaxel",
      "Carboplatin",
      "Lenvatinib",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within histology (n=2, 50% each)."
  },
  {
    "id": "Q064",
    "category": "Histology",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp), FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion), and FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) regarding histology in Uterine (Endometrial) Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-UTER_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO 2023 Stage IA1 (Non-Aggressive Histology Confined to Endometrium / Polyp) (Histology)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO 2023 Stage IA2 (Non-Aggressive Histology with < 50% Myometrial Invasion) (Systemic Combination Chemotherapy)"
      },
      {
        "chunk_id": "GYN-UTER_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO 2023 Stage IA3 (Low-Grade Endometrioid Carcinoma Confined to Uterine Corpus) (Adjuvant Radiation Strategies: Vaginal Cuff vs Pelvic Fields: Minimally Invasive Surgical Staging)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Uterine (Endometrial) Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Doxorubicin",
      "Carboplatin",
      "Pembrolizumab",
      "Paclitaxel",
      "Lenvatinib"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in histology (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q065",
    "category": "Screening",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Screening)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Screening guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of screening protocol in Cervical Cancer."
  },
  {
    "id": "Q066",
    "category": "Screening",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under screening, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Screening in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit screening criteria."
  },
  {
    "id": "Q067",
    "category": "Screening",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct screening approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Screening)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Screening)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within screening (n=2, 50% each)."
  },
  {
    "id": "Q068",
    "category": "Screening",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) regarding screening in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Screening)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in screening (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q069",
    "category": "Biomarkers",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Tisotumab Vedotin in FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) Cervical Cancer (Biomarkers)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Biomarkers guidance for FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm)",
    "expected_drugs": [
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct single-chunk identification of biomarkers protocol in Cervical Cancer."
  },
  {
    "id": "Q070",
    "category": "Biomarkers",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under biomarkers, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Biomarkers in FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Screening and HPV Cotesting Guidelines: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit biomarkers criteria."
  },
  {
    "id": "Q071",
    "category": "Biomarkers",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct biomarkers approaches between FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) and FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Biomarkers)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Biomarkers)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) vs FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm)",
    "expected_drugs": [
      "Cisplatin",
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within biomarkers (n=2, 50% each)."
  },
  {
    "id": "Q072",
    "category": "Biomarkers",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm), FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm), and FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) regarding biomarkers in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Biomarkers)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0007",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIA2 (Vaginal Involvement Upper 2/3, >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab",
      "Cisplatin",
      "Tisotumab Vedotin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in biomarkers (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q073",
    "category": "Surgical Findings",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) Cervical Cancer (Surgical Findings)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 1.0,
        "role": "Primary Surgical Findings guidance for FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct single-chunk identification of surgical findings protocol in Cervical Cancer."
  },
  {
    "id": "Q074",
    "category": "Surgical Findings",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under surgical findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P02-C0028",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Surgical Findings in FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit surgical findings criteria."
  },
  {
    "id": "Q075",
    "category": "Surgical Findings",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct surgical findings approaches between FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) and FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0028",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Findings)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) vs FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within surgical findings (n=2, 50% each)."
  },
  {
    "id": "Q076",
    "category": "Surgical Findings",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis), FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis), and FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) regarding surgical findings in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0014",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Surgical Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0028",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0042",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IVB (Distant Hematogenous or Peritoneal Metastasis) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in surgical findings (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q077",
    "category": "Clinical Trials",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer (Clinical Trials)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 1.0,
        "role": "Primary Clinical Trials guidance for FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct single-chunk identification of clinical trials protocol in Cervical Cancer."
  },
  {
    "id": "Q078",
    "category": "Clinical Trials",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Cisplatin under clinical trials, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0022",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Clinical Trials in FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (First-Line Systemic Therapy and Immunotherapy Integration: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit clinical trials criteria."
  },
  {
    "id": "Q079",
    "category": "Clinical Trials",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct clinical trials approaches between FIGO Stage IIB (Parametrial Extension without Pelvic Wall) and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0022",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIB (Parametrial Extension without Pelvic Wall) vs FIGO Stage IIB (Parametrial Extension without Pelvic Wall)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within clinical trials (n=2, 50% each)."
  },
  {
    "id": "Q080",
    "category": "Clinical Trials",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IIB (Parametrial Extension without Pelvic Wall), FIGO Stage IIB (Parametrial Extension without Pelvic Wall), and FIGO Stage IIB (Parametrial Extension without Pelvic Wall) regarding clinical trials in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0008",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Clinical Trials)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0022",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P02-C0036",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IIB (Parametrial Extension without Pelvic Wall) (Patient Education and Symptom Recognition: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in clinical trials (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q081",
    "category": "Recurrence",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Pembrolizumab in FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) Cervical Cancer (Recurrence)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 1.0,
        "role": "Primary Recurrence guidance for FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct single-chunk identification of recurrence protocol in Cervical Cancer."
  },
  {
    "id": "Q082",
    "category": "Recurrence",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under recurrence, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Recurrence in FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit recurrence criteria."
  },
  {
    "id": "Q083",
    "category": "Recurrence",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct recurrence approaches between FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) and FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Recurrence)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Recurrence)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) vs FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within recurrence (n=2, 50% each)."
  },
  {
    "id": "Q084",
    "category": "Recurrence",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IB3 (Invasive Carcinoma >= 4 cm), FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding recurrence in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0005",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IB3 (Invasive Carcinoma >= 4 cm) (Recurrence)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0011",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIC1 (Pelvic Lymph Node Metastasis) (Concurrent Chemoradiation (CCRT))"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0017",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Targeted Second-Line Therapy with Antibody-Drug Conjugates: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in recurrence (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q085",
    "category": "Survival Statistics",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Survival Statistics)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Survival Statistics guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of survival statistics protocol in Cervical Cancer."
  },
  {
    "id": "Q086",
    "category": "Survival Statistics",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under survival statistics, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Survival Statistics in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit survival statistics criteria."
  },
  {
    "id": "Q087",
    "category": "Survival Statistics",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct survival statistics approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Survival Statistics)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Survival Statistics)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within survival statistics (n=2, 50% each)."
  },
  {
    "id": "Q088",
    "category": "Survival Statistics",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding survival statistics in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Survival Statistics)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in survival statistics (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q089",
    "category": "Imaging Findings",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Imaging Findings)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Imaging Findings guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of imaging findings protocol in Cervical Cancer."
  },
  {
    "id": "Q090",
    "category": "Imaging Findings",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under imaging findings, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Imaging Findings in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit imaging findings criteria."
  },
  {
    "id": "Q091",
    "category": "Imaging Findings",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct imaging findings approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Imaging Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Imaging Findings)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within imaging findings (n=2, 50% each)."
  },
  {
    "id": "Q092",
    "category": "Imaging Findings",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding imaging findings in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Imaging Findings)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in imaging findings (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q093",
    "category": "Molecular Mechanisms",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Mirvetuximab Soravtansine in FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) Ovarian Cancer (Molecular Mechanisms)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 1.0,
        "role": "Primary Molecular Mechanisms guidance for FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Direct single-chunk identification of molecular mechanisms protocol in Ovarian Cancer."
  },
  {
    "id": "Q094",
    "category": "Molecular Mechanisms",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Mirvetuximab Soravtansine under molecular mechanisms, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement) Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0009",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Molecular Mechanisms in FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit molecular mechanisms criteria."
  },
  {
    "id": "Q095",
    "category": "Molecular Mechanisms",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct molecular mechanisms approaches between FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) and FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement) in Ovarian Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Molecular Mechanisms)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0009",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement) (Molecular Mechanisms)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) vs FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within molecular mechanisms (n=2, 50% each)."
  },
  {
    "id": "Q096",
    "category": "Molecular Mechanisms",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill), FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement), and FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) regarding molecular mechanisms in Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0003",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IC1 (Surgical Capsule Rupture / Intraoperative Spill) (Molecular Mechanisms)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0009",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIIA2 (Microscopic Extrapelvic Peritoneal Involvement) (Primary Debulking Surgery (PDS))"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0015",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB (Tumor Involves Both Ovaries, Capsule Intact, No Tumor on Surface) (PARP Inhibitor Maintenance in BRCA and HRD-Positive Tumors: Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in molecular mechanisms (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q097",
    "category": "Anatomy",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Carboplatin + Paclitaxel in FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) Ovarian Cancer (Anatomy)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Anatomy guidance for FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (Primary Debulking Surgery (PDS))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites)",
    "expected_drugs": [
      "Carboplatin",
      "Paclitaxel"
    ],
    "clinical_rationale": "Direct single-chunk identification of anatomy protocol in Ovarian Cancer."
  },
  {
    "id": "Q098",
    "category": "Anatomy",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Mirvetuximab Soravtansine under anatomy, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0006",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Anatomy in FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) (Symptom Triad and Patient Education in Ovarian Cancer: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IIA (Extension to Uterus or Fallopian Tubes)",
    "expected_drugs": [
      "Mirvetuximab Soravtansine"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit anatomy criteria."
  },
  {
    "id": "Q099",
    "category": "Anatomy",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct anatomy approaches between FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) and FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) in Ovarian Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (Anatomy)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0006",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) (Anatomy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) vs FIGO Stage IIA (Extension to Uterus or Fallopian Tubes)",
    "expected_drugs": [
      "Paclitaxel",
      "Mirvetuximab Soravtansine",
      "Carboplatin"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within anatomy (n=2, 50% each)."
  },
  {
    "id": "Q100",
    "category": "Anatomy",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites), FIGO Stage IIA (Extension to Uterus or Fallopian Tubes), and FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) regarding anatomy in Ovarian Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-OVAR_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (Anatomy)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0006",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IIA (Extension to Uterus or Fallopian Tubes) (Maintenance PARP Inhibitor Monotherapy)"
      },
      {
        "chunk_id": "GYN-OVAR_01-P01-C0014",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IA (Tumor Limited to One Ovary, Capsule Intact, No Ascites) (First-Line Platinum-Based Chemotherapy and Regimens: Maintenance PARP Inhibitor Monotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Ovarian Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Niraparib",
      "Paclitaxel",
      "Mirvetuximab Soravtansine",
      "Carboplatin"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in anatomy (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q101",
    "category": "Side Effects",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (Side Effects)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary Side Effects guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of side effects protocol in Cervical Cancer."
  },
  {
    "id": "Q102",
    "category": "Side Effects",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under side effects, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for Side Effects in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit side effects criteria."
  },
  {
    "id": "Q103",
    "category": "Side Effects",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct side effects approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Side Effects)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Side Effects)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within side effects (n=2, 50% each)."
  },
  {
    "id": "Q104",
    "category": "Side Effects",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding side effects in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Side Effects)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in side effects (n=3, 34%/33%/33%)."
  },
  {
    "id": "Q105",
    "category": "General",
    "complexity": "Easy Single-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Single-Chunk",
    "question": "What is the recommended protocol concerning Cisplatin in FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) Cervical Cancer (General)?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 1.0,
        "role": "Primary General guidance for FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm)",
    "expected_drugs": [
      "Cisplatin"
    ],
    "clinical_rationale": "Direct single-chunk identification of general protocol in Cervical Cancer."
  },
  {
    "id": "Q106",
    "category": "General",
    "complexity": "Hard Single-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Single-Chunk",
    "question": "For a patient requiring nuanced consideration of Pembrolizumab under general, what clinical thresholds and dosing adjustments are mandated in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 1.0,
        "role": "Nuanced clinical criteria for General in FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Surgical Management of Early-Stage Invasive Carcinoma: Systemic Immunotherapy & Chemotherapy)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Pembrolizumab"
    ],
    "clinical_rationale": "Nuanced single-chunk query requiring semantic resolution of implicit general criteria."
  },
  {
    "id": "Q107",
    "category": "General",
    "complexity": "Easy Multi-Chunk",
    "difficulty": "Easy",
    "chunk_type": "Multi-Chunk",
    "question": "Compare the distinct general approaches between FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) and FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) in Cervical Cancer, highlighting key management differences.",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.5,
        "role": "Stage 1 baseline: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (General)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.5,
        "role": "Stage 2 comparative: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (General)"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) vs FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm)",
    "expected_drugs": [
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Direct side-by-side comparative analysis across two staging cohorts within general (n=2, 50% each)."
  },
  {
    "id": "Q108",
    "category": "General",
    "complexity": "Hard Multi-Chunk",
    "difficulty": "Hard",
    "chunk_type": "Multi-Chunk",
    "question": "How do initial evaluation, therapeutic intervention, and longitudinal follow-up coordinate across FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm), FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm), and FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) regarding general in Cervical Cancer?",
    "expected_chunks": [
      {
        "chunk_id": "GYN-CERV_01-P01-C0001",
        "weight": 0.34,
        "role": "Initial protocol phase: FIGO Stage IA1 (Microscopic Stromal Invasion < 3 mm) (General)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0002",
        "weight": 0.33,
        "role": "Intermediate intervention: FIGO Stage IA2 (Stromal Invasion 3 mm to < 5 mm) (Systemic Immunotherapy & Chemotherapy)"
      },
      {
        "chunk_id": "GYN-CERV_01-P01-C0003",
        "weight": 0.33,
        "role": "Longitudinal maintenance / follow-up: FIGO Stage IB1 (Invasive Carcinoma >= 5 mm to < 2 cm) (Definitive Chemoradiation in Locally Advanced Disease: Concurrent Chemoradiation (CCRT))"
      }
    ],
    "equivalent_chunks": [],
    "expected_cancer_type": "Cervical Cancer",
    "expected_stage": "Multistage Clinical Trajectory",
    "expected_drugs": [
      "Tisotumab Vedotin",
      "Cisplatin",
      "Pembrolizumab"
    ],
    "clinical_rationale": "Complex multi-hop clinical trajectory across 3 distinct guideline stages in general (n=3, 34%/33%/33%)."
  }
]

def get_all_benchmark_108_questions() -> List[Dict[str, Any]]:
    """Returns the immutable 108-question benchmark dataset."""
    return BENCHMARK_108_QUESTIONS

def get_question_108_by_id(question_id: str) -> Dict[str, Any]:
    """Retrieve benchmark question definition by ID."""
    for q in BENCHMARK_108_QUESTIONS:
        if q["id"].upper() == question_id.upper():
            return q
    raise KeyError(f"Question with ID '{question_id}' not found in 108-question dataset.")
