# Crafting Authentic Launch Posts for Product Hunt and Hacker News (Soạn bài ra mắt chân thực trên Product Hunt và Hacker News)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-product-hunt-hackernews-launch` | **License:** MIT

- **EN:** Prepares differentiated, community-native launch assets for Product Hunt and Show HN, avoiding marketing hype while maximizing technical credibility, feedback, and signups.
- **VI:** **Soạn bài ra mắt chân thực trên Product Hunt và Hacker News** - Chuẩn bị bộ nội dung ra mắt khác biệt, đúng văn hóa cộng đồng cho Product Hunt và Show HN, tránh thổi phồng tiếp thị để tối đa hóa độ tin cậy kỹ thuật, góp ý và lượt đăng ký.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Crafting Authentic Launch Posts for Product Hunt and Hacker News** (**Soạn bài ra mắt chân thực trên Product Hunt và Hacker News**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching a new SaaS product, developer tool, open-source project, or major v2 release on Product Hunt and Hacker News.
- Writing the Maker Comment, tagline, gallery captions, and Show HN title + intro post.
- Adapting pitch language so HN readers do not flag or downvote promotional marketing copy.
- Planning launch-day comment response workflows and post-launch conversion capture.

**Sample Prompts (EN / VI):**
- *"Use `seo-product-hunt-hackernews-launch` to execute Crafting Authentic Launch Posts for Product Hunt and Hacker News for my current project."*
- *"Áp dụng skill `seo-product-hunt-hackernews-launch` (Soạn bài ra mắt chân thực trên Product Hunt và Hacker News) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Crafting Authentic Launch Posts for Product Hunt and Hacker News."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Product Hunt and Hacker News are opposite cultures: Product Hunt rewards visual clarity, maker story, and polished demos; Hacker News rewards raw technical honesty, architecture details, and zero hype.
- Never ask for upvotes on Product Hunt or coordinate upvote rings on HN; both platforms detect and penalize manipulation.
- Show HN requires something people can actually try right now (live demo, repo, or open sandbox without forced credit-card walls).
- Be radically transparent about limitations, pricing, tech stack, and why you built it.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Product & Technical Stack** | What the product does, how it works under the hood, repo/demo URL, and key engineering trade-offs. |
| **Maker Story & Motivation** | What specific problem forced you to build this and what existing tools got wrong. |
| **Target Launch Platforms** | Product Hunt only, Show HN only, or staggered multi-platform launch. |
| **Offer & Access Model** | Free tier, open-source license, interactive playground, or launch promo code. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Product & Technical Stack": "<What the product does, how it works under the ho>",
  "Maker Story & Motivation": "<What specific problem forced you to build this a>",
  "Target Launch Platforms": "<Product Hunt only, Show HN only, or staggered mu>",
  "Offer & Access Model": "<Free tier, open-source license, interactive play>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Craft Platform-Native Titles and Taglines
  - For Product Hunt: write a 60-char tagline stating the concrete outcome in plain English (no buzzwords).
  - For Show HN: write a dry, factual title (`Show HN: [Name] - [what it technically does in <= 80 chars]`).

### Step 2: Write the Maker Comment and Show HN Intro
  - Draft the Product Hunt Maker Comment covering: the origin problem, how it works, who it is for, and 2 specific questions inviting feedback.
  - Draft the Show HN first comment covering: motivation, technical architecture, known limitations/what is missing, and how to test without friction.

### Step 3: Plan Visual Assets and Frictionless Demo Path
  - Outline 4-5 Product Hunt gallery slides showing real UI, before/after workflow, and a 45-second silent-friendly demo video.
  - Verify the Show HN landing page loads fast, requires no signup wall to understand/try, and handles traffic spikes.

### Step 4: Prepare Honest FAQ & Objection Responses
  - Pre-draft calm, non-defensive answers to predictable questions ('Why not just use X?', 'How is this different from open-source Y?', 'Pricing justification').
  - Assign launch-day comment monitoring so every thoughtful comment receives a direct maker reply.

### Step 5: Set Up Attribution and Post-Launch Capture
  - Configure clean referral tracking and a lightweight welcome banner or feedback prompt for launch visitors.
  - Plan a follow-up changelog/email to new signups within 48 hours.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Show HN Rule: Zero superlatives ('revolutionary', 'AI-powered magic', 'best'); state facts, stack, and trade-offs.
- PH Tagline Cap: <= 60 characters; Description <= 260 characters.
- Zero Manipulation Rule: Invite people to check out the launch and leave honest feedback; never ask for upvotes.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Posting marketing-speak on Hacker News, triggering instant flags and skeptical pile-ons.
- [!] Gating the entire Show HN experience behind a 'Book a Sales Demo' or mandatory credit-card wall.
- [!] Disappearing for 4 hours after posting instead of actively answering early comments.

### Verification Checklist
- [ ] Product Hunt launch kit (Title, Tagline, Description, 4-5 Gallery Slide specs, Maker Comment).
- [ ] Show HN launch kit (Factual Title, Technical First Comment, Demo-path check).
- [ ] Pre-written honest FAQ responses for common skeptical questions.
- [ ] Compliance & traffic-readiness checklist.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-product-hunt-hackernews-launch.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-product-hunt-hackernews-launch` (Windows) or `~/.gemini/config/plugins/seo-product-hunt-hackernews-launch` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-product-hunt-hackernews-launch/` into `.agents/skills/seo-product-hunt-hackernews-launch` or `.claude/skills/seo-product-hunt-hackernews-launch`.

### Repository Layout / Cấu trúc tệp
```text
seo-product-hunt-hackernews-launch/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-product-hunt-hackernews-launch/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
