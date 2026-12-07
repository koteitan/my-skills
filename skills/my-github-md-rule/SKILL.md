---
name: my-github-md-rule
description: Apply the user's selected README language and navigation-link convention. Use only when the user explicitly asks to use `my-github-md-rule` (including `$my-github-md-rule`) in the current request; do not trigger merely because the request concerns GitHub or Markdown documentation.
---

# GitHub Markdown Rules

Apply this skill only after the user explicitly invokes `my-github-md-rule`.

## Select a mode

Accept a mode by number or name. If the user explicitly invokes the skill without selecting a
mode, ask them to choose mode 1 or 2 before generating files.

| No. | Mode | `README.md` | Other language files | Back link |
| ---: | --- | --- | --- | --- |
| 0 | default | normal behavior | none | no |
| 1 | single-language | the document language | none | yes |
| 2 | multilingual | the main language | `README-<code>.md` for each other language | yes |

Mode 0 describes normal behavior when the user does not invoke this skill. Do not apply any
skill-specific file pairing, naming, or navigation-link rule in mode 0.

Only modes 1 and 2 are active invocations of this skill.

The former modes 1--4 named fixed languages. Treat the former modes 1 and 2 as mode 1, and the
former modes 3 and 4 as mode 2.

## Decide the languages

This skill does not fix any language. Decide the languages with the user for each task:

- Mode 1: the language of the document.
- Mode 2: the main language (the language of `README.md`) and the other languages.

If the request does not name them, ask the user before generating files. Write each language as
its ISO 639-1 code (for example `ja`, `en`, `zh`) in file names.

## Generate files

- In mode 1, generate only `README.md` in the document language.
- In mode 2, generate `README.md` in the main language and `README-<code>.md` in each other
  language.
- In mode 2, keep the contents of all language files equivalent. Translate the words inside
  math (`\text{...}`) too, and keep the rest of the math unchanged.
- Treat `README.md` as the main file GitHub renders by default.
- For non-README documents, apply the same naming pattern: the main file is `<name>.md`, and
  each translation is `<name>-<code>.md`.

## Add navigation links

In modes 1 and 2, put a Back link at the top of every generated Markdown file. Point it to the
main README in the parent directory:

```markdown
[← Back](../README.md)
```

If the parent directory has no `README.md`, point to the `README.md` of the nearest ancestor
directory that has one, for example `../../README.md`.

In mode 2, add one language link per language on the same line. Every language file of a
document carries the same line.

- Write every caption in the line in English, whatever the language of the file: `← Back`, and
  the English name of each language (`English`, `Japanese`, `Chinese`, ...).
- Order the language links alphabetically by caption.

For example, with main language `zh` and other languages `ja` and `en`:

```markdown
[← Back](../README.md) | [Chinese](README.md) | [English](README-en.md) | [Japanese](README-ja.md)
```

For non-README documents, replace the language-link filenames with the corresponding
`<name>.md` and `<name>-<code>.md` filenames.

## Check for cross-language link mistakes

`scripts/check-link-lang.py` flags links where a file's language does not match the
language variant it points to -- for example a `README-ja.md` linking to a subdirectory's
`README.md` (main language) when a `README-ja.md` sibling exists there. Navigation and
language-switcher links are recognized by their text and skipped, and single-language
documents (no same-language sibling on disk) are never flagged.

Pass the main language of the task, so the checker knows which language a bare `README.md` is
in. A two-letter `-<code>` suffix names its language when the bare `<name>.md` is in the same
directory, or when the code is listed with `--langs`. Any other name, such as `03-bm4-wo.md`,
is in the main language.

```sh
python3 scripts/check-link-lang.py --main <code> [--langs <code>,<code>] <path...>
```

The former options `--mode 3` and `--mode 4` are still accepted. Paths may be files or
directories (recursed); the default is the current directory. The checker exits 1 when it finds
a mismatch and 0 otherwise. Mode 1 is single-language, so there is nothing to cross-check.
