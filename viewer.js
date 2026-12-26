/* A click on a picture or video in a .media row shows it large, with an X at the top right to close it.
   Esc and a click next to it close it too. A click on the large picture shows it in full size, and back.
   Without this script the links still work: they open the bare file. */

const viewer = document.createElement("dialog");
viewer.className = "viewer";
viewer.innerHTML = `
  <button type="button" aria-label="Close"><svg viewBox="0 0 20 20"><path d="M2 2 18 18M18 2 2 18"/></svg></button>
  <div></div>`;
const stage = viewer.querySelector("div");
document.body.append(viewer);

document.addEventListener("click", event => {
  const link = event.target.closest(".media a");
  const small = link?.querySelector("img, video");
  if (!small || !/\.(jpg|png|webp|svg|mp4)$/.test(link.pathname)) return;
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;  // a new tab, window or download
  event.preventDefault();

  const large = document.createElement(small.localName);
  for (const name of ["alt", "aria-label", "poster"]) {
    if (small.hasAttribute(name)) large.setAttribute(name, small.getAttribute(name));
  }
  large.src = link.href;
  if (large.localName === "video") {
    large.controls = large.playsInline = large.autofocus = true;
    large.play().catch(() => {});  // a click allows sound; if a browser still refuses, the controls are there
  } else {
    large.onload = () => large.classList.toggle("larger", large.naturalWidth > large.width);
  }
  stage.replaceChildren(large);
  viewer.showModal();
});

viewer.addEventListener("click", ({ target, offsetX, offsetY }) => {
  if (target.localName === "video") return;
  if (target.localName !== "img") return viewer.close();  // the X, or the black area next to the picture
  if (!target.classList.contains("larger")) return;
  const x = offsetX / target.width, y = offsetY / target.height;
  target.classList.toggle("full");
  stage.scrollTo(x * target.width - stage.clientWidth / 2, y * target.height - stage.clientHeight / 2);
});

viewer.addEventListener("close", () => stage.replaceChildren());  // this also stops a video
