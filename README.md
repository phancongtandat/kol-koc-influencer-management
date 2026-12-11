# KOL/KOC & Influencer Marketing Management

**Course:** Cau truc va Co so du lieu (Python) - UEH  
**Team:** Tan Dat (A, GitHub: `phancongtandat`) and Tieu Diep (B, GitHub username: to be added)  
**Internal completion deadline:** **16 December 2026** (all tasks must be completed before 17 December 2026)  
**Status:** Planning. Task assignments and branch names below are proposed; no branches or PRs are assumed to exist.

## 1. Project overview

Desktop application for managing KOL/KOC profiles and influencer-marketing contracts using Python, OOP, Tkinter and JSON. It supports KOL/contract management, manual sorting/searching algorithms, engagement/CPA/ROI metrics, campaign-loss alerts, and KOL recommendations by budget. The optional assistant uses keyword-based Vietnamese commands, speech-to-text and text-to-speech.

### Core scope

- KOL/KOC profile CRUD, contract records and one-to-many relationship via `ma_kol`.
- Search contracts using a **manually implemented linear search**.
- Sort KOLs using a **manually implemented insertion sort**, not `sorted()` / `.sort()` as a substitute for the graded algorithm.
- Compute engagement (`interactions / followers`), CPA (`cost / orders`), and simplified ROI (`(revenue - cost) / cost`) with safe zero-denominator handling.
- Rank KOLs, alert on negative-ROI contracts, recommend KOLs based on booking budget, platform and field.
- Read/write JSON, input validation, friendly errors, Tkinter GUI.
- Optional rule-based virtual assistant; do not prioritize over the required 10-point scope.

## 2. Team and working rules

| Role | Member | Main work | Review responsibility |
|---|---|---|---|
| A | **Tan Dat** (`phancongtandat`) | KOL model, storage, CRUD, insertion sort, ranking, recommendations, KOL UI, NLP text processing | Reviews B's PRs |
| B | **Tieu Diep** (GitHub login to be confirmed) | Contract model, storage, CRUD, linear search, KPIs, loss alerts, contract UI, speech integration | Reviews A's PRs |

Every task has one owner, one cross-reviewer, its own branch and a PR. Do not commit directly to `main`. A task is complete only after code/documentation, local verification and an approved merged PR. Shared integration, report and delivery tasks have one lead owner for traceability, with the other person reviewing and contributing.

## 3. Task Assignment Table

| ID | Task | Function / file | Assignee | Reviewer | Deadline | Branch (planned) | Flowchart | PR | Status |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Repository skeleton and PR template | `.gitignore`, `.github/pull_request_template.md`, `README.md`, folders | Tan Dat | Tieu Diep | 11/12/2026 | `setup/T01-repo` | Not needed | - | To do |
| T02 | KOL model and classification | `KOL.__init__`, `to_dict`, `from_dict`, `phan_hang` in `kol.py` | Tan Dat | Tieu Diep | 11/12/2026 | `feature/T02-kol-model` | Yes | - | To do |
| T03 | Contract model | `HopDong.__init__`, `to_dict`, `from_dict` in `hopdong.py` | Tieu Diep | Tan Dat | 11/12/2026 | `feature/T03-contract-model` | Yes | - | To do |
| T04 | KOL JSON storage and sample records | `QuanLyKOL.doc_du_lieu`, `ghi_du_lieu`, `data/kol.json` | Tan Dat | Tieu Diep | 12/12/2026 | `feature/T04-kol-storage` | Yes | - | To do |
| T05 | Contract JSON storage and foreign key | `QuanLyHopDong.doc_du_lieu`, `ghi_du_lieu`, `data/hopdong.json` | Tieu Diep | Tan Dat | 12/12/2026 | `feature/T05-contract-storage` | Yes | - | To do |
| T06 | KOL CRUD + validation | `QuanLyKOL.them`, `sua`, `xoa`, `lay_ds`, `lay_kol`, `ton_tai` | Tan Dat | Tieu Diep | 12/12/2026 | `feature/T06-kol-crud` | Yes | - | To do |
| T07 | Contract add/list/delete + validation | `QuanLyHopDong.them`, `xoa`, `lay_ds`, `dem_hop_dong` | Tieu Diep | Tan Dat | 12/12/2026 | `feature/T07-contract-crud` | Yes | - | To do |
| T08 | Manually implemented insertion sort | `QuanLyKOL.sap_xep` (followers, booking fee, ROI) | Tan Dat | Tieu Diep | 13/12/2026 | `feature/T08-insertion-sort` | Yes | - | To do |
| T09 | Manually implemented linear search | `QuanLyHopDong.tim_kiem` (campaign, KOL, cost range) | Tieu Diep | Tan Dat | 13/12/2026 | `feature/T09-linear-search` | Yes | - | To do |
| T10 | Marketing performance metrics | `HopDong.roi`, `cpa`, `engagement`, `QuanLyHopDong.roi_trung_binh` | Tieu Diep | Tan Dat | 13/12/2026 | `feature/T10-kpi-calculation` | Yes | - | To do |
| T11 | KOL ranking and budget recommendation | `QuanLyKOL.xep_hang`, `goi_y`, `KOL.phan_hang` | Tan Dat | Tieu Diep | 13/12/2026 | `feature/T11-kol-ranking` | Yes | - | To do |
| T12 | Contract loss alerts | `QuanLyHopDong.canh_bao_lo` | Tieu Diep | Tan Dat | 13/12/2026 | `feature/T12-loss-alert` | Yes | - | To do |
| T13 | KOL management GUI | `gui_kol.py` (tab 1, CRUD and sorting) | Tan Dat | Tieu Diep | 14/12/2026 | `feature/T13-kol-gui` | Not needed | - | To do |
| T14 | Contract management GUI | `gui_hopdong.py` (tab 2, search, KPI, alerts) | Tieu Diep | Tan Dat | 14/12/2026 | `feature/T14-contract-gui` | Not needed | - | To do |
| T15 | Ranking / recommendation GUI | `gui_kol.py` (tab 3) | Tan Dat | Tieu Diep | 14/12/2026 | `feature/T15-ranking-gui` | Not needed | - | To do |
| T16 | Main integration and 7-feature smoke test | `main.py`, module integration | Tieu Diep | Tan Dat | 14/12/2026 | `feature/T16-integration` | Yes | - | To do |
| T17 | Optional NLP keyword commands | `tro_ly.py`, >=3 command types | Tan Dat | Tieu Diep | 15/12/2026 | `feature/T17-nlp` | Yes | - | Optional |
| T18 | Optional voice assistant and tab | `voice.py`, `gui_troly.py`, STT/TTS | Tieu Diep | Tan Dat | 15/12/2026 | `feature/T18-voice-assistant` | Yes | - | Optional |
| T19 | Test plan and edge cases | `tests/test_cases.md`, expected results | Tan Dat | Tieu Diep | 15/12/2026 | `test/T19-test-design` | Not needed | - | To do |
| T20 | Execute tests / record PASS-FAIL | `tests/test_cases.md`, actual results and evidence | Tieu Diep | Tan Dat | 15/12/2026 | `test/T20-test-results` | Not needed | - | To do |
| T21 | Report, architecture, usage instructions | `docs/report.*`, `docs/architecture.md`, `README.md` | Tan Dat | Tieu Diep | 16/12/2026 | `docs/T21-report` | Not needed | - | To do |
| T22 | Slides, demo, final ZIP and final checks | `docs/slides.*`, `docs/demo.md`, package | Tieu Diep | Tan Dat | 16/12/2026 | `docs/T22-final` | Not needed | - | To do |

**Important:** T01 is the initial setup commit and may be committed to `main` only to bootstrap an empty repository; later changes use branches and PRs. Branch links and PRs are placeholders until they exist. `main.py` should be stubbed early in T01/T02/T03, not left entirely until T16.

## 4. Delivery checkpoints

| Date (2026) | Checkpoint |
|---|---|
| 11 Dec | Repo, agreed class interfaces, model skeletons |
| 12 Dec | JSON, sample data, CRUD, error validation |
| 13 Dec | Manual search/sort, KPIs, ranking and recommendations |
| 14 Dec | All mandatory functions integrated and working in GUI |
| 15 Dec | Test evidence complete; optional NLP/voice only if core is stable |
| **16 Dec** | **Report, slides, demo, repository and ZIP fully complete** |

## 5. Minimum acceptance / testing

- At least 10 fictional KOL/KOC and 12 fictional contracts with valid `ma_kol` foreign keys.
- Demonstrate all seven required categories: add, display, update, delete, search, sort and business logic.
- Test duplicates, missing IDs, invalid types/negative values, missing/corrupt JSON, invalid foreign keys and blocking deletion of KOL with contracts.
- Test KPI denominator edge cases (followers = 0, orders = 0), KOL without contracts, loss alerts and budget filters.
- Keep malformed JSON as-is; warn instead of overwriting existing records with fixtures.
- Run `python main.py` on a separate machine. Save test Expected, Actual and PASS/FAIL evidence.
- All deliverables ready **by 16 December 2026**. The team must verify the official submission deadline separately.

## 6. Repository structure (planned)

```text
kol-koc-influencer-management/
├── README.md
├── .gitignore
├── .github/pull_request_template.md
├── main.py                  # planned, authored by the group
├── kol.py                   # planned, authored by A
├── hopdong.py               # planned, authored by B
├── gui_kol.py               # planned, authored by A
├── gui_hopdong.py           # planned, authored by B
├── tro_ly.py                # optional, A
├── voice.py                 # optional, B
├── gui_troly.py             # optional, B
├── requirements.txt         # only packages actually used
├── data/
├── docs/
└── tests/
```

## 7. Git workflow

1. Pull latest `main`, then create a branch using the task table.
2. Implement a scoped task; document algorithmic work with flowchart/pseudocode where helpful.
3. Test with valid inputs and edge cases; update the matching task's README row.
4. Open a Pull Request titled `Txx: short task description` and assign the other teammate as reviewer.
5. Reviewer checks logic, rubric, code readability and test evidence. Fix issues before merge.
6. Merge after approval, then update task status and PR link in README.

**Academic integrity:** The course assignment states that students must be able to explain their code and warns against submitting AI/outside-source code. This repository initializes only project-management materials; students must implement and understand the actual coursework themselves and follow the lecturer's rules.
