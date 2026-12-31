Version 0.2.3

# Introduction

There's currently no common way to style a gemtext (`.gmi`) document. The developers of gemtext have explicitly expressed that styling will never be added to the `.gmi` file format:

> This is a deliberate decision made in direct service of the guiding principle of user autonomy (see answer 4.2.2). ...
>
> A "one size fits all" styling system where content looks the same everywhere is guaranteed to perform poorly for a lot of people. A complicated styling system like CSS which can specify different styling for different devices and contexts would not only violate the guiding principle of simplicity of implementation (see answer 4.2.4), it would burden every individual author with the task of making sure their capsule works well everywhere and for everyone. ...
>
> Defining something like a simplified CSS would also violate the principle that following a link in Geminispace should result in downloading a single file from a single server, known in advance, and that the functionality of any one downloaded file should be in no way influenced by refusing to download any other file (see answer 4.2.2 again).

— _[Project Gemini FAQ - 4.4.4 Why doesn't text/gemini have support for styling?](https://geminiprotocol.net/docs/faq.gmi#444-why-doesnt-textgemini-have-support-for-styling)_

To preserve user autonomy, avoid a "one size fits all" styling system, maintain simplicity of implementation, and preserve "a single file from a single server" requests, my proposed solution is:

- a singular gemtext **'Style line'** as the final line of a `.gmi` file.
- The **Gemstyle** vocabulary (explained below).

A client that reads a Style line as a Text line stays fully compliant, as does a client that reads the Style line only to dismiss it, or a client that accepts only some Gemstyle style keys and ignores others. This is consistent with Project Gemini's principle that rendering is under the exclusive control of the client.

Authors may use the the easy-to-read Gemstyle stylehint file format (`.gmi.style`) to write their styling suggestions, and minify it into a gemtext Style line.
Unlike a style*sheet*, which mandates style expectations, a style*hint* expresses styling suggestions that clients may honour in whole, in part, or not at all.

Gemstyle, like gemtext, is intentionally small and the design goals are similar: a vocabulary you can learn in a few minutes, parse in a few lines of code, and implement without breaking things.

This is a quick introduction for Geminispace authors. Client developers will get more out of reading the [the Gemtext Style line](/gemtext-style-line-specification.md) and [Gemstyle specs](/gemstyle/gemstyle-specification.md).

# What Gemstyle is not

Gemstyle is not:

- a protocol extension. This is a community format extension proposal.
- mandatory. Adoption is per-client, per-author, **opt-in on both sides**. A capsule with no style line is valid; a client that ignores style line, in whole or part, is compliant; a user that disables gemstyle will not have a broken page.
- a subset of CSS. There are only 18 properties (excluding the version tag, `gemstyle:`), 7 simple selectors and 2 levels of specificity (tagged/untagged). It has no media queries, @rules, conditionals, nesting, or id/class tags to differentiate instances of the same element: this is by design.
- a layout language. You can't position elements, set margins, define grids, rearrange elements based on screen width, etc. Some of the experimental keys approach it, but that's not what it's built for.

Further questions are answered on the [FAQ page](/gemstyle/gemstyle-faq.md).

# Gemstyle Syntax

Every line in a `.gmi.style` file has the same shape:

```Gemstyle syntax example
~ [tag] key: value
```

No functions, commas, semicolons, or curly brackets like in CSS. It's real simple and approximately half the size of a counterpart CSS file.

The Gemstyle Style line consists of, in order:

1. The tilde character `~`
2. An optional Gemtext tag (one of: `#`, `##`, `###`, `*`, `>`, `=>`)
3. A key from the fixed vocabulary, including its terminal `:`
4. A value from the key's fixed vocabulary

Any amount of whitespace can be added between these components (the parser will just ignore it), but best practice is a single whitespace between each component. Similarly, any line that doesn't start with `~` (including blank lines) is treated as a comment line, so you may add comments freely on new lines. [Here's an example](/gemstyle/examples/gemstyle-example.gmi.style).

If you accidentally duplicate a tag-key combination, the last-read value takes precedence.

## Minification for the Gemtext Style line

The `.gmi.style` file is not for readers; its to assist authors. Gemini Protocol has a rule that requests get "a single file from a single server" and is not built to cache files. Styling being in a separate file would require the multiple fetches every page visit, which is against the design principles of Gemini. To make your styling available for readers, the file is minified to a single Gemtext Style line.

Here's an example of a valid, but poor practice, `.gmi.style` file:

```
~ family:serif
~light-back-color:#FB0
~ saturation: 0.92
~font-spacing: 1.1
~     line-spacing:     1.5
~=> slant:italic
```

_(remember: the parser ignores whitespace)_

This minifies to a Gemtext Style line:

```
~family:serif;light-back-color:#FB0;saturation:0.92;font-spacing:1.1;line-spacing:1.5;=>slant:italic
```

which is then placed as the FINAL line of the `.gmi` file. No whitespace is permitted in the Gemtext Style line.

In only 100 bytes, this line asks clients: _"please render this page in a serif face, with a warm orange colour background and a slightly desaturated palette, with a comfortable font spacing, and generous line spacing, and make links italicised"_. It's fully up to the client to decide if, and how, to implement these requests. Not recognising it at all means the line will show as plaintext, but clients that don't wish to use the Style line may choose to [implement recognition simply for the purpose of hiding it from view of the user](/gemtext-style-line/strip_style_line.py).

# The vocabulary

The set of recognised keys is closed and small, 19 in total (12 + 6 experimental + 1 for version; full details in [the Gemstyle spec](/gemstyle/gemstyle-specification.md)). They are as follows:

- Gemstyle version number (`gemstyle:`)
- Light mode background colour (`light-back-color:`)
- Dark mode background colour (`dark-back-color:`)
- Light mode font colour (`light-font-color:`)
- Dark mode font colour (`dark-font-color:`)
- Font family (`family:`)
- Font weight (`weight:`)
- Font slant (`slant:`)
- Font size (`size:`)
- Font spacing (`font-spacing:`)
- Line spacing (`line-spacing:`)
- Text align (`align:`)
- Text direction (`direction:`)
- Page saturation (`saturation:`) [experimental, GUI-only]
- Scroll behaviour (`scroll-behavior:`) [experimental, GUI-only]
- Load effect (`load-effect:`) [experimental, GUI-only]
- Scroll snap (`scroll-snap:`) [experimental, GUI-only]
- Sticky headings (`sticky:`) [experimental, GUI-only]
- Collapsible headings (`collapsible:`) [experimental, GUI-only]

That's most of it. One last thing:

# Tagged/untagged specificity

Gemtext tags can be combined with 10 of the keys to make tagged keys, increasing the total number of unique keys from 19 to 76.
Untagged keys apply to all elements, unless overridden by a tagged key for that element only. For example:

```tagged keys overriding untagged key
~ # align: center
~ align: right
~ ### align: left
```

- Heading 1 text will be centered
- Heading 3 text will be left-aligned
- Heading 2, Quote, Link, List, and Paragraph text will be right-aligned

The exception is the preformatted text tag, which always remains unstyled.

# Adoption

Gemtext style lines take effect when adopted by both an author and a client:

- **Non-adopting Client, Non-adopting Author:** Unstyled `.gmi`.
- **Adopting Client, Non-adopting Author:** Unstyled `.gmi`.
- **Non-adopting Client, Adopting Author:** Unstyled `.gmi`; the Style line appears as a Text line.
- **Adopting Client, Adopting Author:** Styled `.gmi`, at the client's and user's discretion.

# Licencing

- The code files (.py scripts, example files) are released under a BSD 3-Clause license.
- The non-code files (specification and documentation files) are released under a CC BY 4.0 license.

# Links

- [The Gemtext Style line specification](/gemtext-style-line/gemtext-style-line-specification.md)
- [The Gemstyle specification](/gemstyle/gemstyle-specification.md)
- [The Gemstyle FAQ page](/gemstyle/gemstyle-faq.md)
- [A Gemstyle file example](/gemstyle/examples/gemstyle-example.gmi.style)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)

© 2026 Evdog. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en).
