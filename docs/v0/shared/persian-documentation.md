# Persian documentation

Apply these rules to Persian documentation and Persian rewrites, together with [chapter 7](documentation.md). They cover prose, headings, tables, diagrams, captions, exported files and presentations. A request to write or rewrite documentation authorizes only the writing; it does not authorize product, code or configuration changes.

## FA-01 — Tone and explanation

**Applies when:** writing Persian documentation · **Enforcement:** review · **Check:** main behavior leads; no bureaucratic phrasing.

Write formal, fluent Persian, as an informed colleague explaining the subject. Lead with the main behavior or result, then the actor, trigger, system check, condition, timing, outcome and relevant exception; adapt this order to the subject instead of repeating a template. Explain what happens before why.

Use complete, connected sentences, one main subject per paragraph, short topical headings and direct verbs such as «است»، «می‌شود»، «ثبت می‌کند» and «بررسی کنید». Address the reader directly in instructions. Avoid bureaucratic openings such as «لازم به ذکر است»، promotional language, metaphors and staged questions and answers; questions belong only in real FAQs.

## FA-02 — Terms and technical names

**Applies when:** writing Persian documentation · **Enforcement:** review · **Check:** glossary terms used consistently; identifiers unchanged.

Keep a project glossary with the Persian term, English name, short definition and distinctions from related terms. Introduce a concept as `درخواست (Request)` on first use, then use the Persian name where unambiguous; reintroduce it in sections that are read independently. Use approved names consistently across prose, tables, diagrams, UI references and presentations.

Preserve table, field and method names, API paths, status codes, configuration keys, identifiers, links and code exactly, formatted as code. Explain technical concepts in Persian instead of inserting English words in place of verbs or explanations.

## FA-03 — Plain body text

**Applies when:** writing Persian documentation · **Enforcement:** tool + review · **Check:** no inline bold phrases or guillemets in prose.

Do not bold inline phrases, labels or section references, and do not wrap words, names, titles or phrases in Persian guillemets (« », U+00AB and U+00BB) in authored prose. Express emphasis through wording and sentence structure; use real headings for hierarchy.

```markdown
<!-- Before -->
بخش‌های دارای عنوان **«کد Python»** به
<!-- After -->
بخش‌های دارای عنوان کد Python به
```

## FA-04 — Spelling and punctuation

**Applies when:** writing Persian documentation · **Enforcement:** tool + review · **Check:** no non-breaking spaces; correct half-spaces and punctuation spacing.

- Use Persian «ی» and «ک»; consistent spellings such as «تأیید»، «تأخیر»، «تأمین»، «ارتقا»، «بر اساس»؛ and correct half-spaces (U+200C ZERO WIDTH NON-JOINER) in words such as «می‌شود»، «نمی‌کند»، «فعالیت‌ها» and «به‌روزرسانی».
- Use Persian comma `،` and semicolon `؛` in prose.
- After any punctuation mark followed by more text, put exactly one ordinary space (U+0020): `منبع: گزارش`، `API، آماده است`. No trailing whitespace. Keep brackets attached to their contents: `(متن)`.
- Never use non-breaking spaces: no U+00A0, U+202F or `&nbsp;`.
- Between an English word and following Persian text, put exactly one U+0020: `کد ASP.NET Core رفتار`. A half-space does not replace a word-boundary space.
- After an English phrase followed by Persian text, use Persian punctuation where the sentence needs it, and never an English period before the Persian continuation. Keep periods inside identifiers, URLs, code and decimals.
- State units and time zone where relevant; use an explicit date instead of «امروز» or «فردا» in durable documents. Keep distinctions such as rial versus toman and count versus amount.

## FA-05 — Numbers and dates

**Applies when:** writing Persian documentation · **Enforcement:** tool + review · **Check:** Western digits and YYYY-MM-DD dates only.

- Use Western digits `0–9` for all numbers, with `.` as the decimal separator and `,` for thousands grouping: `1,234.56`. Do not use Persian or Arabic-Indic digits, Arabic separators or a slash as a decimal separator.
- Write dates as `YYYY-MM-DD` with `-` separators. Gregorian and Solar Hijri (Shamsi) are both allowed; label the calendar when it may be ambiguous, for example «میلادی: 2026-11-09» or «شمسی: 1405-01-01». Do not use the lunar Hijri calendar or slash-separated dates (`/`, `؍`).

## FA-06 — Layout, fonts and direction

**Applies when:** rendering Persian documentation · **Enforcement:** review · **Check:** rendered output shows RTL text and tables and LTR code.

- Prose is right-to-left. All tables use RTL layout: right-aligned headers and cells, columns ordered right to left, in every output format.
- Use **Vazirmatn** for non-code text (headings, tables, captions, diagrams, notes, embedded English) unless the project has another approved font; record such exceptions.
- Use **Cascadia Code** for code blocks and inline code, with explicit **left-to-right** direction. Left-align code blocks and preserve indentation. Isolate inline code from surrounding RTL text, including inside tables. In HTML/Markdown output configure `pre, code { font-family: 'Cascadia Code', monospace; direction: ltr; }`, `text-align: left` for blocks and bidirectional isolation for inline code. Apply the same through paragraph or run settings in Word and slides.
- Plain Markdown cannot enforce fonts or direction: configure the renderer or CSS and document required fonts and licenses for portable packages.
- One main subject per presentation slide; details go to notes or the reference document.

## FA-07 — Evidence and meaning

**Applies when:** rewriting Persian documentation · **Enforcement:** review · **Check:** product meaning is unchanged.

A rewrite preserves product meaning. Do not copy typos, outdated claims or illustrative scenarios as business rules, or invent values, tools or decisions to fill gaps. Keep limitations next to the claims they affect and record unresolved discrepancies once in the project's decision log. Distinguish publication time, effective time and execution time.

## FA-08 — Pre-delivery checklist

**Applies when:** delivering Persian documentation · **Enforcement:** review · **Check:** every checklist item is confirmed.

- Terminology, actor/condition/timing/outcome, example consistency, evidence for claims, open decisions, units and analytical definitions.
- No inline bold phrases or guillemets; correct spelling and half-spaces.
- One U+0020 after punctuation and at English-to-Persian boundaries; no non-breaking spaces; correct Persian punctuation at those boundaries.
- Western digits, `.` decimals, `,` grouping, `YYYY-MM-DD` dates with calendar labels; no slash dates or lunar Hijri dates.
- In the rendered output: RTL prose and tables, Vazirmatn for text, Cascadia Code with LTR direction and left alignment for code, diagrams legible at display size. Report any rendering limitation.
