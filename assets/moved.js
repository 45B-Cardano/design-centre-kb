/* design.45b.io/pages - knowledgebase pages that were renamed: the old route
   forwards to the new one (the shell, index.html, reads this list before
   Docsify starts). A Docsify route sits after the '#', which the browser never
   sends to a server, so lnk.45b.io's contextual redirects cannot serve these;
   lnk's admin page "Contextual redirects" lists this file and links each entry.
   Keep the value below plain JSON: lnk reads it as JSON.
   Each entry may be removed from its removable_from month, about two years
   after the rename, once old links have stopped circulating. */
window.KB_MOVED = [
  {"from": "lay-of-the-land-videos", "to": "ucd-and-usability", "renamed": "2026-12-22", "removable_from": "2028-12", "what": "User-Centered Design and 10 UI Design usability heuristics"}
];
