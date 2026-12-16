# Wireframe Marking Flow — Marking UI Component IDs on Wireframes

## Supported formats

| Priority | Format | Handling |
|---------|-----------|-------|
| 1 | **HTML** (`.html`) | Automatic |
| 2 | **Excalidraw** (`.excalidraw`) | Automatic |
| 3 | **Image** (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Manual |
| 4 | **PDF** (`.pdf`) | Manual |
| 5 | **Other** | Manual |

---

## General process

### Step 1 — Copy the original file into the output dir (all formats)

Name the output file using this pattern:

```
[{WF_ID}]_{wireframe}_marked.{ext}   ← HTML, Excalidraw
[{WF_ID}]_{wireframe}.{ext}          ← Image, PDF, and other formats
```

`{WF_ID}` is taken from the ID of the corresponding Wireframe row in section **3. Screen Specification > 3.N WF-NN > Wireframe** of the SRS.

```bash
# HTML / Excalidraw
cp {original-path}/{wireframe}.{ext} \
   "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.{ext}"

# Image, PDF, and other formats
cp {original-path}/{filename}.{ext} \
   "{spec_dir}/wireframes/[{WF_ID}]_{filename}.{ext}"
```

**`Reference / Image`** in the Wireframe section always points to the copied file:
- HTML: `[[WF-NN]_{name}_marked.html](wireframes/[WF-NN]_{name}_marked.html)`
- Excalidraw: `[[WF-NN]_{name}_marked.excalidraw](wireframes/[WF-NN]_{name}_marked.excalidraw)`
- Image: `![Desc](wireframes/[WF-NN]_{filename}.ext)`
- Other formats: `[[WF-NN]_{filename}.ext](wireframes/[WF-NN]_{filename}.ext)`

After this step, **the original file must not be touched again**. All subsequent operations are performed on the copy in `wireframes/`.

---

### Step 2 — Process by format

#### HTML — Automatic

**2A — Identify and number UI Component IDs:**

Traverse the copy in document order, assigning `UI-NN` sequentially and continuously **top to bottom, left to right**. No skipped numbers, no going back to reassign old numbers. Assign in **a single pass only**. Multiple wireframes → the next WF continues from the last number of the previous WF (do not restart from UI-01).

**2B — Inject `data-component-id` into the copy:**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Register</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**2C — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_html.py \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.html" \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.html"
```

The script needs the `beautifulsoup4` package; missing → ask the user before installing (`shared/conventions.md` § Actions requiring confirmation).

---

#### Excalidraw — Automatic

**2A — Identify and number UI Component IDs:**

Sort elements by `y` then `x`, assigning `UI-NN` sequentially and continuously **top to bottom, left to right**. Skip `line`, `arrow`, and script-generated text labels (`id` starts with `__label_`). No skipped numbers, no going back to reassign old numbers. Assign in **a single pass only**. Multiple wireframes → the next WF continues from the last number of the previous WF (do not restart from UI-01).

**2B — Inject `customData.componentId` into the copy:**

```json
{
  "id": "abc123",
  "type": "rectangle",
  "x": 100, "y": 200,
  "customData": { "componentId": "UI-01" }
}
```

**2C — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_excalidraw.py \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw" \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw"
```

---

#### Image, PDF, and other formats — Manual

Display the following message after copying:

> ⚠️ **Wireframe is not HTML/Excalidraw — manual marking required**
>
> Please mark the UI Component IDs directly on the copied file in `wireframes/`:
> - **Image:** Use an image editor (Preview, Canva, Photoshop…) to add a `UI-NN` text label.
> - **PDF:** Use Adobe Acrobat or a PDF comment tool to add a `UI-NN` annotation.
> - **Other formats:** Mark it in the way that suits the corresponding tool.
