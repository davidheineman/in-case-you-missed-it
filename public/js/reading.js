const panel = document.querySelector("#filters");
const readingCount = document.querySelector("#reading-count");
const noResults = document.querySelector("#no-results");
const topics = [...panel.querySelectorAll("[data-topic]")];
const modalities = [...panel.querySelectorAll("[data-modality]")];
const highlightFilter = panel.querySelector(".highlight-filter");
const entryText = (row, selector) => row.querySelector(selector)?.textContent ?? "";
const blogs = document.querySelector("#blogs");
const blogCount = blogs?.querySelectorAll(".entry").length ?? 0;
const sections = [...document.querySelectorAll(".collection:not(#blogs)")].map((section) => ({
  section,
  sectionCount: section.querySelector("[data-section-count]"),
  months: [...section.querySelectorAll(".month")].map((month) => ({
    month,
    entries: [...month.querySelectorAll(".entry")].map((row) => ({
      row,
      tags: row.dataset.tags.split(" "),
      modality: row.dataset.modality,
      highlighted: row.classList.contains("entry-pick"),
    })),
  })),
}));

const toc = document.querySelector(".reading-toc");
const tocLinks = toc ? [...toc.querySelectorAll("a")].map((link) => ({
  link, target: document.getElementById(link.hash.slice(1)),
})) : [];
let visibleTocLinks = [];
let activeTocLink;
let tocFrame = 0;
const tocScrollOffset = 96;

function scheduleContentsPosition() {
  if (!toc || tocFrame) return;
  tocFrame = requestAnimationFrame(() => {
    tocFrame = 0;
    const first = visibleTocLinks[0];
    const firstTop = first?.target.getBoundingClientRect().top ?? Infinity;
    const sidebar = getComputedStyle(toc).position === "absolute";
    const reachedContents = window.scrollY > 0 && (sidebar
      ? firstTop <= tocScrollOffset
      : toc.getBoundingClientRect().top < window.innerHeight);
    let currentIndex = 0;
    let currentTop = firstTop;
    let nextTop;
    for (let i = 1; i < visibleTocLinks.length; i++) {
      const top = visibleTocLinks[i].target.getBoundingClientRect().top;
      if (top > tocScrollOffset) {
        nextTop = top;
        break;
      }
      currentIndex = i;
      currentTop = top;
    }
    toc.classList.toggle("is-before-months", !reachedContents);
    if (sidebar && visibleTocLinks.length > 1) {
      const fraction = nextTop && currentTop < tocScrollOffset
        ? (tocScrollOffset - currentTop) / (nextTop - currentTop) : 0;
      const progress = (currentIndex + fraction) / (visibleTocLinks.length - 1);
      toc.style.setProperty("--toc-progress", `${(100 * progress).toFixed(2)}%`);
    }
    const current = visibleTocLinks[currentIndex]?.link;
    if (current === activeTocLink) return;
    activeTocLink?.removeAttribute("aria-current");
    current?.setAttribute("aria-current", "location");
    activeTocLink = current;
  });
}

function updateContents() {
  if (!toc) return;
  visibleTocLinks = tocLinks.filter(({link, target}) => {
    const visible = target && !target.closest("[hidden]");
    link.parentElement.hidden = !visible;
    return visible;
  });
  toc.hidden = !visibleTocLinks.length;
  scheduleContentsPosition();
}

if (toc) {
  toc.classList.add("is-before-months");
  for (const {link, target} of tocLinks) {
    if (!target) continue;
    link.addEventListener("click", (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (event.detail === 0) {
        const heading = target.querySelector("h2") ?? target;
        heading.tabIndex = -1;
        heading.focus({preventScroll: true});
      }
      target.scrollIntoView();
    });
  }
  window.addEventListener("scroll", scheduleContentsPosition, {passive: true});
  window.addEventListener("resize", scheduleContentsPosition);
}

for (const middle of document.querySelectorAll(".author-middle")) {
  const before = middle.previousElementSibling;
  const after = middle.nextElementSibling;
  const revealed = document.createElement("span");
  revealed.className = "author-revealed";
  revealed.textContent = middle.textContent.slice(2, -2);
  const toggle = document.createElement("a");
  toggle.href = "#";
  toggle.className = "author-toggle";
  toggle.setAttribute("role", "button");
  const leading = document.createTextNode("");
  const trailing = document.createTextNode("");
  const setExpanded = (expanded) => {
    toggle.setAttribute("aria-expanded", String(expanded));
    if (expanded) toggle.replaceChildren(`${before.textContent}, `, revealed, `, ${after.textContent}`);
    else toggle.textContent = `... +${middle.dataset.count} more ...`;
    before.hidden = after.hidden = expanded;
    leading.data = trailing.data = expanded ? "" : " ";
  };
  setExpanded(false);
  middle.replaceWith(leading, toggle, trailing);
  toggle.addEventListener("click", (event) => {
    event.preventDefault();
    setExpanded(toggle.getAttribute("aria-expanded") !== "true");
  });
  toggle.addEventListener("keydown", (event) => {
    if (event.key === " ") {
      event.preventDefault();
      if (!event.repeat) toggle.click();
    }
  });
}

const notePreviews = [...document.querySelectorAll(".reading-note")].map((note, index) => {
  const body = document.createElement("div");
  body.className = "note-body";
  body.id = `reading-note-${index}`;
  body.tabIndex = -1;
  body.append(...note.childNodes);
  const more = document.createElement("button");
  more.type = "button";
  more.className = "note-more";
  more.textContent = "more";
  more.hidden = true;
  more.setAttribute("aria-label", "Show more of this comment");
  more.setAttribute("aria-controls", body.id);
  more.setAttribute("aria-expanded", "false");
  note.append(body, more);

  function expand() {
    body.classList.remove("note-preview");
    more.setAttribute("aria-expanded", "true");
    more.hidden = true;
  }
  more.addEventListener("click", () => {
    expand();
    body.focus({preventScroll: true});
  });
  body.addEventListener("focusin", (event) => {
    if (event.target !== body && body.classList.contains("note-preview")
        && event.target.getBoundingClientRect().bottom > body.getBoundingClientRect().bottom + 1) {
      expand();
    }
  });
  return {body, more};
});

function refreshNotePreviews() {
  const collapsed = notePreviews.filter(({body, more}) =>
    more.getAttribute("aria-expanded") === "false" && body.clientWidth > 0
  );
  for (const {body} of collapsed) body.classList.add("note-preview", "note-measuring");
  const overflow = collapsed.map(({body}) => body.scrollHeight > body.clientHeight + 1);
  collapsed.forEach(({body, more}, i) => {
    body.classList.remove("note-measuring");
    body.classList.toggle("note-preview", overflow[i]);
    more.hidden = !overflow[i];
  });
}

let notePreviewFrame = 0;
function scheduleNotePreviews() {
  if (notePreviewFrame) return;
  notePreviewFrame = requestAnimationFrame(() => {
    notePreviewFrame = 0;
    refreshNotePreviews();
  });
}

const preview = document.querySelector("#preview");
const previewInstitution = preview.querySelector(".preview-institution");
const tooltip = document.querySelector("#icon-tooltip");
const hover = window.matchMedia("(any-hover: hover) and (any-pointer: fine)");
const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
let previewRow = null;
const hidePreview = () => {
  preview.hidden = true;
  previewRow = null;
};

let hoveredMark = null;
const hideTooltip = () => {
  tooltip.hidden = true;
  hoveredMark = null;
};

function showTooltip(mark) {
  if (mark === hoveredMark) return;
  hoveredMark = mark;
  tooltip.textContent = mark.getAttribute("aria-label") || mark.getAttribute("alt");
  tooltip.hidden = false;
  const rect = mark.getBoundingClientRect();
  const left = Math.max(8, Math.min(rect.left, window.innerWidth - tooltip.offsetWidth - 8));
  const above = rect.top - tooltip.offsetHeight - 6;
  const top = above >= 8 ? above : rect.bottom + 6;
  tooltip.style.transform = `translate(${left}px, ${top}px)`;
}

function update() {
  const selectedTopic = topics.find((button) => button.getAttribute("aria-pressed") === "true")?.dataset.topic;
  const highlightedOnly = highlightFilter.getAttribute("aria-pressed") === "true";
  const selectedModalities = new Set(modalities
    .filter((button) => button.getAttribute("aria-pressed") === "true")
    .map((button) => button.dataset.modality));
  const matchesModality = (modality) => !selectedModalities.size || selectedModalities.has(modality);
  const showBlogs = matchesModality("blog");
  if (blogs) blogs.hidden = !showBlogs;
  let count = 0;
  for (const {section, sectionCount, months} of sections) {
    let matches = 0;
    for (const {month, entries} of months) {
      let monthMatches = 0;
      for (const {row, tags, modality, highlighted} of entries) {
        const visible = (!highlightedOnly || highlighted)
          && matchesModality(modality) && (!selectedTopic || tags.includes(selectedTopic));
        row.hidden = !visible;
        monthMatches += Number(visible);
      }
      month.hidden = monthMatches === 0;
      matches += monthMatches;
    }
    section.hidden = matches === 0;
    if (sectionCount) sectionCount.textContent = matches;
    count += matches;
  }
  noResults.hidden = count !== 0 || (!selectedTopic && !highlightedOnly && showBlogs && blogCount > 0);
  const visibleCount = String(count);
  if (readingCount.textContent !== visibleCount) readingCount.textContent = visibleCount;
  updateContents();
  hidePreview();
  hideTooltip();
  scheduleNotePreviews();
}

const filterReveal = document.querySelector(".filter-reveal");
if (filterReveal) {
  filterReveal.hidden = false;
  filterReveal.addEventListener("click", () => {
    panel.hidden = false;
    filterReveal.hidden = true;
    panel.querySelector("button").focus({preventScroll: true});
  }, {once: true});
} else {
  panel.hidden = false;
}
for (const button of topics) {
  button.addEventListener("click", () => {
    const activate = button.getAttribute("aria-pressed") !== "true";
    for (const topic of topics) {
      topic.setAttribute("aria-pressed", String(activate && topic === button));
    }
    update();
  });
}
for (const button of [...modalities, highlightFilter]) {
  button.addEventListener("click", () => {
    button.setAttribute("aria-pressed", String(button.getAttribute("aria-pressed") !== "true"));
    update();
  });
}
update();

document.querySelector("main").addEventListener("pointermove", (event) => {
  const isMouse = hover.matches && event.pointerType === "mouse";
  const mark = isMouse && event.target.closest(".marks [aria-label], .marks img[alt]");
  if (mark) showTooltip(mark);
  else hideTooltip();
  const row = isMouse && event.target.closest(".entry-link")?.closest(".entry");
  if (!row || row.dataset.kind === "blog" || reduced.matches) {
    hidePreview();
    return;
  }
  if (previewRow !== row) {
    previewRow = row;
    const glyph = row.querySelector(".kind use")?.getAttribute("href");
    const previewIcon = preview.querySelector(".icon");
    previewIcon.toggleAttribute("hidden", !glyph);
    if (glyph) previewIcon.querySelector("use").setAttribute("href", glyph);
    preview.querySelector(".preview-meta > span").textContent = row.dataset.label;
    preview.querySelector(".preview-host").textContent = row.dataset.host;
    preview.querySelector(".preview-title").textContent = row.querySelector(".entry-title").textContent;
    preview.querySelector(".preview-affiliations").textContent = row.dataset.affiliations || row.dataset.publisher || "";
    preview.querySelector(".preview-date").textContent = entryText(row, "time .sr-only");
    const logo = row.querySelector(".institution");
    const logoSrc = logo?.src;
    previewInstitution.hidden = !logoSrc;
    if (logoSrc) {
      previewInstitution.src = logoSrc;
      previewInstitution.alt = logo?.alt || row.dataset.affiliations || "";
    }
    preview.hidden = false;
  }
  const {clientX: x, clientY: y} = event;
  const {offsetWidth: width, offsetHeight: height} = preview;
  const left = x + width + 28 < window.innerWidth ? x + 18 : Math.max(12, x - width - 18);
  const top = y + height + 28 < window.innerHeight ? y + 16 : Math.max(12, y - height - 16);
  preview.style.transform = `translate(${left}px, ${top}px)`;
});
const hideOverlays = () => {
  hidePreview();
  hideTooltip();
};
document.querySelector("main").addEventListener("pointerleave", hideOverlays);
window.addEventListener("scroll", hideOverlays, {passive: true});
window.addEventListener("resize", hideOverlays);
window.addEventListener("resize", scheduleNotePreviews);
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") hideOverlays();
});
reduced.addEventListener("change", hidePreview);
hover.addEventListener("change", hideOverlays);

function revealReadingList() {
  refreshNotePreviews();
  document.documentElement.classList.replace("reading-loading", "reading-ready");
}

Promise.resolve(document.fonts?.ready).then(revealReadingList, revealReadingList);
