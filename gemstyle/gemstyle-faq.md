# Gemtext Style line & Gemstyle FAQ

## Isn't this just mini-CSS? Doesn't adding styling start a slippery slope toward web bloat?

From ['## What Gemstyle is not'](/README.md#What-Gemstyle-is-not) in the Gemstyle guide:

> Gemstyle is not:
>
> a subset of CSS. There are only 18 properties (excluding the version tag, gemstyle:), 7 simple selectors and 2 levels of specificity (tagged/untagged). It has no media queries, @rules, conditionals, nesting, or id/class tags to differentiate instances of the same element: this is by design.

Gemstyle's vocabulary is intentionally capped. Rather than expansion, the 6 experimental keys are candidates for removal. New keys will not be added to 0.x.x, and 1.x.x will not happen without both 1. widespread demand from capsule authors for specific keys, and 2. widespread support from developers of Gemstyle-using clients that such keys can and would be implemented.

## Doesn't this violate the user autonomy principle? / What about accessibility (dyslexia fonts, contrast, etc.)?

Style lines never override a client's accessibility settings. The client can ignore the author's styling, as can the user's disabling/overriding in the client's settings. If a user has selected to use a dyslexia-friendly font in the client, the client ought to follow the user's setting and ignore `~ family:`.

The option being made available to users increases user autonomy.

## Isn't this a protocol extension? Doesn't this break the non-extensibility principle?

Neither the Style line nor Gemstyle are an extension of the Gemini Protocol. The Style line is a community extension of the gemtext file format; Gemstyle is it's own independent vocabulary and file format.

Solderpunk and the Gemtext developers could theoretically add the Style line into the official Gemtext spec today, but this would break their non-extensibility principle; I have no expectation for them to do this and I'd be surprised if they did, as they've been broadly opposed to official format extensions. Rather than demanding that the official file format be changed, this proposal seeks only community adoption from clients and authors.

## Won't styling put pressure on authors to design their pages?

Because there's no box model to 'design', syntax extension is heavily constrained, and implementation of the vocabulary is client-side, style lines are purely decorative hints that degrade gracefully. Authors never have to worry about their stylehints breaking layouts across devices, and should only feel a need to use Gemstyle when a page calls for a particular 'vibe'.

The option being made available to authors increases author autonomy.

## Why embed a Style line in `.gmi` instead of linking to an external `.gmi.style` file (CSS-like)?

External style files would require extra TLS handshakes and network round-trips for each page load (which would frequently result in `51 NOT FOUND` responses). Preventing multiple fetching from happening every single time would require server-side configuration and the extension of Gemini protocol's metadata.

An embedded Style line preserves Gemini's single-request-per-page design and works on any server, at the expense of a single Text line of clutter on non-adopting clients.

## Isn't the Style line showing up as text going to bother readers?

Clients not making use of the Style line may still wish to hide it from their users. Such client developers are encouraged to refer to the [reference Style line stripper](/gemtext-style-line/strip_style_line.py) to guide their own implementation.

## If I put a `.gmi.style` on my capsule, will it affect my `.gmi` files?

You can serve a `.gmi.style` on your capsule as its own file if you want, but it won't have any interaction with any other file. Gemini protocol is built for "a single file from a single server" requests.

If a client reads a `.gmi.style` as text/plain or as text/gemstyle, it'll just display a bunch of Gemstyle Style lines as gemtext Text lines. If it tries to read it as text/gemini, it might accidentally interpret the very last line as a gemtext Style line if it has no whitespace.

## What MIME type does `.gmi.style` use?

Ideally, text/gemstyle. However, because many static servers and hosting platforms default unknown extensions to text/plain, it'll likely be read as text/plain in practice.

## Do `~ direction: top-bottom` and `~ direction: bottom-top` mean vertical writing (e.g. Tategaki, Tagbanwa)?

Yes.

## Do clients need to support vertical writing?

No.

## Why only 3- and 4-character hex codes?

The intent is to mirror Gemini's simplicity of implementation principle. #RGB and #RGBA are sufficent hints to get across what the author's going for. A GUI client can implement the author's colour hint to its chosen 6- or 8-digit precision, and a CLI client can round it to its nearest 256 ANSI colour. Clients can ignore the alpha hex if they don't want to deal with colour transparency.

## How does this interact with existing per-domain theming in Lagrange, GemiNaut, Geopard?

From ['# Client requirements and recommendations'](/gemtext-style-line/gemtext-style-line-specification.md#Client-requirements-and-recommendations) in the Gemtext Style line specification:

> GUI clients that already implement per-domain theming (e.g. Lagrange, Geopard, GemiNaut) are RECOMMENDED to apply properties specified by the Gemtext Style line and algorithmically generate all others.

## Is it okay to write a Style line containing keys that only some clients will understand/use?

Yes: that's the difference between a stylesheet and a stylehint. The client/protocol should be able to use only the keys and values relevant to them and ignore the keys and values that aren't.

## Can I implement Style lines and/or Gemstyle so that it works for other `.gmi`-using protocols (e.g. Spartan, Guppy, Mercury, Titan, Misfin, Scroll)? Can I use the `.gmi.style` file format for a different purpose?

Sure! Just follow the licences.

## Can a `.gmi.style` file contain anything dangerous?

The reference parser validates all keys and values against a closed whitelist, so clients whose parsers follow the reference parser will ignore any malformed line. The most dangerous thing you might get is hostile author styling (e.g. `~ light-back-color: #F00` +
`~ light-font-color: #0F0`, `~ light-back-color: #FFF` + `~ light-font-color: #FFF0`)

## How is hostile styling prevented?

From [# Client requirements and recommendations](/gemstyle/gemstyle-specification.md#client-requirements-and-recommendations):

> Clients that implement any colour related key (`*-color:` or `saturation:`) SHOULD follow [WCAG colour guidelines](https://www.w3.org/TR/WCAG21/#distinguishable) to determine what contrast ratios and alpha transparency levels are harmful to user accessibility, and MUST automatically ignore any such harmful stylehints before they reach the user.

And from [# Client requirements and recommendations](/gemtext-style-line/gemtext-style-line-specification.md#client-requirements-and-recommendations) in the Gemtext Style line specification:

> Clients adopting Gemtext Style lines MUST provide users the option to disable its styling effects. This disabling feature SHOULD be available per-page, per-site, and globally.

## I believe that Gemini shouldn't have author styling, even optionally.

Gemstyle isn't for you: it's for those who believe it should. Either use a client that ignores or hides Gemtext style lines, or disable it in a client that does.

## I believe that Gemini should be styled optionally. What can I do?

Here are my recommendations:

- Check out the [Gemstyle vocabulary](/gemstyle/gemstyle-specification.md#vocabulary) and try creating your own `.gmi.style` file(s).
- Run them through [gemstyle_minifyunminify.py](/gemstyle/gemstyle_minifyunminify.py) to minify them into a Gemtext Style line, and paste it as the final line of your `.gmi` page(s).
- Ask your client's developers to recognise the Gemtext Style line, and the Gemstyle vocabulary (in whole or in part). If you know how to code, you can use the reference files here as a guide to create the branch yourself.

## Links

- [The Gemstyle guide](/README.md)
- [The Gemtext Style line specification](/gemtext-style-line/gemtext-style-line-specification.md)
- [The Gemstyle specification](/gemstyle/gemstyle-specification.md)
- [A Gemstyle file example](/gemstyle/examples/gemstyle-example.gmi.style)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)

© 2026 Evdog. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en).