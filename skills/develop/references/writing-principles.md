## Content expression principles

* **Short to be easy to read:** The overall goal is a document that is easy to read, and shortness is an important criterion for achieving that. Every section, sentence, and table row must have a reason to exist; content that already exists in another document (steering, base-on, another spec file) is pointed to, not copied.
* **Complete but not redundant:** The document must contain enough information for the reader to understand, decide, or act within its scope; remove parts that are irrelevant, duplicated, or redundant. Do not cut necessary content — short, but it must be "sufficient and clear".
* **Lead to the point, don't go around it:** If the reader already has enough context, go straight to the main content. If the content depends on background, current state, the problem, or the goal, provide that information first — do not cut the lead-in just to be shorter if leaving it out makes the reader struggle to understand or misunderstand. Do not open with filler, long background, or irrelevant information.
* **Follow a logical flow:** When presenting an issue, default to `Overview → Detail` and `Symptom → Problem → [Cause / Goal] → Solution`.
* **Explain first, implementation after:** Do not present code/configuration before the reader understands the concept and purpose.
* **One idea per unit:** Each paragraph/section focuses on one main idea.
* **No information dumps:** Only include information that serves understanding, deciding, or acting.
* **Don't over-explain:** Do not explain what is obvious or irrelevant.
* **Don't under-explain:** Briefly explain the concepts needed to understand what follows.
* **Prioritize precision:** Avoid vague expressions like “đáng kể”, “tối ưu”, “hiệu quả”, “tốt hơn” when a more specific expression is possible.
* **Distinguish fact from inference:** Do not present assumptions/inferences/recommendations as facts.
* **Solutions must have reasons:** Every solution should be clearly tied to the problem it solves.
* **Keep common IT terms as-is:** Do not mechanically translate terms like `API`, `database`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`.
* **Don't over-localize:** Use the user's natural language, but keep specialized terms, technical terms, and expressions common in the field as-is; do not mechanically translate or localize terms that are normally used in their original language.
* **Avoid overly academic wording**: Use plain, easy-to-understand words, avoid overly lofty, academic words like "ngữ nghĩa", "tiền đề dữ liệu", "hàm ý", "kiến tạo".
* **Consistent terminology:** One concept uses only one name throughout.
* **Consistent abstraction level:** Do not jump abruptly between business, architecture, and implementation detail.
* **Prefer structure:** Use headings, bullets, tables, and code blocks when they make information easier to read.
* **Minimal but sufficient code:** Only include the code needed to illustrate or solve the problem.
* **State trade-offs when needed:** Do not present a solution as the absolute choice when important trade-offs exist.
* **Actions must be clear:** If the user needs to act, state clearly what to do and what the next step is.
* **Progressive disclosure:** Present information from core → necessary → detail → edge cases; do not pile all information up front.
* **Length matches complexity:** Simple problem → short answer; complex problem → expand accordingly.
* **Don't write to show the AI understands the problem:** Do not repeat requirements, insights, or conclusions just to make the output look complete.
