# Novel recommendations

Recommend novels from a person's tastes (plots, genres, tropes, reference novels, a wish for hidden gems) rather than a half-remembered title. This adds no new tool: it is a workflow over [fenrir-realm](fenrir-realm.md), [sakuraze](sakuraze.md) and [novelight](novelight.md), with a way to report how well each match is supported. The full agent guide is [`lib/recommend/SKILL.md`](../lib/recommend/SKILL.md). For a remembered novel, use the source guides directly.

## Workflow

1. **Write a preference profile**: must-haves, nice-to-haves, things to avoid, reference novels, and whether they want well-known picks or hidden gems. For a reference novel, fetch its detail from whichever source carries it and describe what it has in common with the request. Do not search its title and call the results "similar". If no source carries it, say so. If the request is only a mood, ask one sharpening question.
2. **Search every supported source, labelled.** Unless a source is named, search all three, keep each candidate's source label, and say which sources you did and did not search. Resolve taxonomy names per source (they differ), but call the huge taxonomy lists once and search a saved copy. Run several short keyword searches from the must-haves and their synonyms. Fetch `detail` only for the few best candidates.
3. **Label every recommendation** with the evidence behind it:
   - **Strong match**: the synopsis or tags support every must-have.
   - **Partial match**: some are supported, and the rest are missing or unverified.
   - **Worth a look**: only a loose or tag-level similarity.
4. **Check for unwanted content** in each candidate's genres and tags: adult or mature ratings, and romance orientation or themes. Name any flag on the entry. Drop the candidate only when it breaks something the person wants to avoid. Fenrir and Novelight carry adult titles; Sakuraze lists only non-NSFW novels.
5. **Report coverage honestly**: which sources and how many queries or pages you covered, and that the results are the best found, not the full set.

If nothing reaches Strong, say so and show the best Partial matches rather than inflating them.

## Hidden gems

The sites give no reliable popularity measure, so never claim a story is "underrated" or "little known" as fact. Use only signals a tool returned (chapter count, last update, a rating or view field if one exists), name the signal, and phrase it as "few signs of a large readership in the data I could see". If a source returns no such signal, say it cannot support a hidden-gem filter and rank it on fit alone. Include strong fits even when well known.

Each entry needs the title, the source, the exact URL from the tool, and one or two sentences of evidence, with verified facts kept apart from inference.
