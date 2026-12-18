#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
