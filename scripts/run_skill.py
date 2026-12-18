#!/usr/bin/env python3
"""Python runner and input validator for seo-product-hunt-hackernews-launch."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "322",
  "slug": "seo-product-hunt-hackernews-launch",
  "title": "Crafting Authentic Launch Posts for Product Hunt and Hacker News",
  "description": "Prepares differentiated, community-native launch assets for Product Hunt and Show HN, avoiding marketing hype while maximizing technical credibility, feedback, and signups.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Product & Technical Stack",
      "detail": "What the product does, how it works under the hood, repo/demo URL, and key engineering trade-offs."
    },
    {
      "field": "Maker Story & Motivation",
      "detail": "What specific problem forced you to build this and what existing tools got wrong."
    },
    {
      "field": "Target Launch Platforms",
      "detail": "Product Hunt only, Show HN only, or staggered multi-platform launch."
    },
    {
      "field": "Offer & Access Model",
      "detail": "Free tier, open-source license, interactive playground, or launch promo code."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Craft Platform-Native Titles and Taglines",
      "actions": [
        "For Product Hunt: write a 60-char tagline stating the concrete outcome in plain English (no buzzwords).",
        "For Show HN: write a dry, factual title (`Show HN: [Name] - [what it technically does in <= 80 chars]`)."
      ]
    },
    {
      "stepTitle": "Write the Maker Comment and Show HN Intro",
      "actions": [
        "Draft the Product Hunt Maker Comment covering: the origin problem, how it works, who it is for, and 2 specific questions inviting feedback.",
        "Draft the Show HN first comment covering: motivation, technical architecture, known limitations/what is missing, and how to test without friction."
      ]
    },
    {
      "stepTitle": "Plan Visual Assets and Frictionless Demo Path",
      "actions": [
        "Outline 4-5 Product Hunt gallery slides showing real UI, before/after workflow, and a 45-second silent-friendly demo video.",
        "Verify the Show HN landing page loads fast, requires no signup wall to understand/try, and handles traffic spikes."
      ]
    },
    {
      "stepTitle": "Prepare Honest FAQ & Objection Responses",
      "actions": [
        "Pre-draft calm, non-defensive answers to predictable questions ('Why not just use X?', 'How is this different from open-source Y?', 'Pricing justification').",
        "Assign launch-day comment monitoring so every thoughtful comment receives a direct maker reply."
      ]
    },
    {
      "stepTitle": "Set Up Attribution and Post-Launch Capture",
      "actions": [
        "Configure clean referral tracking and a lightweight welcome banner or feedback prompt for launch visitors.",
        "Plan a follow-up changelog/email to new signups within 48 hours."
      ]
    }
  ],
  "rules": [
    "Show HN Rule: Zero superlatives ('revolutionary', 'AI-powered magic', 'best'); state facts, stack, and trade-offs.",
    "PH Tagline Cap: <= 60 characters; Description <= 260 characters.",
    "Zero Manipulation Rule: Invite people to check out the launch and leave honest feedback; never ask for upvotes."
  ],
  "pitfalls": [
    "Posting marketing-speak on Hacker News, triggering instant flags and skeptical pile-ons.",
    "Gating the entire Show HN experience behind a 'Book a Sales Demo' or mandatory credit-card wall.",
    "Disappearing for 4 hours after posting instead of actively answering early comments."
  ],
  "checklist": [
    "Product Hunt launch kit (Title, Tagline, Description, 4-5 Gallery Slide specs, Maker Comment).",
    "Show HN launch kit (Factual Title, Technical First Comment, Demo-path check).",
    "Pre-written honest FAQ responses for common skeptical questions.",
    "Compliance & traffic-readiness checklist."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
