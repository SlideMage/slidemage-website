# TikZ drawing

![](icon.svg){ width="64" } Draw shapes, arrows and text on the slide preview; the slide gets plain TikZ you can edit by hand.

!!! success "Nothing leaves your computer"
    This plugin contacts no network service.

## Requirements

Nothing beyond SlideMage.

Works with SlideMage &gt;=1.2.

## Installing

In SlideMage: **Settings → Plugins** or **Help → Plugins…**.

By hand: download [TikZ drawing 1.0.4](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.4/tikz-draw-1.0.4.smplugin) (251 kB), then choose **Settings → Plugins → Install from file…**.

## About this plugin

Draw on the slide preview in [SlideMage](https://slidemage.org/): rectangles, ellipses, circles, diamonds, triangles,
lines, arrows, block arrows and text, placed with the mouse, moved and resized with handles. The plugin writes the
drawing into the slide as one block of plain TikZ, in millimeters from the page's top-left corner, which you can edit
by hand; the next time you draw, your edits are kept.

*A flow chart drawn on a slide: two boxes and a diamond joined by lines pinned to them, with labels and one bent below, and a bent red arrow with a note; the diamond is selected and the drawing palette is above the page*

The picture is the slide as SlideMage typesets it, with the editor's palette and the selected diamond's handles on
top; `tools/readme_images.py` makes it again.

The plugin brings six slides for the SlideMage manual (`manual/`): the toolbar, each tool with its button and
an example of what it draws, style and steps, pinning, and turning, arranging and describing shapes.
`tools/manual_images.py` makes their pictures and descriptions (`manual/media/`) again, typeset by SlideMage.

- **Draw** with the button above the preview: pick Rectangle (R), Ellipse (E), Diamond (D), Triangle (A), Line (L)
  or Block arrow (B) and
  drag (a block arrow from its tail to its point), or click for a default size. Positions snap to 0.5 mm; hold Shift for a square, a circle or a straight line, Alt to place freely.
- **Change** a shape with Select (V): drag it to move it, drag a handle to resize it (past the opposite side
  it turns the box over), nudge it 1 mm with the arrow keys (5 mm with Shift), remove it with Delete.
- **Select several** shapes: Shift-click adds a shape to the selection or takes it out, dragging a frame over an
  empty part of the page selects the shapes it holds whole (with Shift, as well as those selected), Ctrl+A selects
  all. Drag one of them to move them all (a line pinned to a box that moves along stays pinned); the arrow keys,
  Delete, copy and cut, and the color, thickness, line style and fill menus act on all of them; a click on one
  selects only that one. A pasted group stays selected.
  Several selected shapes have one frame around them: drag its corner or side handles to resize them together (from
  the opposite corner or side; Shift keeps the proportions), or its round handle to turn them together about the
  frame's middle (Shift: in steps of 15°). Lines turn and stretch by their ends; text keeps its size; lines pinned
  between the shapes stay pinned.
- **Line up** shapes: while you drag a shape (or several), an edge or middle that comes within a few pixels of
  another shape's edge or middle, or the page's, snaps onto it and a magenta guide shows it (Alt drags freely; a
  text lines up by its point). With several shapes selected, Align and distribute in the right-click menu lines
  them up on the left, center, right, top, middle or bottom, or spaces three or more evenly across or down (the
  outermost two stay). Shapes with a pinned end or side stay where their pins put them.
- **Diamonds and triangles** fill their box (a triangle's point at the top middle) and are written as a closed path
  of their corners, `(20,10) -- (30,15) -- (20,20) -- (10,15) -- cycle`; they take a fill, rounded corners and
  text like a rectangle (the text wraps at half the width), and lines pin to their corners and center. Their sides
  do not pin to words.
- **Rotate** a rectangle, diamond, triangle, ellipse or text: drag the round handle above it (Shift: in steps of
  15°), or pick Rotate in the right-click menu (a quarter turn either way, or upright again). It is written as
  `\draw[rotate around={30:(50,40)}] ...` about its middle, its text turned with it (`rotate=30`). A turned shape's
  sides do not pin to words, and lines pin only to its center (a rectangle's also to its first and last corner).
- **Text** on its own: pick Text (T) and click where it goes, type it, and it is written as
  `\node[align=center] at (x,y) {...}`, centered there; its color comes from the color menu, and it has a size and
  a line spacing like a shape's text. Drag it to move it; empty its text to remove it.
- **Label** a line: select it and press the Text button or double-click it. The label is written halfway along
  the line as `node[midway, sloped, above, align=center] {...}`, turned to the line's slope; it sits above the line,
  below it or on the line (text dialog, or Label place in the right-click menu), with the text's color, size and
  line spacing.
- **Curve** a line: drag the round handle in its middle sideways and the line bends into an arc, written as
  `(a) to[bend left=30] (b)` (`bend right`, and past 90 degrees a `looseness`). Drag it back onto the straight
  line, or pick Straighten in the right-click menu, to straighten it.
- **Kinks:** right-click a line and pick Add a kink here (a line has up to two from the menu), and it becomes a
  polyline written as plain TikZ, `(a) -- (50,30) -- (50,60) -- (b)`; hand-written polylines (any number of points)
  are read as lines too. Drag a kink's diamond handle to move it, right-click it for Remove this kink; Straighten
  removes them all. Right-angle elbow makes a line with one or two kinks whose segments run level and upright by
  turns; Right angles at the kinks does the same for a line with any number of kinks (a hand-written one too),
  keeping its ends and moving each kink as little as it takes. Such a line stays right-angled when you drag an end or
  a kink (hold Shift to move a kink freely). When an
  end is pinned to a word or a shape, the kink next to it is tied to it by a `let` path
  (`let \p1 = (tdw1.south), \p2 = (80,60) in (\p1) -- (\x1,60) -- (\p2)`), so the right angle survives the word moving
  when the text reflows. Kink rounding sets TikZ's `rounded corners`. A label sits halfway along the longest
  segment (where the label was first put); a kinked line offers only its ends to pin other lines to, and is not bent.
- **Text in shapes:** a rectangle, an ellipse or a block arrow can hold text: select it and click the Text button,
  or double-click it. One line per line; a bare %, # or & is escaped for you, and LaTeX works (`$x^2$`,
  `\textbf{...}`). It is written as a node in the shape's middle, `($(20,30)!0.5!(60,50)$) node[align=center,
  text width=36mm] &#123;...&#125;`, wrapping at the shape's width less 2 mm a side (for a shape with a pinned side or end TikZ works the width out:
  `text width={max(5mm,abs(\x2-\x1)-4mm)}`, a rectangle's corners first put in `\p1` and `\p2` by a `let`). A see-through fill leaves the text opaque.
  The text dialog also sets the text's color (the outline's by default, any color of the color menu, or a custom
  one), size (LaTeX's \tiny to \Huge) and line spacing (0.8 to double), and whether it wraps at the shape's width (on by default; off, it breaks
  only at your line breaks, which suits an ellipse). Ctrl+B and Ctrl+I put the selection in \textbf&#123;&#125; or
  \textit&#123;&#125;. Written as `text=...` and `font=\small\linespread{1.5}\selectfont` in the node's options.
- **Right-click menu:** besides cut, copy, paste, delete and the drawing order, it offers everything the shape can
  carry: line color, thickness, line style, arrow tips (lines), fill and transparency and corner rounding (where they
  apply), Text…, and with text its color, size, line spacing and wrapping.
- **Line styles:** solid, or TikZ's dashed, densely dashed, loosely dashed, dotted, densely dotted or loosely dotted,
  for any shape's outline or line, from the line style button; new shapes take the last one picked.
- **Fill and corners:** a rectangle, an ellipse or a block arrow can be filled with any color the outline can have,
  with a transparency (0 to 100 %); a rectangle's or block arrow's corners can be rounded (a radius in mm). Written as
  `fill=...`, `fill opacity=...`, `rounded corners=...mm`. The buttons show only for the shapes they apply to.
- **Block arrows:** a broad arrow that can be filled, drawn as one closed TikZ path of its seven corners. Besides its
  tail and point, drag the head's corner to change the head's length and width, and the handle on the shaft's side
  to change the shaft's width.
- **Copy, cut and paste** the selected shape with Ctrl+C, Ctrl+X and Ctrl+V or the right-click menu. The clipboard gets
  the shape's TikZ line (with the color definition of a custom color), so it also pastes into the Source view, and
  TikZ lines copied from there paste as shapes. Pasted on the same slide, a copy lands 5 mm right of and below the
  original and keeps its reveal steps; on another slide it lands in the same place and shows on every step.
- **Style:** SlideMage's marker red, 1 pt and no fill for new shapes (shapes written before keep the picture's `thick`, 0.8 pt). Pick another color (red, black, any of
  the deck's theme colors, or a custom color) and another thickness (0, 0.5, 1, 1.5 or 2 pt, shown as lines of that width, or any number
  of points under Other…; 0 pt is TikZ's thinnest line) per shape; the menus tick the current choice, and new shapes take
  the last style you picked. A shape stays selected after a change, for the next one: several changes can be made in
  a row without waiting for the render each one asks for. Every menu entry has a tooltip.
  Theme colors show as the deck's theme sets them (with SlideMage 1.2.2 or later; before that, SlideMage's defaults).
- **Arrow tips:** a new line has none; the tip button (shown for lines only) gives each end its own: Stealth, TikZ's
  own `->`, Latex, Triangle, Kite, a filled circle, a bar across the line, or none, drawn large in the menu so their shapes can be told apart. New lines take
  the last tips you picked. Tips grow with the line's thickness as TikZ draws them, and the preview's outline of a
  new line shows the same tips at the same size.
- **Pinned to words:** drag a line's end onto a word of the slide: the word is outlined, and dropping the end
  there pins it. The plugin wraps the word in `\SMTikzword{tdw1}{...}` and writes the end as that node at the anchor
  nearest where you dropped it (`(tdw1.south)`, `(tdw1.north east)`, ...), so the line follows the word when the
  text reflows. A word in math (`$...$`, `\(...\)`, `\[...\]`, `equation`, `align`, ...) is wrapped as
  `\SMTikzword{tdw1}{$0.04$}`, as TikZ sets a node's content as text, so it keeps its math font.
  A line's first end pinned to a word stops 1 mm short of it (`shorten <=1mm` or `shorten >=1mm`, its
  tip too); right-click the line for Gap at pinned ends (none, 0.5 to 3 mm, or any), which applies to its pinned ends
  only. A pinned end has a dot. Drag it off the word, or move the whole line, and it is free again; a word
  nothing points at any more is unwrapped. A line with no reveal steps pinned to a word that appears on a later step
  (`\deckreveal[2]{...}`, `\visible<2->{...}`, `\item<2->`) appears from that step too. Lines you write by hand to
  any `\SMTikzword` or `\SMTikzmark` node are shown as pinned. An end dropped within 3 mm of a word (just
  below or beside it) is pinned to the nearest one. Rectangles and ellipses pin the same way: a
  corner handle dropped on a word puts both its sides there (`(tdw1.south east)`), a side handle only that side
  (`(20,0 |- tdw1.south)`); an ellipse with a pinned side is written as a `let` path between its box's corners
  (calc). Dragging a handle frees only the sides it moves; moving the whole shape frees all. Pinned corners and sides
  have a dot. A block arrow's tail and point pin like a line's ends; it is then written as a `let` path from which
  TikZ works out its corners (calc). The pin button, shown while a shape that can be pinned is selected, or the P key
  turns pinning off and on; holding Ctrl while dragging does the opposite for that drag (places the handle freely, or
  pins it while pinning is off). Shift never pins. While a fresh render's words are still being read, a note beside
  the pointer says pinning has to wait.
  Needs SlideMage 1.2.2-beta.2 or later (the page's words).
- **Pinned to images** (SlideMage 1.3.7 or later): while you drag a line's or block arrow's end, or a rectangle's or
  ellipse's handle, the corners, side middles and center of the slide's images show as small rings. Drop it within
  2.5 mm of one and it is pinned there: when the image moves or changes its size, the shape follows. Anywhere else in
  an image the end stays free, so an arrow can point at a part of a chart. Works for images placed with
  `\includegraphics` (also inside a TikZ node), which the plugin wraps as `\SMTikzword{tdw1}{\includegraphics...}`, and
  with `\cornerfigure`, `\fitfigure` and `besidefigure`, which get `node={name=tdw1}` among their options; the name goes
  once nothing is pinned to the image any more. Not for images placed by `\sectionfigure` or `sideimageframe`, logos,
  and several images of exactly the same size of which a reveal step shows only some. A first end pinned to an image
  stops 1 mm short of it, also a block arrow's; Gap at pinned ends in the right-click menu changes that. A block
  arrow's gap is written with calc, `\p1 = ($ (tdw1.east) !1mm! (tdw2.west) $)`. A word under the pointer wins over an
  image's ring, a shape's point over both.
- **Ends pinned to other shapes:** while you drag a line's or block arrow's end, the points of the other shapes show
  as small rings: a rectangle's, ellipse's or text's corners, side middles and center, a line's or block arrow's
  ends and middle. Drop the end within 2.5 mm of one and it is pinned there (the ring fills): when that shape moves or is
  resized, the end follows. The shape gets a name (`tds1`) and writes its two points as coordinates,
  `(20,30) coordinate (tds1-a) rectangle (60,50) coordinate (tds1-b)`; the end refers to them, `(tds1-a |- tds1-b)`
  for the bottom left corner, `($(tds1-a)!0.5!(tds1-b)$)` for the center. Text on its own names its node and takes
  the node's corners, so the line meets the text where TikZ sets it: `\node[align=center] (tds1) at (60,40) &#123;...&#125;
  (tds1.north west) coordinate (tds1-a) (tds1.south east) coordinate (tds1-b);`. TikZ knows a coordinate only once its shape
  is drawn, so a pinned shape is kept after the shapes it is pinned to in the drawing order, and on no reveal step
  they are not drawn on. The same goes for a word in another shape's text or label. Deleting a shape frees the ends pinned to it where they were; a shape cannot be pinned to one
  that is (through others) pinned to it, or to a word of its text: a note beside the pointer says so, and the end is
  placed freely. Pinning to words takes second place: a shape's point near the end wins. The
  pin button, Ctrl and Shift work as for words. A rectangle's or ellipse's own handles pin only to words and
  images.
- **Slides with pauses:** when `\pause` or `\conditionalpause[...]` comes before the drawing, its block starts with
  `\onslide<1->`, so its shapes show on every step, in place (without it, the drawing after the pauses showed only on
  the last step); each shape's own steps (Shown on steps) still apply. A line pinned to a word after pauses shows from
  that word's step on.
- **Drawing order:** later shapes lie on top of earlier ones. Move the selected shape with the order button: Bring
  forward (PgUp) or Send backward (PgDn) one step at a time, Bring to front (Shift+PgUp) or Send to back
  (Shift+PgDn).
- **Reveal steps:** the selected shape has a row of step buttons, one per reveal step of the slide: a step it shows on
  is filled, a step it is hidden on an empty dashed box with its number struck through, and the step on show has a
  bold border. Click a step to show or hide the shape there; **+** shows it only from a new step on.
  Shapes hidden on the step on show are drawn faint. A shape shown on the slide's last step is written with
  `\deckrevealfinal` (the instructor deck builds it step by step, the other versions show it at once); a shape hidden
  on the last step with `\deckonly<...>[instructor]`, so the versions that show only the final page leave it out.
- **Pictures with a description:** a diagram that carries information should have a description, for screen
  readers, the slide's transcript and the PDF's tags. Select its shapes and press the picture button (or pick *Make
  one picture with a description* in the right-click menu): they become one picture, written as SlideMage's
  `tikzillustration` with the id `<slide id>-tikz` (`-tikz2`, ... for more on a slide). The Images page lists it as
  `tikz:<id>`, where you write its description or let the AI draft one from a rendering of the picture alone. A
  click on one of its shapes selects the whole picture (a dotted frame shows its name), a second click that shape
  alone. Combining shapes with one already in a picture adds them to it; the picture button, or *Take out of the
  picture*, takes the selected shapes out again, and a picture without shapes is gone. A picture is complete in
  itself: its lines pin only to its own shapes (an end pinned to a word or to a shape outside comes free), while the
  slide's other lines may pin to it. Pictures lie under the slide's other shapes.
- **On top:** the drawing is typeset last in the frame, so it lies over the slide's text, pictures and blocks.
- **Undo** is the Source view's: every change is one undo step there. Esc or the close button (X) leaves drawing.

The preview shows a new shape at once, as an outline, until the slide has been typeset again with it; with SlideMage
1.2.2-beta.2 or later the plugin has the slide typeset again after every change, even when rendering after each save is off.
A pinned slide version, or a page that is not the slide's own, cannot be drawn on; the toolbar says why.

Needs SlideMage 1.2 or later; the deck's colors, every step button and use without a restart after install need 1.2.2,
the new render after each change and pinning to words 1.2.2-beta.2.

## Screenshots

![TikZ drawing screenshot 1](screenshots/01-drawing.png){ loading=lazy }


## Versions

| Version | SlideMage | Released | Download |
|---|---|---|---|
| 1.0.4 | &gt;=1.2 | 2026-12-22 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.4/tikz-draw-1.0.4.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/tag/v1.0.4) |
| 1.0.3 | &gt;=1.2 | 2026-12-22 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.3/tikz-draw-1.0.3.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/tag/v1.0.3) |
| 1.0.2 | &gt;=1.2 | 2026-12-20 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.2/tikz-draw-1.0.2.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/tag/v1.0.2) |
| 1.0.1 | &gt;=1.2 | 2026-12-18 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.1/tikz-draw-1.0.1.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/tag/v1.0.1) |
| 1.0.0 | &gt;=1.2 | 2026-12-16 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/download/v1.0.0/tikz-draw-1.0.0.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-tikz-draw/releases/tag/v1.0.0) |

## Changelog

### v1.0.4

*2026-12-22 · patch*

A shape pinned to a word in another shape's text no longer stops the slide from compiling ("No shape named `tdw1' is known"): it is now written after that text, as for pins to a shape's points. A drawing that already has the wrong order is put right the next time you change it. If you drag an end onto a shape that is already pinned to the one you are dragging, directly or through others, a note beside the pointer now says that it cannot be pinned there; the end is placed freely.

### v1.0.3

*2026-12-22 · patch*

Two fixes. A new drawing no longer moves the slide's content: before, on slides whose content ends in text or a picture in a line of text (centered slides and figure slides above all), the image could shift by several points, or a source line disappear. Drawings already on your slides keep their form; if one shifts its slide, cut all its shapes and paste them again. A slide with a comment that starts like the drawing's own (the plugin's manual slides have one) is no longer refused as changed by hand too much. Update the plugin on every computer you use: older versions refuse to edit a drawing made with this one.

### v1.0.2

*2026-12-20 · patch*

Pin shapes to images. While you drag an end of a line or block arrow, or a handle of a rectangle or ellipse, the slide's images show rings at their corners, side middles and center; drop it on one, and the shape follows when the image moves or changes size. Dropped anywhere else in an image, it stays free, so an arrow can point at part of a chart. Block arrows have Gap at pinned ends in the right-click menu too, and an end first pinned to an image stops 1 mm short of it. Pinning to images needs SlideMage 1.3.7; on older versions images show no rings and the rest works as before. Images placed by `\sectionfigure` or `sideimageframe` cannot be pinned to.

### v1.0.1

*2026-12-18 · patch*

Three fixes. Resizing a shape until its edge came close to its own text no longer pins the edge to that text. When a frame's `\end{...}` shares its line with other text, the drawing now goes inside the frame instead of after it (a drawing already placed after it moves back in the next time it is edited). If another program holds the clipboard, Ctrl+X no longer deletes the shapes without copying them: they stay, and a message says so.

### v1.0.0

*2026-12-16 · first public release*

The TikZ drawing plugin is public and in SlideMage's list of plugins: draw rectangles, ellipses, diamonds, triangles, lines, arrows, block arrows and text on the slide preview, pin them to words and to each other, set reveal steps, and get plain TikZ in the slide that you can edit by hand. It draws as v0.9.5 did.

### v0.1.1

*2026-12-05 · first release, a beta in the private repository*

Draw rectangles, ellipses and arrows on the slide preview; the slide gets one plain TikZ block you can edit by hand. Colors include the deck's theme colors, shown as the deck sets them; thicknesses show as lines and can be any number of points. The drawing lies on top of the slide's content. Step buttons show or hide a shape on each reveal step; a shape hidden on the last step is left out of the versions that show only the final page.

### v0.2.0

*2026-12-05 · a beta in the private repository*

Arrow tips to choose from: Stealth (now the default for new arrows), TikZ's own `->`, Latex, Triangle, Kite or none, at the end or at both ends; the preview's outline of an arrow shows its tip at the size TikZ draws it, and the line no longer pokes through a thick arrow's tip. Shapes can be moved in the drawing order (Bring forward/to front, Send backward/to back; PgUp, PgDn, with Shift to the front or back). With SlideMage 1.2.2-beta.2 or later the slide is typeset again after every change, so the preview no longer shows a moved shape twice while rendering after each save is off. A plain `\draw (a) -- (b);` line is now a shape you can edit.

### v0.3.0

*2026-12-05 · not released on its own; in 0.4.0*

Each end of a line has its own tip, and a new line has none: the Arrow tool is now Line (L), and the tip menu has a Start and an End section with the tips drawn large enough to tell apart (`{Latex}-{Kite}`, `<-` and the like are read and written). The tip button shows only for lines. The step buttons tell shown from hidden steps at a glance (filled, or an empty dashed box with the number struck through). Copy, cut and paste a shape with Ctrl+C, Ctrl+X, Ctrl+V or the right-click menu, as its TikZ line, on the same slide or another.

### v0.4.0

*2026-12-05 · a beta in the private repository*

Fill rectangles, ellipses and block arrows with any color the outline can have, with a transparency in per cent. Round a rectangle's corners. A new shape, the block arrow (B): a broad arrow that can be filled and outlined, with handles for its head and its shaft's width.

### v0.4.1

*2026-12-06 · a beta in the private repository*

The thickness menu offers 0, 0.5, 1, 1.5 and 2 pt, and new shapes are 1 pt. Two more tips: a filled circle (`Circle`) and a bar across the line (`Bar`). A shape stays selected after a change of tip, thickness or fill, and several changes can be made in a row while the render is on its way. The entries of the palette's menus have tooltips. A rectangle's or ellipse's handle dragged past the opposite side turns the box over instead of stopping there. The drawing tools show a cross cursor. A block arrow's tail and point pin to words too. While the page's words are not in yet, dragging a handle that could pin shows a note that pinning works once the slide has rendered. Pin a line's end to a word: drag the end onto a word of the slide and drop it there; the line then follows the word when the text changes. The word is wrapped in `\SMTikzword` and the end is written as that node (`(tdw1.south)`); dragging the end off the word or moving the line frees it again, and a word nothing points at is unwrapped. A line pinned to a word shown from a later step appears from that step too. Lines written by hand to `\SMTikzword` or `\SMTikzmark` nodes are shown and can be unpinned. An end dropped within 3 mm of a word is pinned to the nearest one; turn pinning off and on with the pin button of a selected line or the P key, and hold Ctrl while dragging for the opposite (a free end while pinning is on, a pinned one while it is off). Clicking a pinned line keeps its pins. Rectangle and ellipse handles pin too: a corner on a word puts both its sides there, a side handle only that side; the other sides stay where they are. Needs SlideMage 1.2.2-beta.2 for the page's words. Pin a line's or block arrow's end to a point of another shape (a box's corners, side middles and center; a line's ends and middle): the points show as rings while dragging, and the end follows the shape when it moves or is resized. The shape writes its points as named coordinates, and the drawing is kept valid TikZ (pinned shapes after their targets and on no step their targets are not drawn on; ends freed when their shape is deleted).

### v0.5.0

*2026-12-06 · a beta in the private repository*

Text in rectangles, ellipses and block arrows (the Text button or a double-click), written as a node in the shape's middle that wraps at its width; LaTeX works, a bare %, # or & is escaped. Dashed and dotted lines: TikZ's six patterns from the new line style button, for every shape. The text has its own color and size, and wrapping can be turned off (then only line breaks break it); Ctrl+B and Ctrl+I in the text dialog put the selection in \textbf or \textit. The right-click menu on a shape offers all it can carry: line color, thickness, line style, tips, fill, corners, text and the text's color, size, line spacing and wrapping. The text's line spacing (\linespread) is set in the text dialog or the right-click menu. A shape with a pinned side or end wraps its text too, at the width TikZ works out, and turning wrapping off sticks for it.

### v0.5.1

*2026-12-06 · a beta in the private repository*

The plugin brings three slides for the SlideMage manual: drawing and changing shapes, style, text and reveal steps, and arrows pinned to words and to other shapes. SlideMage 1.3 and later adds them to the manual while the plugin is installed and removes them when it is uninstalled; older SlideMage installs the plugin without them. build.py checks the slides and packs them, as the plugin template does.

### v0.6.0

*2026-12-07 · a beta in the private repository*

Curved lines: a selected line has a round handle in its middle; drag it sideways to bend the line into an arc, written as TikZ's `to[bend left=30]` (or `bend right`; past 90 degrees with a `looseness`). Drag it back onto the straight line, or pick Straighten in the right-click menu, to straighten it. The ends keep their tips and pins; a bent line's middle is no longer a point other lines can be pinned to. Hand-written `to[bend left]` lines are read too. While the page on show is one whose source text is not known yet (shown from the render store before the slide renders again), dragging an end that could pin shows the note that pinning works once the slide has rendered, instead of nothing.

### v0.7.0

*2026-12-07 · a beta in the private repository*

Labels on lines: a line takes text too (the Text button or a double-click), written halfway along it as `node[midway, sloped, above, align=center] {...}` between its ends, turned to the line's slope and never upside down. It sits above the line, below it (`below`), or on the line over a patch of the slide's background (`fill=c_canvas`), chosen in the text dialog or under Label place in the right-click menu; it has the text's color, size and line spacing, and follows a bent line's bulge. Free text: the Text tool (T) puts text on its own on the slide where you click, written as `\node[align=center] at (x,y) {...}`; it has a color (the Color menu, like a line's), a size and a line spacing, breaks only at its line breaks, moves like a shape, and is gone once its text is emptied. Select several shapes: Shift-click adds or removes one, a frame dragged over the page selects the shapes it holds whole, Ctrl+A all; dragging one moves them all (lines pinned between them stay pinned), and the arrow keys, Delete, copy, cut and the style menus act on all of them. Pasting several shapes keeps them all selected. Alignment guides: a dragged shape's edge or middle snaps onto another shape's or the page's when close, shown by a magenta guide (Alt drags freely). Align and distribute (right-click menu, several shapes selected): align left, center, right, top, middle or bottom, distribute horizontally or vertically; shapes with a pinned end or side stay put. More shapes: Diamond (D) and Triangle (A) tools draw the shape in the dragged box, written as a closed path of its corners (`... -- cycle`), with fill, rounded corners, text and points to pin lines to; the Ellipse and Diamond buttons show their shape. Rotate shapes: a round handle above a rectangle, diamond, triangle, ellipse or text turns it (Shift: in steps of 15°), as does Rotate in the right-click menu (a quarter turn either way, upright); written as `rotate around={...:(center)}`, the text turned with it. Several selected shapes have one frame with handles: they resize together (Shift keeps the proportions) and turn together about its middle (Shift: 15° steps); lines pinned between them stay pinned. The README shows a drawing on a typeset slide (made by `tools/readme_images.py`).

### v0.8.0

*2026-12-08 · a beta in the private repository*

Pictures with a description: select shapes and press the new picture button (or pick Make one picture with a description in the right-click menu), and they become one picture, written as SlideMage's `tikzillustration` with the id `<slide id>-tikz`. SlideMage's Images page lists it as `tikz:<id>` for a description (written by hand or drafted by the AI from a rendering of the picture alone), which screen readers, the transcript and the PDF's tags use. A click on one of its shapes selects the whole picture, shown with a dotted frame and its name; a second click selects that shape alone. Take out of the picture (or the button again) takes shapes out. A picture's lines pin only to its own shapes; the slide's other lines may pin to it. The manual slides show every tool with its button and an example of what it draws, the toolbar, the style buttons, and turning, arranging and describing shapes (three new slides, six in all); `tools/manual_images.py` makes their pictures.

### v0.8.1

*2026-12-08 · a beta in the private repository*

The manual slides with pictures render again: the pictures' credit named tools/manual_images.py, and its underscore stopped the slide ("Missing $ inserted"); it now reads "Own illustration (TikZ drawing plugin)." The manual slides ship as versions: their version line no longer ends in "+", so SlideMage's read-only manual no longer shows them as changed; build.py refuses a manual slide with a "+".

### v0.9.0

*2026-12-09 · a beta in the private repository*

Lines with kinks: right-click a line for Add a kink here (up to two), Remove this kink, Right-angle elbow (one or two kinks, level or upright first), Kink rounding and Straighten. A kinked line is written as plain TikZ, `(x1,y1) -- (x2,y2) -- ... `, and hand-written polylines are read as lines with kinks. Each kink has a diamond handle; on a right-angled line, dragging an end or a kink keeps the right angles (a single kink toggles its corner, the middle segment of two slides across), Shift drags it freely. A kink next to a pinned end that stands level or upright with it is tied to it by a `let` path, so the right angle survives the word moving. A new kink stands 5 mm off the line, and an elbow whose kinks would fall on its ends becomes a bracket, so ends and kinks can be picked apart. A kinked line's label sits on its longest segment; a kinked line is not bent, and offers only its ends to pin other lines to. Gap at pinned ends: a line's first end pinned to a word stops 1 mm short of it (`shorten <=1mm`, `shorten >=1mm`, the tip too), changed under Gap at pinned ends in the right-click menu (none, 0.5 to 3 mm, or any). The step row (Shown on steps) sits above the tools and no longer overlaps them when a shape is first selected.

### v0.9.1

*2026-12-10 · a beta in the private repository*

With a text on the slide, a line's ends can be dragged again (the drag stopped with an error), and a drag no longer follows the pointer onto the next slide.

### v0.9.2

*2026-12-10 · a beta in the private repository*

Free text offers points to pin lines to: while a line's or block arrow's end is dragged, a text note shows its corners, the middles of its sides and its center (a turned one its two corners and center), and an end dropped there stays pinned when the text moves. The note then names its node and its corners, `\node[align=center] (tds1) at (x,y) {...} (tds1.north west) coordinate (tds1-a) (tds1.south east) coordinate (tds1-b);`, so the line meets the text where TikZ sets it. The editor's guess of a text's box includes TikZ's padding around the text, so it shows these points where TikZ puts them.

### v0.9.3

*2026-12-10 · a beta in the private repository*

Right angles at the kinks: right-click a kinked line, whatever its number of kinks (a hand-written one too), and its segments run level and upright by turns, its ends where they were and each kink moved as little as it takes; a kink next to a pinned end is tied to it, so the right angle survives the word or shape moving.

### v0.9.4

*2026-12-10 · a beta in the private repository*

A word pinned in a formula keeps its math font: TikZ sets a node's content as text, so a number in `$...$` (or `\(...\)`, `\[...\]`, `equation`, `align`, ...) is now wrapped as `\SMTikzword{tdw1}{$0.04$}`, unwrapped as it was, and the plugin's earlier wrappers in math get their `$...$` the next time the drawing changes the slide. Drawings on slides with pauses: with `\pause` or `\conditionalpause[...]` before the drawing, its block starts with `\onslide<1->`, so its shapes show on every step and in place (before, they showed only on the last step and were misplaced on the steps before it); each shape's own steps still apply, and a line pinned to a word after pauses shows from that word's step on.

### v0.9.5

*2026-12-11 · a beta in the private repository*

A line with a comment after it (`... ;  % note`) is read as the line it is, so it can be selected, moved and pinned in the drawing again (before, the comment made it a line the plugin kept but could not edit). The comment stays after the line, also when the line changes; an escaped `\%` is not a comment.

---

Maintained by Stefan Palan · License GPL-3.0-or-later · [Source](https://github.com/SlideMage/slidemage-plugin-tikz-draw)
