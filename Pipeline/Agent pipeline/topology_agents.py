"""
Agent Topology Comparison Module:
1-Agent (Monolithic Big Prompt) vs. Few-Agent (4 Categorical Clusters) vs. 11-Agent (1 Specialist per Clinical Category)

All three topologies use the SAME LLM (Ollama llama3.2:3b) and receive the SAME locked
Vanilla RL retrieved evidence chunks, isolating the effect of prompt & agent splitting.
"""

import os
import re
import time
import logging
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Tuple, Any
import requests

CATEGORY_REGEX_PATTERNS = {
    "treatment": [
        r"\btreat(ing|ment|ed|s)?\b", r"\btherap(y|ies|eutic)\b", r"\bchemo(therapy)?\b",
        r"\bradiotherap(y|ies)\b", r"\bradiation\b", r"\bsurg(ery|ical|eon|eries)\b",
        r"\bresect(ion|ed|ing|ability)?\b", r"\bexcis(ion|ed|ing)?\b", r"\bmastectom(y|ies)\b",
        r"\bregimen(s)?\b", r"\bcure(s|d|ative)?\b", r"\bpalliat(ive|ion|e|ed|ing)?\b",
        r"\bneoadjuvant\b", r"\badjuvant\b", r"\bdrug(s)?\b", r"\bdose(s)?\b", r"\bdosage(s)?\b",
        r"\bmaintenance\b", r"\binhibitor(s)?\b", r"\btarget(ed|ing)?\b", r"\bimmunotherap(y|ies)\b",
        r"\borchiectom(y|ies)\b", r"\bflot\b", r"\bvac\b", r"\br-chop\b", r"\br-fc\b", r"\bema-co\b",
        r"\bpostpone(d|ment)?\b", r"\blocal(ized)? therapy\b", r"\bconsolidation\b"
    ],
    "diagnosis": [
        r"\bdiagnos(is|tic|ed|e|ing)?\b", r"\bsymptom(s|atic)?\b", r"\bpresent(ing|ation|s|ed)?\b",
        r"\bsign(s)?\b", r"\babcde(s)?\b", r"\btriad\b", r"\blesion(s)?\b", r"\bpain\b",
        r"\bparalysis\b", r"\bpancoast\b", r"\bparaneoplastic\b", r"\bmyasthenia\b", r"\bhematemesis\b",
        r"\bmelena\b", r"\bmass(es)?\b", r"\bplaques\b", r"\bleukoplakia\b", r"\bheadache(s)?\b",
        r"\bhematuria\b", r"\bparotid\b", r"\banatom(y|ical|ic)\b", r"\bdivisions?\b",
        r"\bfeatures?\b", r"\bphysical sign\b"
    ],
    "biomarker": [
        r"\bbiomarker(s)?\b", r"\bmarker(s)?\b", r"\bgene(s)?\b", r"\bmutation(s)?\b",
        r"\breceptor(s)?\b", r"\bc-kit\b", r"\bbrca(1|2)?\b", r"\bca-?125\b", r"\bcea\b",
        r"\bpsa\b", r"\bher2(/neu)?\b", r"\bpd-l1\b", r"\begfr\b", r"\bbraf(\s*v600)?\b",
        r"\bp53\b", r"\btp53\b", r"\bret\b", r"\bn-myc\b", r"\bmycn\b", r"\bbcr/abl\b",
        r"\bchromosome(s)?\b", r"\btranslocation(s)?\b", r"\bamplif(ication|ied)?\b", r"\ballele(s)?\b",
        r"\bphiladelphia\b", r"\bhep-par-1\b", r"\bs100\b", r"\bsox10\b", r"\bca\s*19-9\b",
        r"\bca\s*27\.29\b", r"\bca\s*15-3\b"
    ],
    "staging": [
        r"\bstage(s|d|ing)?\b", r"\btnm\b", r"\bajcc\b", r"\bfigo\b", r"\bgroup\s+[i|v|x]+\b",
        r"\breese-ellsworth\b", r"\bextent\b", r"\blymph node\b", r"\bdiameter\b", r"\bsize\b",
        r"\bclassification\b"
    ],
    "prognosis": [
        r"\bprognos(is|tic)?\b", r"\bsurviv(al|e|ing|or)?\b", r"\b5-year\b", r"\brecurren(ce|t)?\b",
        r"\bdeath\b", r"\boutcome(s)?\b", r"\bworse\b", r"\bbetter\b", r"\bdisease free survival\b",
        r"\bdfs\b", r"\bdisease-free interval\b", r"\bdfi\b", r"\bweight loss\b", r"\bglasgow\b",
        r"\bgrave\b", r"\bpredictor(s)?\b"
    ],
    "epidemiology": [
        r"\brisk factor(s)?\b", r"\bcause(s|d|ing)?\b", r"\binciden(ce|t)?\b", r"\bratio\b",
        r"\bepidemiolog(y|ic|ical)?\b", r"\bdiet(ary)?\b", r"\btobacco\b", r"\balcohol\b",
        r"\bsmoking\b", r"\basbestos\b", r"\bvirus\b", r"\bebv\b", r"\bhpv\b",
        r"\bprevalen(ce|t)?\b", r"\brate(s)?\b", r"\benvironment(al)?\b", r"\bexposure(s)?\b",
        r"\bdisparit(y|ies)\b", r"\blmic(s)?\b", r"\bxeroderma\b", r"\bcongenital\b",
        r"\bwho goal\b", r"\beliminat(ing|ion)?\b"
    ],
    "investigation": [
        r"\bimag(ing|e)?\b", r"\bmri\b", r"\bct\s*(scan)?\b", r"\bultrasound\b", r"\bultrasonograph(y)?\b",
        r"\bpet(-ct)?\b", r"\bbiops(y|ies)\b", r"\bcolonoscop(y|ies)\b", r"\bradiograph\b",
        r"\bliquid biopsy\b", r"\bscreening\b", r"\btest(s|ing)?\b", r"\bendorectal\b",
        r"\bevaluation\b", r"\bplain films\b", r"\bradiographic\b"
    ],
    "pathology": [
        r"\bpatholog(y|ical|ic)?\b", r"\bhistolog(y|ic|ical)?\b", r"\bdifferentiat(ion|ed)?\b",
        r"\bgrade(s|d)?\b", r"\bfuhrman\b", r"\bsarcomatous\b", r"\bkrukenberg\b",
        r"\blcis\b", r"\bcis\b", r"\boncocytoma\b", r"\bnecrosis\b", r"\bmitotic\b"
    ],
    "mechanism": [
        r"\bmechanism(s)?\b", r"\bpathogenesis\b", r"\bmolecular\b", r"\bdna\b",
        r"\btelomerase\b", r"\bcheckpoint(s)?\b", r"\bcarcinogenesis\b", r"\bsporadic\b",
        r"\balkylating\b", r"\bapoptosis\b", r"\bt cell(s)?\b", r"\bimmortal(ity)?\b"
    ],
    "side_effects": [
        r"\bside effect(s)?\b", r"\badverse\b", r"\btoxicit(y|ies)\b", r"\btoxic\b",
        r"\bcomplication(s)?\b", r"\blate effect(s)?\b", r"\bfrey syndrome\b",
        r"\birae(s)?\b", r"\bcolitis\b", r"\bhypothyroidism\b", r"\bcritical organs?\b"
    ],
    "general": [
        r"\bgeneral\b", r"\bobjective(s)?\b", r"\bguideline(s)?\b", r"\bdefinition\b",
        r"\boverview\b", r"\bwho\b", r"\basco\b", r"\bnccn\b", r"\bicmr\b", r"\baya\b",
        r"\badvance directive\b", r"\bdistress\b", r"\bwhat is\b"
    ]
}

logger = logging.getLogger("TopologyAgents")

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_SYSTEM_PROMPT_FILE = os.path.join(PROJECT_ROOT, "system prompt.txt")

# The 11 core clinical categories from laqa.py
CATEGORIES_11: List[str] = [
    "treatment",
    "diagnosis",
    "biomarker",
    "staging",
    "prognosis",
    "epidemiology",
    "investigation",
    "pathology",
    "mechanism",
    "side_effects",
    "general",
]

# Few-Agent grouping: 4 clinical domain clusters covering the 11 categories
FEW_CLUSTERS: Dict[str, Dict[str, Any]] = {
    "diagnosis_staging": {
        "name": "Diagnosis, Staging & Workup Cluster Agent",
        "categories": ["diagnosis", "staging", "investigation"],
        "focus": "diagnostic criteria, initial workup/imaging/biopsy, and FIGO/TNM staging boundaries.",
    },
    "treatment_safety": {
        "name": "Treatment & Toxicity Cluster Agent",
        "categories": ["treatment", "side_effects"],
        "focus": "therapeutic modalities, chemotherapy/radiation/surgical regimens, dosages, and adverse-event mitigation.",
    },
    "molecular_pathology": {
        "name": "Molecular, Biomarker & Pathology Cluster Agent",
        "categories": ["biomarker", "pathology", "mechanism"],
        "focus": "histopathology, molecular subtypes, biomarkers (BRCA, HRD, PD-L1, CA-125), and pathogenesis.",
    },
    "epidemiology_prognosis_general": {
        "name": "Epidemiology, Prognosis & Supportive Care Cluster Agent",
        "categories": ["epidemiology", "prognosis", "general"],
        "focus": "incidence/risk trends, survival/prognostic stratification, prevention, recovery, and patient guidance.",
    },
}

# Maps the 27-taxonomy / benchmark categories into the 11 core categories
TAXONOMY_27_TO_11: Dict[str, str] = {
    "Symptoms": "diagnosis",
    "Prevention": "general",
    "Diagnosis": "diagnosis",
    "Staging": "staging",
    "Treatment": "treatment",
    "Medications": "treatment",
    "Management": "side_effects",
    "Genetics": "biomarker",
    "Recovery": "general",
    "Support": "general",
    "Epidemiology": "epidemiology",
    "Pathology": "pathology",
    "Classification": "pathology",
    "Prognosis": "prognosis",
    "Risk Factors": "epidemiology",
    "Histology": "pathology",
    "Screening": "investigation",
    "Biomarkers": "biomarker",
    "Surgical Findings": "treatment",
    "Clinical Trials": "treatment",
    "Recurrence": "prognosis",
    "Survival Statistics": "prognosis",
    "Imaging Findings": "investigation",
    "Molecular Mechanisms": "mechanism",
    "Anatomy": "staging",
    "Side Effects": "side_effects",
    "General": "general",
}

# Category-specific behavioral rules & adherence cues for the 11 categories
CATEGORY_SPECIFICATIONS: Dict[str, Dict[str, Any]] = {
    "treatment": {
        "title": "Treatment & Regimen Specialist",
        "rule": (
            "Specify the exact therapeutic modality (surgery, CCRT, systemic chemo, immunotherapy, or PARP maintenance), "
            "named drugs/regimens, dosing/schedule if in evidence, and clinical setting."
        ),
        "cues": [r"\b(chemotherapy|radiation|chemoradiation|ccrt|surgery|hysterectomy|resection|regimen|mg/m2|auc|dose|dosing|maintenance|immunotherapy|brachytherapy)\b"],
    },
    "diagnosis": {
        "title": "Clinical Diagnosis Specialist",
        "rule": (
            "Highlight presenting symptoms, diagnostic criteria, physical/pelvic exam findings, and confirmatory diagnostic steps."
        ),
        "cues": [r"\b(diagnos|symptom|present|criteria|confirm|exam|bleeding|discharge|pain|workup)\b"],
    },
    "biomarker": {
        "title": "Biomarker & Genetics Specialist",
        "rule": (
            "Identify the specific molecular marker or gene (e.g., BRCA1/2, HRD, PD-L1, MMR/MSI, FR-alpha, CA-125, POLE), "
            "its testing threshold/status, and its clinical or therapeutic implication."
        ),
        "cues": [r"\b(biomarker|brca|hrd|pd-l1|mmr|msi|pole|ca-125|he4|fr-alpha|her2|mutation|expression|testing)\b"],
    },
    "staging": {
        "title": "FIGO & TNM Staging Specialist",
        "rule": (
            "State exact FIGO/TNM stage definitions, anatomical boundaries (e.g., stromal invasion, parametrial/vaginal/nodal involvement), and stage-specific extent."
        ),
        "cues": [r"\b(figo|tnm|stage\s*[ivx1-4]|invasion|parametrium|nodal|lymph node|metastasis|confined|extent)\b"],
    },
    "prognosis": {
        "title": "Prognosis & Survival Specialist",
        "rule": (
            "Report survival metrics (OS, PFS, DFS, 5-year survival), recurrence risk factors, and prognostic stratification grounded in the evidence."
        ),
        "cues": [r"\b(prognos|survival|os|pfs|dfs|recurrence|relapse|risk|mortality|outcome)\b"],
    },
    "epidemiology": {
        "title": "Epidemiology & Risk Specialist",
        "rule": (
            "Present incidence, prevalence, demographic distribution, etiologic drivers (e.g., HPV), and modifiable or hereditary risk factors."
        ),
        "cues": [r"\b(incidence|prevalence|epidemiolog|risk factor|hpv|demographic|population|mortality|etiology)\b"],
    },
    "investigation": {
        "title": "Diagnostic Investigation & Screening Specialist",
        "rule": (
            "Detail the indicated imaging (MRI, CT, PET-CT, TVUS), screening interval/test (Pap, hr-HPV cotesting), or biopsy procedure and its role."
        ),
        "cues": [r"\b(mri|ct|pet|ultrasound|tvus|biopsy|screening|pap|hpv|cytology|colposcopy|imaging|interval)\b"],
    },
    "pathology": {
        "title": "Pathology & Histology Specialist",
        "rule": (
            "Describe histological subtypes (squamous, adenocarcinoma, serous, endometrioid, clear cell), tumor grade, margins, and microscopic features."
        ),
        "cues": [r"\b(histolog|patholog|grade|squamous|adenocarcinoma|serous|endometrioid|clear cell|mucinous|margin|microscopic)\b"],
    },
    "mechanism": {
        "title": "Molecular Mechanism Specialist",
        "rule": (
            "Explain the biological pathway, mechanism of action (e.g., PARP trapping, synthetic lethality, checkpoint inhibition), or carcinogenesis process."
        ),
        "cues": [r"\b(mechanism|pathway|pathogenesis|synthetic lethality|dna|checkpoint|inhibition|parp|angiogenesis|carcinogenesis)\b"],
    },
    "side_effects": {
        "title": "Toxicity & Adverse-Event Management Specialist",
        "rule": (
            "List specific adverse events/toxicities, monitoring parameters, and concrete mitigation/supportive measures (e.g., G-CSF, antiemetics, dose reduction)."
        ),
        "cues": [r"\b(toxicit|adverse|side effect|neuropathy|neutropenia|nausea|nephrotoxic|monitoring|mitigat|dose reduction|supportive|g-csf|antiemetic)\b"],
    },
    "general": {
        "title": "General Oncology & Patient Guidance Specialist",
        "rule": (
            "Provide clear, empathetic, patient-accessible clinical guidance, prevention/survivorship context, and supportive care framing."
        ),
        "cues": [r"\b(guideline|prevent|survivorship|supportive|counsel|care|recommend|consult|overview)\b"],
    },
}

SHARED_GROUNDING_HEADER = (
    "You are a clinical gynecologic oncology assistant.\n"
    "CORE GROUNDING & EMPATHY RULES:\n"
    "1. Use ONLY the provided retrieved evidence chunks. Never invent drugs, dosages, stages, or citations.\n"
    "2. Cite supporting facts inline using [Doc: <source_document>, Page: <source_page>].\n"
    "3. If evidence is insufficient for part of the question, state that clearly.\n"
    "4. Write in a warm, clear, empathetic, patient-respectful clinical tone (avoid cold robotic dumps) and end with a brief reminder to consult an oncologist."
)


def build_monolithic_system_prompt() -> str:
    """1-Agent: Single large system prompt encoding behavioral rules for all 11 clinical categories."""
    blocks = [SHARED_GROUNDING_HEADER, "\nCATEGORY-SPECIFIC BEHAVIORAL RULES (apply whichever category matches the question):"]
    for idx, cat in enumerate(CATEGORIES_11, 1):
        spec = CATEGORY_SPECIFICATIONS[cat]
        blocks.append(f"{idx}. [{cat.upper()}] {spec['rule']}")
    return "\n".join(blocks)


def build_cluster_system_prompt(cluster_key: str) -> str:
    """Few-Agent: Focused system prompt for one of the 4 clinical domain clusters."""
    cluster = FEW_CLUSTERS[cluster_key]
    blocks = [
        SHARED_GROUNDING_HEADER,
        f"\nYOUR ROLE: {cluster['name']} (focusing on {cluster['focus']})",
        "ACTIVE CATEGORY RULES:",
    ]
    for cat in cluster["categories"]:
        blocks.append(f"- [{cat.upper()}] {CATEGORY_SPECIFICATIONS[cat]['rule']}")
    return "\n".join(blocks)


def build_specialist_system_prompt(category: str) -> str:
    """11-Agent: Hyper-focused system prompt for a single clinical category."""
    spec = CATEGORY_SPECIFICATIONS.get(category, CATEGORY_SPECIFICATIONS["general"])
    return (
        f"{SHARED_GROUNDING_HEADER}\n\n"
        f"YOUR SPECIALTY: {spec['title']} ({category.upper()})\n"
        f"SPECIALIST DIRECTIVE: {spec['rule']}"
    )


def load_precision_prompts(prompt_file: Optional[str] = None) -> Dict[str, Any]:
    """
    Parses `system prompt.txt` and assembles each prompt as:
        CORE + "\\n\\n" + MIDDLE + "\\n\\n" + FINAL_CHECK
    Returns a dict with keys: '1_agent', 'few_agent', '11_agent'.
    """
    path = prompt_file or DEFAULT_SYSTEM_PROMPT_FILE
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().replace("\r\n", "\n")

    section_pattern = re.compile(r"^(#{2,3})\s+(.+?)\n(.*?)(?=^#{2,3}\s+|\Z)", re.MULTILINE | re.DOTALL)
    code_pattern = re.compile(r"```text\n(.*?)\n```", re.DOTALL)

    current_h2 = None
    shared: Dict[str, str] = {}
    parsed: Dict[str, Dict[str, str]] = {"1_agent": {}, "few_agent": {}, "11_agent": {}}

    for match in section_pattern.finditer(text):
        level, heading, body = match.group(1), match.group(2).strip(), match.group(3)
        code_m = code_pattern.search(body)
        if level == "##":
            current_h2 = heading
            if code_m:
                if heading.startswith("Shared CORE"):
                    shared["core"] = code_m.group(1).strip()
                elif heading.startswith("Shared FINAL CHECK"):
                    shared["final_check"] = code_m.group(1).strip()
                elif heading.startswith("Shared MERGE TASK"):
                    shared["merge_task"] = code_m.group(1).strip()
        elif level == "###" and current_h2 in parsed and code_m:
            # Extract key inside parentheses if present, else heading itself
            paren_m = re.search(r"\(([^)]+)\)", heading)
            key = paren_m.group(1).strip() if paren_m else heading.strip()
            parsed[current_h2][key] = code_m.group(1).strip()

    core = shared["core"]
    final_check = shared["final_check"]

    def assemble(middle: str) -> str:
        return f"{core}\n\n{middle}\n\n{final_check}"

    result: Dict[str, Any] = {
        "1_agent": assemble(parsed["1_agent"]["agent_1"]),
        "few_agent": {
            "clusters": {k: assemble(parsed["few_agent"][k]) for k in FEW_CLUSTERS},
            "merger": assemble(parsed["few_agent"]["merger_agent"]),
        },
        "11_agent": {
            "specialists": {cat: assemble(parsed["11_agent"][cat]) for cat in CATEGORIES_11},
            "merger": assemble(parsed["11_agent"]["merger_agent"]),
        },
    }
    return result


def route_query_11_categories(query: str, max_categories: int = 2) -> Tuple[str, List[str]]:
    """
    Routes a user query using LAQA's 11-category regex patterns (blind to ground-truth label).
    Returns (primary_category, active_categories_list).
    """
    q_lower = query.lower()
    scores: Dict[str, int] = {}
    for cat in CATEGORIES_11:
        patterns = CATEGORY_REGEX_PATTERNS.get(cat, [])
        hits = sum(1 for p in patterns if re.search(p, q_lower))
        if hits > 0:
            scores[cat] = hits

    if not scores:
        return "general", ["general"]

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    primary = ranked[0][0]
    active = [c for c, s in ranked[:max_categories] if s >= max(1, ranked[0][1] - 1)]
    return primary, active


def map_11_to_cluster(cat_11: str) -> str:
    for c_key, info in FEW_CLUSTERS.items():
        if cat_11 in info["categories"]:
            return c_key
    return "epidemiology_prognosis_general"


@dataclass
class AgentTopologyResult:
    topology: str
    routed_categories_11: List[str]
    routed_clusters: List[str]
    answer_text: str
    llm_calls: int
    prompt_tokens: int
    completion_tokens: int
    latency_ms: float
    system_prompt_chars: int


class OllamaChatClient:
    """Lightweight synchronous Ollama /api/chat client."""

    def __init__(
        self,
        model: str = "llama3.2:3b",
        base_url: str = "http://127.0.0.1:11434",
        temperature: float = 0.0,
        num_predict: int = 320,
        timeout: int = 120,
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.temperature = temperature
        self.num_predict = num_predict
        self.timeout = timeout

    def chat(self, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
        t0 = time.perf_counter()
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.num_predict,
            },
        }
        resp = requests.post(f"{self.base_url}/api/chat", json=payload, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return {
            "text": data.get("message", {}).get("content", "").strip(),
            "prompt_tokens": int(data.get("prompt_eval_count", 0)),
            "completion_tokens": int(data.get("eval_count", 0)),
            "latency_ms": round(elapsed_ms, 2),
        }


def format_evidence_for_prompt(chunks: List[Dict[str, Any]]) -> str:
    """Formats the locked Vanilla RL chunks consistently for all 3 topologies."""
    parts = []
    for i, c in enumerate(chunks, 1):
        parts.append(
            f"[Evidence #{i}]\n"
            f"Source Document: {c.get('source_document', 'Unknown')}\n"
            f"Page: {c.get('source_page', 'Unknown')}\n"
            f"Cancer Type: {c.get('cancer_type', 'Unknown')} | Stage: {c.get('clinical_stage', 'Unknown')}\n"
            f"Modality: {c.get('treatment_modality', 'Unknown')}\n"
            f"Drugs: {c.get('drugs_mentioned', '')} | Regimens: {c.get('dosages_regimens', '')}\n"
            f"Procedures: {c.get('procedures', '')}\n"
            f"Excerpt: {c.get('text', '')}\n"
        )
    return "\n".join(parts)


class MonolithicSingleAgent:
    """Topology 1: Single Agent with one big system prompt covering all 11 categories."""

    def __init__(self, client: OllamaChatClient, prompt_mode: str = "precision", prompt_file: Optional[str] = None):
        self.client = client
        self.prompt_mode = prompt_mode
        if prompt_mode == "precision":
            self.system_prompt = load_precision_prompts(prompt_file)["1_agent"]
        else:
            self.system_prompt = build_monolithic_system_prompt()

    def run(self, query: str, evidence_text: str) -> AgentTopologyResult:
        primary, active = route_query_11_categories(query)
        if self.prompt_mode == "precision":
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a clear, grounded clinical response."
        else:
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a clear, grounded, empathetic clinical response."
        res = self.client.chat(self.system_prompt, user_prompt)
        return AgentTopologyResult(
            topology="1_agent",
            routed_categories_11=active,
            routed_clusters=[map_11_to_cluster(primary)],
            answer_text=res["text"],
            llm_calls=1,
            prompt_tokens=res["prompt_tokens"],
            completion_tokens=res["completion_tokens"],
            latency_ms=res["latency_ms"],
            system_prompt_chars=len(self.system_prompt),
        )


class FewClusterAgents:
    """Topology 2: Few-Agent (4 Categorical Cluster Agents) + Merger for multi-cluster queries."""

    def __init__(self, client: OllamaChatClient, prompt_mode: str = "precision", prompt_file: Optional[str] = None):
        self.client = client
        self.prompt_mode = prompt_mode
        if prompt_mode == "precision":
            prompts = load_precision_prompts(prompt_file)["few_agent"]
            self.cluster_prompts = prompts["clusters"]
            self.merger_prompt = prompts["merger"]
        else:
            self.cluster_prompts = {k: build_cluster_system_prompt(k) for k in FEW_CLUSTERS}
            self.merger_prompt = (
                f"{SHARED_GROUNDING_HEADER}\n\n"
                "YOUR ROLE: Clinical Cluster Synthesizer. Combine the specialist cluster drafts into a single cohesive, non-repetitive, empathetic answer preserving all [Doc, Page] citations."
            )

    def run(self, query: str, evidence_text: str) -> AgentTopologyResult:
        _, active_11 = route_query_11_categories(query, max_categories=2)
        clusters = []
        for c in active_11:
            ck = map_11_to_cluster(c)
            if ck not in clusters:
                clusters.append(ck)

        if self.prompt_mode == "precision":
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a focused, grounded clinical response."
        else:
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a focused, grounded, empathetic response."

        if len(clusters) == 1:
            sys_p = self.cluster_prompts[clusters[0]]
            res = self.client.chat(sys_p, user_prompt)
            return AgentTopologyResult(
                topology="few_agent",
                routed_categories_11=active_11,
                routed_clusters=clusters,
                answer_text=res["text"],
                llm_calls=1,
                prompt_tokens=res["prompt_tokens"],
                completion_tokens=res["completion_tokens"],
                latency_ms=res["latency_ms"],
                system_prompt_chars=len(sys_p),
            )

        # Multi-cluster execution + synthesis
        drafts = []
        total_ptok, total_ctok, total_lat, total_chars = 0, 0, 0.0, 0
        for ck in clusters:
            sys_p = self.cluster_prompts[ck]
            r = self.client.chat(sys_p, user_prompt)
            drafts.append(f"[{FEW_CLUSTERS[ck]['name']}]\n{r['text']}")
            total_ptok += r["prompt_tokens"]
            total_ctok += r["completion_tokens"]
            total_lat += r["latency_ms"]
            total_chars += len(sys_p)

        if self.prompt_mode == "precision":
            merge_user = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nCLUSTER DRAFTS:\n" + "\n\n".join(drafts)
        else:
            merge_user = f"QUESTION: {query}\n\nCLUSTER DRAFTS:\n" + "\n\n".join(drafts)
        merged = self.client.chat(self.merger_prompt, merge_user)
        return AgentTopologyResult(
            topology="few_agent",
            routed_categories_11=active_11,
            routed_clusters=clusters,
            answer_text=merged["text"],
            llm_calls=len(clusters) + 1,
            prompt_tokens=total_ptok + merged["prompt_tokens"],
            completion_tokens=total_ctok + merged["completion_tokens"],
            latency_ms=round(total_lat + merged["latency_ms"], 2),
            system_prompt_chars=total_chars + len(self.merger_prompt),
        )


class ElevenSpecialistAgents:
    """Topology 3: 11 Dedicated Clinical Category Specialist Agents + Merger for multi-category queries."""

    def __init__(self, client: OllamaChatClient, prompt_mode: str = "precision", prompt_file: Optional[str] = None):
        self.client = client
        self.prompt_mode = prompt_mode
        if prompt_mode == "precision":
            prompts = load_precision_prompts(prompt_file)["11_agent"]
            self.specialist_prompts = prompts["specialists"]
            self.merger_prompt = prompts["merger"]
        else:
            self.specialist_prompts = {cat: build_specialist_system_prompt(cat) for cat in CATEGORIES_11}
            self.merger_prompt = (
                f"{SHARED_GROUNDING_HEADER}\n\n"
                "YOUR ROLE: Multi-Specialist Synthesizer. Merge the category specialist drafts into one unified, empathetic, well-structured clinical answer preserving all [Doc, Page] citations."
            )

    def run(self, query: str, evidence_text: str) -> AgentTopologyResult:
        _, active_11 = route_query_11_categories(query, max_categories=2)
        clusters = list(dict.fromkeys(map_11_to_cluster(c) for c in active_11))
        if self.prompt_mode == "precision":
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a specialist, grounded clinical response."
        else:
            user_prompt = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nProvide a specialist, grounded, empathetic response."

        if len(active_11) == 1:
            cat = active_11[0]
            sys_p = self.specialist_prompts[cat]
            res = self.client.chat(sys_p, user_prompt)
            return AgentTopologyResult(
                topology="11_agent",
                routed_categories_11=active_11,
                routed_clusters=clusters,
                answer_text=res["text"],
                llm_calls=1,
                prompt_tokens=res["prompt_tokens"],
                completion_tokens=res["completion_tokens"],
                latency_ms=res["latency_ms"],
                system_prompt_chars=len(sys_p),
            )

        drafts = []
        total_ptok, total_ctok, total_lat, total_chars = 0, 0, 0.0, 0
        for cat in active_11:
            sys_p = self.specialist_prompts[cat]
            r = self.client.chat(sys_p, user_prompt)
            drafts.append(f"[{CATEGORY_SPECIFICATIONS[cat]['title']}]\n{r['text']}")
            total_ptok += r["prompt_tokens"]
            total_ctok += r["completion_tokens"]
            total_lat += r["latency_ms"]
            total_chars += len(sys_p)

        if self.prompt_mode == "precision":
            merge_user = f"QUESTION: {query}\n\nRETRIEVED CLINICAL EVIDENCE:\n{evidence_text}\n\nSPECIALIST DRAFTS:\n" + "\n\n".join(drafts)
        else:
            merge_user = f"QUESTION: {query}\n\nSPECIALIST DRAFTS:\n" + "\n\n".join(drafts)
        merged = self.client.chat(self.merger_prompt, merge_user)
        return AgentTopologyResult(
            topology="11_agent",
            routed_categories_11=active_11,
            routed_clusters=clusters,
            answer_text=merged["text"],
            llm_calls=len(active_11) + 1,
            prompt_tokens=total_ptok + merged["prompt_tokens"],
            completion_tokens=total_ctok + merged["completion_tokens"],
            latency_ms=round(total_lat + merged["latency_ms"], 2),
            system_prompt_chars=total_chars + len(self.merger_prompt),
        )
