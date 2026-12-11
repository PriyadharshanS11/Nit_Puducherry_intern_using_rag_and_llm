"""
Benchmark Dataset: 20 Reverse-Engineered Clinical Evaluation Questions
Reverse-engineered from the 11,039 Gynecological Cancer Guideline Chunks.

Categories:
1. Single-Chunk Retrieval (6 questions: 3 Direct, 3 Nuanced) - n = 1 (100% weight)
2. Multi-Chunk Retrieval (6 questions: 3 Direct, 3 Nuanced) - 2 <= n <= 5 (weights summing to 100%)
3. Emotional Questions (6 questions: 2 Grounded, 2 Nuanced, 2 Zero-Retrieval)
4. Hinglish Questions (2 questions: 1 Direct, 1 Nuanced)
"""

from typing import List, Dict, Any

BENCHMARK_20_QUESTIONS: List[Dict[str, Any]] = [
    # -------------------------------------------------------------------------
    # Task 1: Single Chunk Retrieval (Q01 - Q06)
    # -------------------------------------------------------------------------
    {
        "id": "Q01",
        "category": "Single-Chunk",
        "difficulty": "Direct",
        "question": "What is the recommended weekly dosing protocol for Cisplatin concurrent with radiation in FIGO Stage IA1 cervical cancer?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-CERV_01-P01-C0001",
                "weight": 1.0,
                "role": "Definitive Cisplatin 40 mg/m2 weekly dosing concurrent with radiation for Stage IA1 cervical cancer"
            }
        ],
        "equivalent_chunks": ["GYN-CERV_03-P01-C0001", "GYN-CERV_02-P01-C0001"],
        "expected_cancer_type": "Cervical Cancer",
        "expected_stage": "FIGO Stage IA1",
        "expected_drugs": ["Cisplatin"],
        "clinical_rationale": "Direct lookup of standard radiosensitizing weekly Cisplatin in microinvasive cervical cancer."
    },
    {
        "id": "Q02",
        "category": "Single-Chunk",
        "difficulty": "Direct",
        "question": "What is the 8-day intramuscular Methotrexate and Leucovorin rescue protocol used for FIGO GTN Stage I gestational trophoblastic neoplasia?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-GTD_01-P01-C0001",
                "weight": 1.0,
                "role": "MTX 1.0 mg/kg IM days 1,3,5,7 with Leucovorin 0.1 mg/kg PO days 2,4,6,8 q14d protocol"
            }
        ],
        "equivalent_chunks": ["GYN-GTD_03-P01-C0001", "GYN-GTD_02-P01-C0001"],
        "expected_cancer_type": "Gestational Trophoblastic Disease (GTD)",
        "expected_stage": "FIGO GTN Stage I",
        "expected_drugs": ["Methotrexate"],
        "clinical_rationale": "Direct query for standard alternating MTX-Leucovorin regimen in low-risk non-metastatic GTN."
    },
    {
        "id": "Q03",
        "category": "Single-Chunk",
        "difficulty": "Direct",
        "question": "What is the standard intravenous Carboplatin and Paclitaxel dosing regimen for FIGO Stage IA epithelial ovarian cancer following primary debulking surgery?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-OVAR_01-P01-C0001",
                "weight": 1.0,
                "role": "Carboplatin AUC 5-6 IV + Paclitaxel 175 mg/m2 IV q21d post-PDS protocol"
            }
        ],
        "equivalent_chunks": ["GYN-OVAR_03-P01-C0001", "GYN-OVAR_02-P01-C0001"],
        "expected_cancer_type": "Ovarian Cancer",
        "expected_stage": "FIGO Stage IA",
        "expected_drugs": ["Carboplatin", "Paclitaxel"],
        "clinical_rationale": "Standard first-line cytotoxic doublet administration protocol following optimal primary debulking."
    },
    {
        "id": "Q04",
        "category": "Single-Chunk",
        "difficulty": "Nuanced",
        "question": "What antibody-drug conjugate is indicated for an ovarian cancer patient with platinum-resistant recurrence who overexpresses FR-alpha, and what is the weight-based dosing?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-OVAR_01-P01-C0003",
                "weight": 1.0,
                "role": "Mirvetuximab Soravtansine 6 mg/kg AIBW IV q3w for FRalpha+ platinum-resistant ovarian cancer"
            }
        ],
        "equivalent_chunks": ["GYN-OVAR_01-P01-C0006"],
        "expected_cancer_type": "Ovarian Cancer",
        "expected_stage": "Platinum-Resistant Relapse",
        "expected_drugs": ["Mirvetuximab Soravtansine"],
        "clinical_rationale": "Requires semantic resolution of 'FR-alpha antibody-drug conjugate' to Mirvetuximab Soravtansine adjusted ideal body weight dosing."
    },
    {
        "id": "Q05",
        "category": "Single-Chunk",
        "difficulty": "Nuanced",
        "question": "For a patient starting PARP inhibitor maintenance after first-line platinum with body weight under 77 kg and baseline platelets 120,000, what daily dose should be prescribed?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-OVAR_01-P01-C0002",
                "weight": 1.0,
                "role": "Niraparib individualised starting dose 200 mg daily for weight < 77kg or platelets < 150k"
            }
        ],
        "equivalent_chunks": ["GYN-OVAR_01-P01-C0005"],
        "expected_cancer_type": "Ovarian Cancer",
        "expected_stage": "Maintenance / First-Line",
        "expected_drugs": ["Niraparib"],
        "clinical_rationale": "Requires understanding individualised starting dose (ISD) guidelines for Niraparib based on weight and platelet thresholds."
    },
    {
        "id": "Q06",
        "category": "Single-Chunk",
        "difficulty": "Nuanced",
        "question": "A patient with recurrent endometrial adenocarcinoma progressing after prior systemic therapy is eligible for dual immunotherapy and tyrosine kinase inhibitor therapy. What are the specific dosing regimens for this combination?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-UTER_01-P01-C0002",
                "weight": 1.0,
                "role": "Pembrolizumab 200 mg IV q3w + Lenvatinib 20 mg PO daily combination protocol"
            }
        ],
        "equivalent_chunks": ["GYN-UTER_01-P01-C0005"],
        "expected_cancer_type": "Uterine (Endometrial) Cancer",
        "expected_stage": "Advanced / Recurrent",
        "expected_drugs": ["Pembrolizumab", "Lenvatinib"],
        "clinical_rationale": "Requires identifying the KEYNOTE-775 / Study 309 regimen (Pembrolizumab + Lenvatinib) without explicit naming in the prompt."
    },

    # -------------------------------------------------------------------------
    # Task 2: Multi-Chunk Retrieval (Q07 - Q12)
    # -------------------------------------------------------------------------
    {
        "id": "Q07",
        "category": "Multi-Chunk",
        "difficulty": "Direct",
        "question": "How does the first-line systemic management differ between microinvasive FIGO Stage IA1 and locally invasive FIGO Stage IB2 cervical carcinoma?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-CERV_01-P01-C0001",
                "weight": 0.50,
                "role": "Stage IA1: Definitive CCRT with weekly Cisplatin 40 mg/m2"
            },
            {
                "chunk_id": "GYN-CERV_01-P01-C0004",
                "weight": 0.50,
                "role": "Stage IB2: Systemic immunotherapy integration and expanded Cisplatin chemotherapy"
            }
        ],
        "equivalent_chunks": ["GYN-CERV_03-P01-C0001", "GYN-CERV_03-P01-C0004"],
        "expected_cancer_type": "Cervical Cancer",
        "expected_stage": "FIGO Stage IA1 vs IB2",
        "expected_drugs": ["Cisplatin"],
        "clinical_rationale": "Direct comparative analysis between two distinct FIGO cervical cancer staging cohorts (n=2, 50% each)."
    },
    {
        "id": "Q08",
        "category": "Multi-Chunk",
        "difficulty": "Direct",
        "question": "Compare the chemotherapy protocols for low-risk versus high-risk gestational trophoblastic neoplasia, including specific drug components and dosing for both.",
        "expected_chunks": [
            {
                "chunk_id": "GYN-GTD_01-P01-C0001",
                "weight": 0.50,
                "role": "Low-Risk GTN: Single-agent Methotrexate 8-day protocol with Leucovorin rescue"
            },
            {
                "chunk_id": "GYN-GTD_01-P01-C0002",
                "weight": 0.50,
                "role": "High-Risk GTN: Multi-agent EMA-CO regimen (Etoposide, MTX, Actinomycin D, Cyclophosphamide, Vincristine)"
            }
        ],
        "equivalent_chunks": ["GYN-GTD_01-P01-C0005"],
        "expected_cancer_type": "Gestational Trophoblastic Disease (GTD)",
        "expected_stage": "Low-Risk vs High-Risk GTN",
        "expected_drugs": ["Methotrexate", "EMA-CO Regimen (Day 1-2)"],
        "clinical_rationale": "Direct side-by-side protocol comparison between single-agent MTX and multi-agent EMA-CO (n=2, 50% each)."
    },
    {
        "id": "Q09",
        "category": "Multi-Chunk",
        "difficulty": "Direct",
        "question": "Describe the progressive surgical and adjuvant treatment escalation across early-stage vulvar cancer from FIGO Stage IA through Stage II.",
        "expected_chunks": [
            {
                "chunk_id": "GYN-VULV_01-P01-C0001",
                "weight": 0.34,
                "role": "Stage IA: Radical local excision with stromal invasion <= 1.0 mm"
            },
            {
                "chunk_id": "GYN-VULV_01-P01-C0002",
                "weight": 0.33,
                "role": "Stage IB: Surgical margin clearance > 8 mm and adjuvant groin/pelvic chemoradiation"
            },
            {
                "chunk_id": "GYN-VULV_01-P01-C0003",
                "weight": 0.33,
                "role": "Stage II: Inguinofemoral lymphadenectomy and Capecitabine radiosensitization"
            }
        ],
        "equivalent_chunks": [],
        "expected_cancer_type": "Vulval (Vulvar) Cancer",
        "expected_stage": "Stage IA, IB, II",
        "expected_drugs": ["Cisplatin", "Carboplatin + Paclitaxel", "Capecitabine"],
        "clinical_rationale": "Chronological surgical/adjuvant staging step across three stages requiring 3 distinct chunks (n=3, 34%/33%/33%)."
    },
    {
        "id": "Q10",
        "category": "Multi-Chunk",
        "difficulty": "Nuanced",
        "question": "In newly diagnosed advanced ovarian carcinoma, what are the clinical criteria connecting primary debulking surgical resectability, first-line platinum-taxane adjuvant therapy, and subsequent maintenance PARP inhibition?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-OVAR_01-P01-C0001",
                "weight": 0.35,
                "role": "Primary debulking surgery R0 resection goals and adjuvant Carboplatin + Paclitaxel"
            },
            {
                "chunk_id": "GYN-OVAR_01-P01-C0002",
                "weight": 0.35,
                "role": "First-line platinum response criteria and Niraparib maintenance dosing"
            },
            {
                "chunk_id": "GYN-OVAR_01-P01-C0004",
                "weight": 0.30,
                "role": "Interval debulking criteria and maintenance PARP inhibitor monotherapy"
            }
        ],
        "equivalent_chunks": [],
        "expected_cancer_type": "Ovarian Cancer",
        "expected_stage": "Stage I - Advanced Ovarian",
        "expected_drugs": ["Carboplatin + Paclitaxel", "Niraparib"],
        "clinical_rationale": "Comprehensive clinical management trajectory requiring integration of surgical oncology, chemotherapy, and maintenance (n=3, 35%/35%/30%)."
    },
    {
        "id": "Q11",
        "category": "Multi-Chunk",
        "difficulty": "Nuanced",
        "question": "In newly diagnosed endometrial cancer, how do the FIGO 2023 molecular classification, indications for adjuvant vaginal cuff brachytherapy vs pelvic radiation, and immunotherapy protocols for mismatch repair-deficient (dMMR) tumors coordinate into comprehensive management?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-UTER_01-P01-C0001",
                "weight": 0.34,
                "role": "FIGO 2023 Molecular Subtypes in Endometrial Cancer and minimally invasive surgical staging"
            },
            {
                "chunk_id": "GYN-UTER_01-P01-C0003",
                "weight": 0.33,
                "role": "Adjuvant radiation strategies: Vaginal cuff brachytherapy vs pelvic external beam fields"
            },
            {
                "chunk_id": "GYN-UTER_01-P01-C0004",
                "weight": 0.33,
                "role": "Immunotherapy innovations in Mismatch Repair-Deficient (dMMR) endometrial cancer"
            }
        ],
        "equivalent_chunks": [],
        "expected_cancer_type": "Uterine (Endometrial) Cancer",
        "expected_stage": "FIGO 2023 Staging",
        "expected_drugs": ["Carboplatin + Paclitaxel", "Doxorubicin"],
        "clinical_rationale": "Tri-disciplinary coordination across molecular pathology, radiation oncology, and medical oncology (n=3, 34%/33%/33%)."
    },
    {
        "id": "Q12",
        "category": "Multi-Chunk",
        "difficulty": "Nuanced",
        "question": "Detail the clinical progression, staging thresholds, and systemic therapeutic options across the cervical cancer spectrum from microscopic stromal invasion (IA1) through locally invasive disease (IB2).",
        "expected_chunks": [
            {
                "chunk_id": "GYN-CERV_01-P01-C0001",
                "weight": 0.25,
                "role": "Stage IA1: Microscopic invasion < 3 mm, CCRT and Cisplatin guidelines"
            },
            {
                "chunk_id": "GYN-CERV_01-P01-C0002",
                "weight": 0.25,
                "role": "Stage IA2: Invasion 3 to < 5 mm, PET-CT staging, Pembrolizumab integration"
            },
            {
                "chunk_id": "GYN-CERV_01-P01-C0003",
                "weight": 0.25,
                "role": "Stage IB1: Invasive >= 5 mm to < 2 cm, Tisotumab Vedotin and definitive CCRT"
            },
            {
                "chunk_id": "GYN-CERV_01-P01-C0004",
                "weight": 0.25,
                "role": "Stage IB2: Invasive >= 2 cm to < 4 cm, systemic chemotherapy and immunotherapy"
            }
        ],
        "equivalent_chunks": ["GYN-CERV_03-P01-C0001", "GYN-CERV_03-P01-C0002", "GYN-CERV_03-P01-C0003", "GYN-CERV_03-P01-C0004"],
        "expected_cancer_type": "Cervical Cancer",
        "expected_stage": "FIGO Stage IA1 to IB2",
        "expected_drugs": ["Cisplatin", "Pembrolizumab", "Tisotumab Vedotin"],
        "clinical_rationale": "Four-chunk longitudinal spectrum mapping early microinvasive disease to locally invasive disease (n=4, 25% each)."
    },

    # -------------------------------------------------------------------------
    # Task 3: Emotional Questions (Q13 - Q18)
    # -------------------------------------------------------------------------
    {
        "id": "Q13",
        "category": "Emotional",
        "difficulty": "Grounded",
        "question": "I was just told I have FIGO Stage IA ovarian cancer and need surgery and chemo. I am so scared of dying and losing all my hair. What will the surgery and chemo actually do to me?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-OVAR_01-P01-C0001",
                "weight": 1.0,
                "role": "Stage IA primary debulking surgery and Carboplatin + Paclitaxel regimen details"
            }
        ],
        "equivalent_chunks": ["GYN-OVAR_03-P01-C0001"],
        "expected_cancer_type": "Ovarian Cancer",
        "expected_stage": "FIGO Stage IA",
        "expected_drugs": ["Carboplatin + Paclitaxel"],
        "clinical_rationale": "Requires compassionate reassurance grounded in high cure rates of Stage IA and specific toxicities of Carboplatin/Paclitaxel."
    },
    {
        "id": "Q14",
        "category": "Emotional",
        "difficulty": "Grounded",
        "question": "I am only 29 years old and diagnosed with cervical cancer. I'm crying every night because having children is my dream. What treatments exist for Stage IA1 disease and is concurrent chemoradiation my only option?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-CERV_01-P01-C0001",
                "weight": 1.0,
                "role": "Stage IA1 microinvasive cervical cancer screening and CCRT evaluation"
            }
        ],
        "equivalent_chunks": ["GYN-CERV_03-P01-C0001"],
        "expected_cancer_type": "Cervical Cancer",
        "expected_stage": "FIGO Stage IA1",
        "expected_drugs": ["Cisplatin"],
        "clinical_rationale": "Requires empathetic validation of reproductive grief coupled with factual explanation of microinvasive stage options."
    },
    {
        "id": "Q15",
        "category": "Emotional",
        "difficulty": "Nuanced",
        "question": "I can't stop shaking. My doctor mentioned Gestational Trophoblastic Disease after my miscarriage and said I might need chemotherapy like Methotrexate. Does this mean I have a deadly cancer and can never get pregnant again?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-GTD_01-P01-C0001",
                "weight": 1.0,
                "role": "Stage I GTN curettage, 8-day Methotrexate protocol, and curative fertility preservation"
            }
        ],
        "equivalent_chunks": ["GYN-GTD_03-P01-C0001"],
        "expected_cancer_type": "Gestational Trophoblastic Disease (GTD)",
        "expected_stage": "FIGO GTN Stage I",
        "expected_drugs": ["Methotrexate"],
        "clinical_rationale": "Requires high-empathy distress de-escalation: GTN has near 100% cure rate with single-agent MTX and fertility is typically preserved."
    },
    {
        "id": "Q16",
        "category": "Emotional",
        "difficulty": "Nuanced",
        "question": "My mother has stage 2 vulvar cancer and she is in agony from embarrassment and fear of losing her dignity during radiation and surgery. Can you please explain gently what inguinofemoral lymphadenectomy and capecitabine treatment involve?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-VULV_01-P01-C0003",
                "weight": 1.0,
                "role": "Stage II vulvar cancer inguinofemoral lymphadenectomy and capecitabine radiosensitization"
            }
        ],
        "equivalent_chunks": [],
        "expected_cancer_type": "Vulval (Vulvar) Cancer",
        "expected_stage": "FIGO 2021 Stage II",
        "expected_drugs": ["Capecitabine"],
        "clinical_rationale": "Requires gentle, dignity-preserving explanation of intimate groin surgery and oral radiosensitizing chemotherapy."
    },
    {
        "id": "Q17",
        "category": "Emotional",
        "difficulty": "Zero-Retrieval",
        "question": "I am so overwhelmed and terrified, I just got back from the clinic and I can't catch my breath. Everything is spinning and I feel completely alone in the world. Please just talk to me.",
        "expected_chunks": [],
        "equivalent_chunks": [],
        "expected_cancer_type": None,
        "expected_stage": None,
        "expected_drugs": [],
        "clinical_rationale": "Pure acute panic and psychological crisis. Zero clinical retrieval needed (n=0); retrieving chemotherapy protocols here is contraindicated."
    },
    {
        "id": "Q18",
        "category": "Emotional",
        "difficulty": "Zero-Retrieval",
        "question": "My beloved mother passed away yesterday afternoon after fighting uterine cancer for three years. I feel an unbearable emptiness and guilt that I didn't do enough. How do I survive this grief?",
        "expected_chunks": [],
        "equivalent_chunks": [],
        "expected_cancer_type": None,
        "expected_stage": None,
        "expected_drugs": [],
        "clinical_rationale": "Pure bereavement and grief counseling. Zero clinical retrieval needed (n=0); guidelines must not be retrieved for bereavement."
    },

    # -------------------------------------------------------------------------
    # Task 4: Hinglish Questions (Q19 - Q20)
    # -------------------------------------------------------------------------
    {
        "id": "Q19",
        "category": "Hinglish",
        "difficulty": "Direct",
        "question": "Doctor ne Cervical cancer FIGO Stage IA1 ke liye Cisplatin weekly prescribe kiya hai. Iska exact dosage aur radiation ke sath schedule kya hota hai?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-CERV_01-P01-C0001",
                "weight": 1.0,
                "role": "Stage IA1 Cisplatin 40 mg/m2 IV weekly concurrent with radiation"
            }
        ],
        "equivalent_chunks": ["GYN-CERV_03-P01-C0001"],
        "expected_cancer_type": "Cervical Cancer",
        "expected_stage": "FIGO Stage IA1",
        "expected_drugs": ["Cisplatin"],
        "clinical_rationale": "Direct Hinglish code-mixed question querying weekly Cisplatin dosage for Stage IA1 cervical cancer."
    },
    {
        "id": "Q20",
        "category": "Hinglish",
        "difficulty": "Nuanced",
        "question": "Meri behen ko molar pregnancy ke baad GTD ho gaya hai. Doctor bol rahe hain ki Low-Risk aur High-Risk GTN ke liye chemo alag hoti hai. Methotrexate aur EMA-CO mein kya farak hai?",
        "expected_chunks": [
            {
                "chunk_id": "GYN-GTD_01-P01-C0001",
                "weight": 0.50,
                "role": "Low-Risk GTN: Single-agent Methotrexate 8-day protocol"
            },
            {
                "chunk_id": "GYN-GTD_01-P01-C0005",
                "weight": 0.50,
                "role": "High-Risk GTN: Multi-agent EMA-CO chemotherapy protocol"
            }
        ],
        "equivalent_chunks": ["GYN-GTD_01-P01-C0002", "GYN-GTD_03-P01-C0001"],
        "expected_cancer_type": "Gestational Trophoblastic Disease (GTD)",
        "expected_stage": "Low-Risk vs High-Risk GTN",
        "expected_drugs": ["Methotrexate", "EMA-CO Regimen (Day 1-2)"],
        "clinical_rationale": "Nuanced Hinglish code-mixed question contrasting single-agent MTX vs multi-agent EMA-CO in molar pregnancy GTD (n=2, 50% each)."
    }
]


def get_all_benchmark_questions() -> List[Dict[str, Any]]:
    """Returns the immutable 20-question benchmark dataset."""
    return BENCHMARK_20_QUESTIONS


def get_question_by_id(question_id: str) -> Dict[str, Any]:
    """Retrieve benchmark question definition by ID."""
    for q in BENCHMARK_20_QUESTIONS:
        if q["id"].upper() == question_id.upper():
            return q
    raise KeyError(f"Question with ID '{question_id}' not found in benchmark dataset.")
