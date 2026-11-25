# Lecture Notes QC Report

**File:** `Lecture Notes.md`  
**Session:** Masterclass: AWS Deployment  
**Folder:** `iitp-bsai-ta-2608/MasterClasses/SessionMC4`

Line cap in metadata (480–500) was **overridden** by an explicit instruction to go beyond line limits and write the best complete notes. Length is judged on completeness, not the old cap.

---

## QC Iteration 1

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 5/5 |
| Structural Adherence | 4/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | False |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 1 Notes

- Rewrote as a theory map: why simple backend deploy fails → cloud as an idea → AWS as a **brand** (Azure, GCP table) → IAM (root, user, group, policy, role, keys) → catalogue (EC2, S3, ECR, ECS/Fargate/App Runner, Amplify, ELB/ALB, Auto Scaling, CloudWatch, VPC/SG, Route 53, CloudFront, RDS, Secrets Manager, Lambda) with “if this vanished” → request path → overview deploy stages → secrets (`.gitignore` only) → PaaS vs AWS → Free Tier → do’s/don’ts and named disasters → 14-point checklist → confidence close.
- Dockerfile and `server.js` code blocks removed. Old metaphor S3 images removed (images paused until go-ahead).
- No session numbers, duration, audience, or “lite” language.

### Issues found

- **Presentation:** Six paragraphs broke the 3-sentence rule (simple-deploy intro, USB copy, PaaS aside, idle EC2, key-leak miners, Code Spaces).
- **Structural:** First rewrite still had a few 4-sentence disaster blocks before splits.

### Fixes applied before Iteration 2

- Split the six flagged paragraphs. Re-scanned: **0** remaining 4+ sentence paragraphs.

---

## QC Iteration 2

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 5/5 |
| Structural Adherence | 5/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 2 Notes

- Notes length **747 lines** (beyond the old cap by request). Starts with `# Masterclass: AWS Deployment`. Previous-session context without a session number. Direct headings. Official / simple / example on the full term set. Eight student-faced activities. Only code-like file is `.gitignore`. Key Takeaways (5) + terminology table with an “if it vanished” column.
- Disasters used as controls: idle EC2/ALB, GitHub key mining, Code Spaces 2014, Capital One 2019, public S3, SSH `0.0.0.0/0`.
- No images in this revision (explicit hold).

### Expected result

All coverage / creativity / structural scores are **5**. Logical, presentation, session-number, and metadata checks are **True**.
