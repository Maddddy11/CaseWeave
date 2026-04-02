SAMPLE_CASES = [
    {
        "id": "CASE-001",
        "case_number": "Criminal Appeal No. 1245/2023",
        "title": "State of Maharashtra v. Rajesh Kumar Sharma",
        "court": "Bombay High Court",
        "judge": "Hon. Justice A.K. Menon",
        "date": "12 March 2023",
        "case_type": "Criminal",
        "pages": 87,
        "status": "Decided",
        "dispatch_confidence": 97,
        "issue": "Whether the accused is guilty of cheating under Section 420 IPC and criminal breach of trust under Section 406 IPC in the alleged fraudulent diversion of funds in a real estate transaction.",
        "petitioner_args": [
            "The accused induced the complainant to invest ₹75 lakhs by making false representations about the project completion timeline and RERA registration.",
            "Digital payment trails and WhatsApp communications establish a clear pattern of deception, constituting cheating under Section 420 IPC.",
            "The accused diverted investor funds to unrelated personal accounts, establishing criminal breach of trust under Section 406 IPC.",
            "Multiple complainants corroborate identical modus operandi, negating any plea of bona fide business failure.",
            "The accused failed to register the project under RERA Maharashtra, violating Section 3 of the Real Estate Act 2016."
        ],
        "respondent_args": [
            "The delay in project completion was due to unprecedented COVID-19 disruptions and resultant force majeure conditions—not criminal intent.",
            "Civil disputes arising from contractual non-performance cannot be metamorphosed into criminal liability without proof of fraudulent intent at inception.",
            "Partial refunds totalling ₹18 lakhs were made, demonstrating good faith and absence of criminal intent.",
            "The complaint is a motivated attempt to pressure civil settlement through criminal process—a classic abuse of criminal jurisdiction.",
            "Reliance on AIR 2003 SC 1386 (Hridaya Ranjan Prasad Verma v. State of Bihar): mens rea must be proven at the time of making the promise."
        ],
        "sections": [
            {"code": "IPC §420", "title": "Cheating", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "IPC §406", "title": "Criminal Breach of Trust", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "IPC §34", "title": "Common Intention", "cited_by": "Petitioner", "relied_by_court": False},
            {"code": "RERA §3", "title": "Registration Mandatory", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "CrPC §482", "title": "High Court Powers", "cited_by": "Respondent", "relied_by_court": False},
            {"code": "IEA §65B", "title": "Electronic Evidence", "cited_by": "Petitioner", "relied_by_court": True},
        ],
        "precedents": [
            {
                "name": "Hridaya Ranjan Prasad Verma v. State of Bihar (2000)",
                "citation": "AIR 2000 SC 2341",
                "treatment": "Distinguished",
                "desc": "Court distinguished — mens rea at inception was proven through digital evidence trail, unlike facts in Verma where no such evidence existed.",
                "relevance": 92
            },
            {
                "name": "R. Kalyani v. Janak C. Mehta (2009)",
                "citation": "(2009) 1 SCC 516",
                "treatment": "Followed",
                "desc": "Followed — Court affirmed that criminal proceedings are not a substitute for civil remedy but this case presents clear criminal intent beyond contractual dispute.",
                "relevance": 88
            },
            {
                "name": "Iridium India Telecom v. Motorola Inc. (2011)",
                "citation": "(2011) 1 SCC 74",
                "treatment": "Followed",
                "desc": "Digital communications admitted as evidence under Section 65B IEA—WhatsApp messages admitted on same principle.",
                "relevance": 85
            }
        ],
        "reasoning": "The Court finds that the prosecution has established beyond reasonable doubt that the accused made false representations regarding RERA registration and project completion timelines at the very inception of the transaction. The digital payment trails and systematic WhatsApp communications, admitted under Section 65B IEA per Iridium India Telecom, conclusively establish criminal intent. The partial refunds do not negate mens rea when the fraud was already complete. The force majeure defense is rejected as the accused had diverted funds prior to the pandemic. Accordingly, conviction under Sections 420 and 406 IPC is maintained.",
        "decision": "Appeal dismissed. Conviction upheld. Sentence of 3 years RI and fine of ₹85 lakhs (including compensation to complainant) confirmed.",
        "outcome": "Conviction Upheld",
        "judge_profile": {
            "name": "Hon. Justice A.K. Menon",
            "court": "Bombay High Court",
            "years_on_bench": 8,
            "petitioner_win_rate": 68,
            "bail_grant_rate": 34,
            "precedent_adherence": 91,
            "avg_judgment_days": 47,
            "similar_cases_decided": 23,
            "rationality_score": 89,
            "style": "Evidence-driven, conservative on bail in financial crimes"
        },
        "finance": {
            "court_fees": 45000,
            "advocate_fees_trial": 350000,
            "advocate_fees_appeal": 280000,
            "document_costs": 25000,
            "miscellaneous": 40000,
            "total_min": 750000,
            "total_max": 1200000,
            "estimated_hearings": 18,
            "timeline_months": 14,
            "verdict": "Negotiate",
            "verdict_reason": "Based on judge profile (68% petitioner win rate in financial crimes), digital evidence strength (92% confidence), and cost-benefit analysis — negotiated settlement likely saves ₹4-8 lakhs vs full trial.",
            "phases": [
                {"name": "Filing & Notice", "duration": "1-2 months"},
                {"name": "Evidence Recording", "duration": "4-6 months"},
                {"name": "Arguments", "duration": "2-3 months"},
                {"name": "Judgment", "duration": "1-3 months"},
            ]
        },
        "validation": {
            "overall_confidence": 94,
            "bias_score": 18,
            "fields": [
                {"name": "Core Issue", "confidence": 97, "flag": False},
                {"name": "Petitioner Arguments", "confidence": 93, "flag": False},
                {"name": "Respondent Arguments", "confidence": 91, "flag": False},
                {"name": "Legal Sections", "confidence": 96, "flag": False},
                {"name": "Precedents", "confidence": 94, "flag": False},
                {"name": "Court Reasoning", "confidence": 89, "flag": False},
                {"name": "Final Decision", "confidence": 99, "flag": False},
                {"name": "Judge Profile Match", "confidence": 78, "flag": True},
            ]
        },
        "similar_cases": [
            {"name": "State v. Bhujbal (2022)", "court": "Bombay HC", "similarity": 91, "outcome": "Conviction"},
            {"name": "SEBI v. Ketan Parekh (2019)", "court": "SAT Mumbai", "similarity": 84, "outcome": "Penalty"},
            {"name": "Harshad Mehta v. State (2018)", "court": "Bombay HC", "similarity": 79, "outcome": "Partial Acquittal"},
            {"name": "Vijay Mallya v. CBI (2021)", "court": "Delhi HC", "similarity": 73, "outcome": "Pending"},
        ],
        "counter_args": [
            "Force majeure defense under Section 32 of Contract Act may find sympathy if documented COVID delays can be proved with government records.",
            "Cheating requires deceptive intent at inception — defense may argue intent crystallized only after COVID disruption, not at time of contract.",
            "Partial refund evidence may create reasonable doubt on criminal intent, especially if more refunds were planned.",
            "Jurisdiction of criminal court may be challenged if arbitration clause exists in the agreement.",
        ]
    },
    {
        "id": "CASE-002",
        "case_number": "W.P.(C) 4892/2022",
        "title": "Priya Nair v. Union of India & Ors.",
        "court": "Delhi High Court",
        "judge": "Hon. Justice S.R. Chandrachud",
        "date": "5 September 2022",
        "case_type": "Labour",
        "pages": 54,
        "status": "Decided",
        "dispatch_confidence": 99,
        "issue": "Whether the termination of the petitioner's services as a Central Government employee without following the prescribed procedure under Article 311 of the Constitution is valid and whether she is entitled to reinstatement with back wages.",
        "petitioner_args": [
            "Termination without a proper inquiry violates Article 311(2) of the Constitution which mandates a hearing before dismissal.",
            "The chargesheet was vague and failed to specify the precise misconduct alleged, violating principles of natural justice.",
            "The competent authority failed to supply copies of inquiry report and relied documents as mandated by Supreme Court in Charanjit Lal Chowdhuri.",
            "The penalty of dismissal is disproportionate to the alleged minor procedural lapse and violates the principle of proportionality.",
        ],
        "respondent_args": [
            "The petitioner was given a full and detailed chargesheet and had adequate opportunity to defend herself at every stage of inquiry.",
            "The inquiry was conducted by a senior IAS officer and followed DoPT guidelines — no procedural infirmity exists.",
            "The misconduct involved misappropriation of public funds — dismissal is proportionate and in the public interest.",
            "Judicial review of disciplinary proceedings is narrow — courts cannot substitute their view for that of the disciplinary authority.",
        ],
        "sections": [
            {"code": "Art. 311", "title": "Dismissal of Civil Servants", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "Art. 14", "title": "Right to Equality", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "CCS Rules 14", "title": "Procedure for Major Penalty", "cited_by": "Petitioner", "relied_by_court": True},
            {"code": "Art. 226", "title": "HC Writ Jurisdiction", "cited_by": "Petitioner", "relied_by_court": True},
        ],
        "precedents": [
            {
                "name": "Union of India v. Tulsiram Patel (1985)",
                "citation": "AIR 1985 SC 1416",
                "treatment": "Followed",
                "desc": "Followed — Exceptions to Article 311(2) are narrow; no exception applies here.",
                "relevance": 96
            },
            {
                "name": "B.C. Chaturvedi v. Union of India (1996)",
                "citation": "(1995) 6 SCC 749",
                "treatment": "Followed",
                "desc": "Scope of judicial review in service matters — court upheld limited but real review power.",
                "relevance": 90
            }
        ],
        "reasoning": "The Court finds that the inquiry officer failed to supply the petitioner with a copy of the inquiry report before the disciplinary authority passed the order, which is a mandatory requirement under Rule 15 of CCS (CCA) Rules. This procedural lapse alone vitiates the termination order. The principles of natural justice are constitutional imperatives under Articles 14 and 311.",
        "decision": "Writ petition allowed. Termination set aside. Petitioner to be reinstated with 60% back wages within 8 weeks.",
        "outcome": "Petition Allowed",
        "judge_profile": {
            "name": "Hon. Justice S.R. Chandrachud",
            "court": "Delhi High Court",
            "years_on_bench": 11,
            "petitioner_win_rate": 72,
            "bail_grant_rate": 61,
            "precedent_adherence": 94,
            "avg_judgment_days": 38,
            "similar_cases_decided": 41,
            "rationality_score": 93,
            "style": "Rights-oriented, strong on procedural compliance, cites SC judgments extensively"
        },
        "finance": {
            "court_fees": 5000,
            "advocate_fees_trial": 120000,
            "advocate_fees_appeal": 0,
            "document_costs": 15000,
            "miscellaneous": 20000,
            "total_min": 160000,
            "total_max": 280000,
            "estimated_hearings": 9,
            "timeline_months": 8,
            "verdict": "Fight",
            "verdict_reason": "Strong procedural violation established. Judge has 72% petitioner win rate in service matters. Cost is low relative to back wages recovery. Recommend proceed to full hearing.",
            "phases": [
                {"name": "Filing", "duration": "2-3 weeks"},
                {"name": "Counter Affidavit", "duration": "6-8 weeks"},
                {"name": "Hearing", "duration": "3-4 months"},
                {"name": "Judgment", "duration": "1-2 months"},
            ]
        },
        "validation": {
            "overall_confidence": 96,
            "bias_score": 12,
            "fields": [
                {"name": "Core Issue", "confidence": 98, "flag": False},
                {"name": "Petitioner Arguments", "confidence": 95, "flag": False},
                {"name": "Respondent Arguments", "confidence": 93, "flag": False},
                {"name": "Legal Sections", "confidence": 97, "flag": False},
                {"name": "Precedents", "confidence": 96, "flag": False},
                {"name": "Court Reasoning", "confidence": 94, "flag": False},
                {"name": "Final Decision", "confidence": 99, "flag": False},
                {"name": "Judge Profile Match", "confidence": 88, "flag": False},
            ]
        },
        "similar_cases": [
            {"name": "Ramesh Chandra v. UOI (2020)", "court": "Delhi HC", "similarity": 94, "outcome": "Reinstatement"},
            {"name": "Smt. Shashi v. State of UP (2021)", "court": "Allahabad HC", "similarity": 88, "outcome": "Reinstatement"},
            {"name": "K.C. Sareen v. CBI (2018)", "court": "SC", "similarity": 76, "outcome": "Modified Penalty"},
        ],
        "counter_args": [
            "Government may argue petitioner was given adequate opportunity in the initial fact-finding inquiry, distinguishing formal inquiry.",
            "Proportionality of penalty may be defended citing gravity of public fund misappropriation regardless of procedural lapse.",
            "Government may seek to cure procedural defect by conducting fresh inquiry — court may allow de novo inquiry rather than reinstatement.",
            "Back wages may be contested if the appellant was gainfully employed elsewhere during the period.",
        ]
    },
]

CORPUS_STATS = {
    "total_cases": 1247,
    "processed_today": 23,
    "avg_processing_time_sec": 8.3,
    "case_types": {"Criminal": 487, "Civil": 312, "Labour": 198, "Financial Crime": 156, "Constitutional": 94},
    "courts": ["Supreme Court", "Delhi HC", "Bombay HC", "Calcutta HC", "Madras HC", "Allahabad HC"],
    "avg_confidence": 93.2,
    "human_review_queue": 7
}

CHAT_EXAMPLES = [
    "Show all Delhi HC Section 138 acquittals in 2023",
    "Which judges have highest petitioner win rate in labour disputes?",
    "Find cases where force majeure defense succeeded in criminal matters",
    "List Supreme Court judgments on IPC 420 from 2020-2023",
    "Show cases with similar facts to State v. Sharma 2023",
    "What is the average cost of High Court criminal appeals in Maharashtra?",
]

AGENT_DEFINITIONS = [
    {
        "id": 1, "layer": "L1 — Pre-processing", "name": "Pre-processing Agent",
        "icon": "🔍", "color": "#3b6ef8",
        "desc": "OCR, clean PDF, translate, NER, chunk text",
        "outputs": ["cleaned_text", "entities", "chunks", "metadata"]
    },
    {
        "id": 2, "layer": "L1 — Pre-processing", "name": "Dispatch Agent",
        "icon": "📡", "color": "#6b94ff",
        "desc": "Classify case type, route to specialist agents",
        "outputs": ["case_type", "confidence_score", "active_agents"]
    },
    {
        "id": 3, "layer": "L2 — Extraction", "name": "Issue Identification",
        "icon": "⚖️", "color": "#00c9a7",
        "desc": "Extract core legal issue in dispute",
        "outputs": ["issue", "issue_type", "sub_issues"]
    },
    {
        "id": 4, "layer": "L2 — Extraction", "name": "Petitioner Arguments",
        "icon": "🧑‍⚖️", "color": "#00c9a7",
        "desc": "Extract petitioner's arguments with source spans",
        "outputs": ["arguments[]", "cited_sections", "cited_cases"]
    },
    {
        "id": 5, "layer": "L2 — Extraction", "name": "Respondent Arguments",
        "icon": "🏛️", "color": "#00c9a7",
        "desc": "Extract respondent's counter-arguments",
        "outputs": ["arguments[]", "concessions", "counter_map"]
    },
    {
        "id": 6, "layer": "L2 — Extraction", "name": "Sections of Law",
        "icon": "📜", "color": "#00c9a7",
        "desc": "Identify IPC, CrPC, Constitution articles cited",
        "outputs": ["sections[]", "relied_by_court", "cited_by_party"]
    },
    {
        "id": 7, "layer": "L2 — Extraction", "name": "Precedent Analysis",
        "icon": "📚", "color": "#00c9a7",
        "desc": "Extract cited cases & treatment (followed/distinguished)",
        "outputs": ["precedents[]", "treatment", "argument_link"]
    },
    {
        "id": 8, "layer": "L2 — Extraction", "name": "Court Reasoning",
        "icon": "🧠", "color": "#00c9a7",
        "desc": "Extract judge's reasoning and obiter dicta",
        "outputs": ["reasoning", "obiter", "final_order"]
    },
    {
        "id": 9, "layer": "L3 — Master", "name": "Master Agent",
        "icon": "🔗", "color": "#f0a500",
        "desc": "Merge, deduplicate, cross-validate all extraction outputs",
        "outputs": ["case_record_json", "summary", "headnote"]
    },
    {
        "id": 10, "layer": "L4 — Intelligence", "name": "Judge Profiler",
        "icon": "👨‍⚖️", "color": "#8b5cf6",
        "desc": "Build judge behavioral profile from historical judgments",
        "outputs": ["win_rates", "style", "next_sitting", "bail_tendency"]
    },
    {
        "id": 11, "layer": "L4 — Intelligence", "name": "Counter-Argument",
        "icon": "🥊", "color": "#8b5cf6",
        "desc": "Predict opposing arguments before hearing",
        "outputs": ["counter_args[]", "weak_points", "prep_strategy"]
    },
    {
        "id": 12, "layer": "L4 — Intelligence", "name": "Similar Case Finder",
        "icon": "🔎", "color": "#8b5cf6",
        "desc": "Semantic vector search for hidden precedents",
        "outputs": ["similar_cases[]", "similarity_scores", "strategy_notes"]
    },
    {
        "id": 13, "layer": "L4 — Intelligence", "name": "Finance Manager",
        "icon": "₹", "color": "#8b5cf6",
        "desc": "Estimate cost, timeline, settle-vs-fight recommendation",
        "outputs": ["cost_range", "timeline", "recommendation", "reasoning"]
    },
    {
        "id": 14, "layer": "L5 — Validation", "name": "Validation Agent",
        "icon": "✅", "color": "#f43f5e",
        "desc": "Verify every field against source text with confidence scores",
        "outputs": ["confidence_scores", "source_spans", "human_review_flags"]
    },
    {
        "id": 15, "layer": "L5 — Bias Detection", "name": "Bias Detection",
        "icon": "⚡", "color": "#f97316",
        "desc": "Audit argument balance, precedent skew, sentiment",
        "outputs": ["bias_score", "sentiment_analysis", "flags", "audit_report"]
    },
]
