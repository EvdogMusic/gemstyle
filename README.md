# Gemstyle (`.gmi.style`, `.gmni.style`, `.gemini.style`)
Gemstyle (`.gmi.style`): a companion stylehint file format for gemtext (`.gmi`) - specification file & reference parser

## Introduction

There's currently no common way to style a `.gmi` document. The developers of gemtext have explicitly expressed that styling will never be added to the `.gmi` file format:
> This is a deliberate decision made in direct service of the guiding principle of user autonomy (see answer 4.2.2). ...
> 
> A "one size fits all" styling system where content looks the same everywhere is guaranteed to perform poorly for a lot of people. A complicated styling system like CSS which can specify different styling for different devices and contexts would not only violate the guiding principle of simplicity of implementation (see answer 4.2.4), it would burden every individual author with the task of making sure their capsule works well everywhere and for everyone. ...
> 
> Defining something like a simplified CSS would also violate the principle that following a link in Geminispace should result in downloading a single file from a single server, known in advance, and that the functionality of any one downloaded file should be in no way influenced by refusing to download any other file (see answer 4.2.2 again).

— *[Project Gemini FAQ - 4.4.4 Why doesn't text/gemini have support for styling?](https://geminiprotocol.net/docs/faq.gmi#444-why-doesnt-textgemini-have-support-for-styling)*

My proposed solution is to add a companion file with the `.gmi.style` extension (leaving `.gmi` files untouched), which supporting clients may (but not must) access from the same folder. This is a quick introduction for Geminispace authors. Client developers will get more out of reading [the spec](gemstyle-specification.md).

Gemstyle, like gemtext, is intentionally small. It exists to let authors style their capsules. Unlike a *stylesheet*, which mandates style expectations, a *stylehint* expresses styling suggestions that clients may honour in whole, in part, or not at all. This means a text-based client that ignores a `.gmi.style` file stays fully compliant, as does a client that accepts only some of its keys and not others. This is consistent with gemtext's principle that rendering is under the exclusive control of the client.

The design goals are similar to gemtext: a format you can learn in a few minutes, parse in a few lines of code, and implement without breaking things.

## What Gemstyle is not

Gemstyle is not:
* part of the gemtext spec. This is a community proposal, not a protocol extension.
* a subset of CSS. There are only 18 properties (excluding version:), 7 simple selectors and 2 levels of specificity (tagged/untagged). It has no media queries, @rules, conditionals, nesting, or id/class tags to differentiate instances of the same element: this is by design.
* a layout language. You can't position elements, set margins, define grids, rearrange elements based in screen width, etc. Some of the experimental keys approach it, but that's not what it's built for.
* mandatory. Adoption is per-client, per-author, opt-in on both sides. A capsule that ships no Gemstyle is valid; a client that ignores Gemstyle, in whole or part, is compliant; a user that disables Gemstyle will not have a broken page.

Further questions are answered on the [FAQ page](gemstyle-faq.md).

## Syntax

Every line in a `.gmi.style` file has the same shape:
``` Gemstyle syntax example
~ [tag] key: value
```
No functions, commas, semicolons, or curly brackets like in CSS. It's real simple and seems to be about half the size of a counterpart CSS file.

A style line begins with the tilde character, `~`. The remainder of the line consists of, in order:
  1. An optional gemtext tag (one of: `#`, `##`, `###`, `*`, `>`, `=>`)
  2. A key from the fixed vocabulary, terminated by `:`
  3. A value from the key's fixed vocabulary

Any amount of whitespace can be added between these components (the parser will just ignore it), but best practice is a single whitespace between each component. Similarly, any line that doesn't start with `~` (including blank lines) is treated as a comment line, so you may add comments freely on new lines. [Here's an example](gemstyle-example.gmi.style).

If you accidentally duplicate a tag-key combination, the last-read value takes precedence.

## The vocabulary

The set of recognised keys is closed and small, 19 in total (12 + 6 experimental + 1 for version). Full details in [the spec](gemstyle-specification.md).

### Light mode background colour (`light-back-color:`)

**Values:** (Any 3- or 4-digit hex code).
* Doesn't accept tags.

### Dark mode background colour (`dark-back-color:`)

**Values:** (Any 3- or 4-digit hex code).
* Doesn't accept tags.

### Light mode font colour (`light-font-color:`)

**Values:** (Any 3- or 4-digit hex code).

### Dark mode font colour (`dark-font-color:`)

**Values:** (Any 3- or 4-digit hex code).

### Font family (`family:`)

**Values:** serif, sans-serif, monospace, cursive, fantasy, system, cjk-serif.

### Font weight (`weight:`)

**Values:** normal, bold.

### Font slant (`slant:`)

**Values:** normal, italic.

### Font size (`size:`)

**Values:** (Any 2dp float between 0.5 and 2.0. Parser converts Int, 1dp, and ≥3dp floats to 2dp float.)

### Font spacing (`font-spacing:`)

**Values:** (Any 2dp float between 0.5 and 2.0. Parser converts Int, 1dp, and ≥3dp floats to 2dp float.)

### Line spacing (`line-spacing:`)

**Values:** (Any 2dp float between 0.5 and 2.0. Parser converts Int, 1dp, and ≥3dp floats to 2dp float.)

### Text align (`align:`)

**Values:** left, center, right, justified.

### Text direction (`direction:`)

**Values:** left-right, right-left, top-bottom, bottom-top.
* Doesn't accept tags.
* Primarily for writing system accessibility.

### Page saturation (`saturation:`) [experimental, GUI-only]

**Values:** (Any 2dp float between 0.5 and 2.0. Parser converts Int, 1dp, and ≥3dp floats to 2dp float.)
* Doesn't accept tags.
* 1.00 is the client's default saturation.

### Scroll behaviour (`scroll-behavior:`) [experimental, GUI-only]

**Values:** none, smooth.
* Doesn't accept tags.
* Smooth (vs. instant) jump between page sections when clicking page section links.

### Load effect (`load-effect:`) [experimental, GUI-only]

**Values:** none, fade-in, slide-up
* Doesn't accept tags.
* Fade-in, or slide-up, effect when loading a page.

### Scroll snap (`scroll-snap:`) [experimental, GUI-only]

**Values:** none, proximity.
* Doesn't accept tags.
* Snaps to `#`, `##`, or `###` if nearby.

### Sticky headings (`sticky:`) [experimental, GUI-only]

**Values:** none, last-heading, all-headers.
* Doesn't accept tags.
* Stickies the most recent heading of any level, or all three levels, to the top of the page.

### Collapsible (`collapsible:`) [experimental, GUI-only]

**Values:** none, passive, active.
* Accepts only `#`, `##`, `###`, and untagged.
* Allows content inside headings to be collapsible, and loads uncollapsed (passive) or collapsed (active). Good for gemlog indeces.

### Gemstyle version number (`version:`)
**Values:** int.int.int
* Doesn't accept tags.
* A future-proofing key. Currently unnecessary. 

That's most of it. One last thing:

### Tagged/untagged specificity

Gemtext tags can be combined with 10 keys to make tagged keys, increasing the total number of unique keys from 19 to 76.
Untagged keys apply to all elements, unless overridden by a tagged key for that element only. For example:
``` tagged keys overriding untagged key
~ # align: center
~ align: right
~ ### align: left
```
* Heading 1 text will be centered
* Heading 3 text will be left-aligned
* Heading 2, Quote, Link, List, and Paragraph text will be right-aligned

The exception is the preformatted text tag, which always remains unstyled.

## Example
Example of a valid, but poor practice, `.gmi.style` file
``` 
~ family:serif
~light-back-color:#FB0
~ saturation: 0.92
~font-spacing: 1.1
~     line-spacing:     1.5
~=> slant:italic
```
*(remember: the parser ignores whitespace)*

In ~120 bytes, the above lines asks clients: "please render this page in a serif face, with a warm orange colour background and a slightly desaturated palette, with a comfortable font spacing, and generous line spacing, and make links italicised". The client gets to decide how to implement it.

## Where to put a Gemstyle file

A `.gmi.style` file is served from the same folder as the `.gmi` file it styles, using case-sensitive identical names, in one of two ways. To style an individual page:
``` File-based Gemstyle location
my-capsule.gmi
my-capsule.gmi.style
```
And to style every page in a folder:
``` Folder-based Gemstyle location
capsule-folder/
├ index.gmi
├ about.gmi
├ capsule-folder.gmi.style
└ gemlog/
  ├ index.gmi
  └ 2026-09-15-thoughts.gmi
```
If both exist, the page Gemstyle is always used instead of the folder Gemstyle.
If you have a `.gmi` file with the same name as its folder, its `.gmi.style` can function both as a page style hint for that page and a folder style hint for every other file in the folder.
For root-level folder-based Gemstyle files, use `root.gmi.style`

There's no nesting function, so `capsule-folder.gmi.style` in the above example does not affect the `.gmi` files inside `gemlog/`. Because Gemstyle files are generally 200-800 bytes (and is unlikely to ever be more than 2kB in practice), and capsules tend to have flatter directory trees than websites and gopherholes, it's recommended you make a copy of your `.gmi.style` inside your subfolders and rename it to `[subfolder].gmi.style`. This property structurally prevents capsule hosts (e.g., smol.pub, midnight.pub, flounder.online) from imposing platform-wide styling on their users.

## Licencing
* The reference parser and example Gemstyle files are released under a BSD 3-Clause license.
* The specification and documentation files are released under a CC BY 4.0 license.

## Links
* [The Gemstyle specification file](gemstyle-specification.md)
* [The Gemstyle FAQ page](gemstyle-faq.md)
* [A Gemstyle file example](gemstyle-example.gmi.style)
* [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
* [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)
