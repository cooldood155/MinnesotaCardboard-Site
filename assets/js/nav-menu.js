// @ts-check
// The Menu button in the header (_includes/header.html). When the pages don't
// fit on one line (a phone, a narrow window), they go in a list under the
// header that the button opens and closes. When fit button hides.
//
// It runs right after the header (not deferred) so a phone never shows the
// wrapped pages first. Without JavaScript the pages just wrap.

/** @type {HTMLElement | null} */
const siteHeader = document.querySelector(".site-header");

/** @type {HTMLElement | null} */
const siteNav = document.getElementById("site-nav");

/** @type {HTMLButtonElement | null} */
const menuButton = document.querySelector("button[data-menu-button]");

if (siteHeader && siteNav && menuButton) {
  const header = siteHeader;
  const nav = siteNav;
  const button = menuButton;
  const label = button.querySelector("[data-menu-label]");

  /** @param {boolean} open */
  const setMenuOpen = (open) => {
    header.classList.toggle("is-open", open);
    button.setAttribute("aria-expanded", String(open));
    if (label) label.textContent = open ? "Close" : "Menu";
  };

  const pagesFit = () => {
    /** @type {NodeListOf<HTMLElement>} */
    const links = nav.querySelectorAll(".page-link");
    const shown = Array.from(links).filter((link) => !link.hidden);
    const first = shown[0];
    const last = shown[shown.length - 1];
    if (!first || !last) return true;
    return last.offsetTop - first.offsetTop < 4;
  };

  const updateMenu = () => {
    const wasCollapsed = header.classList.contains("is-collapsed");
    header.classList.remove("is-collapsed");
    const collapse = !pagesFit();
    header.classList.toggle("is-collapsed", collapse);
    if (!collapse || !wasCollapsed) setMenuOpen(false);
  };

  let resizeFrame = 0;
  const updateMenuSoon = () => {
    cancelAnimationFrame(resizeFrame);
    resizeFrame = requestAnimationFrame(updateMenu);
  };

  button.addEventListener("click", () => {
    setMenuOpen(!header.classList.contains("is-open"));
  });

  nav.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement) setMenuOpen(false);
  });

  document.addEventListener("click", (event) => {
    if (!header.classList.contains("is-open")) return;
    if (event.target instanceof Node && header.contains(event.target)) return;
    setMenuOpen(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !header.classList.contains("is-open")) return;
    setMenuOpen(false);
    button.focus();
  });

  window.addEventListener("resize", updateMenuSoon);
  // The theme button shows (and fonts load) after this runs, which can push
  // the pages onto another line.
  document.addEventListener("DOMContentLoaded", updateMenu);
  window.addEventListener("load", updateMenu);
  updateMenu();
}
