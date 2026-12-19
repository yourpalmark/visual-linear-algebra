// Adds "Run this lesson live" to every page of the reading site.
// Each page's own JSON (`<slug>.json`) names the notebook it came from, so no list of lessons
// is kept here: the button works for any lesson the build adds.
(function () {
  const root = new URL(".", document.currentScript.src).href; // folder this script is served from
  const BUTTON_ID = "run-live";

  async function liveUrlForThisPage() {
    const slug = location.pathname.slice(new URL(root).pathname.length).replace(/\/$/, "") || "index";
    const page = await (await fetch(`${root}${slug}.json`)).json();
    const notebook = page.location.split("/").pop();
    return `${root}live/notebooks/index.html?path=${notebook}`;
  }

  async function update() {
    let button = document.getElementById(BUTTON_ID);
    try {
      const url = await liveUrlForThisPage();
      if (!button) {
        button = document.createElement("a");
        button.id = BUTTON_ID;
        button.textContent = "Run this lesson live";
        button.title = "Opens this lesson in your browser with working sliders. Python loads inside your browser the first time.";
        button.target = "_blank";
        button.rel = "noopener";
        document.body.appendChild(button);
      }
      button.href = url;
    } catch {
      button?.remove(); // a page with no lesson behind it (search results, 404) gets no button
    }
  }

  // The site changes pages without reloading, so look again whenever the address changes.
  let last = "";
  setInterval(() => {
    if (location.pathname !== last) {
      last = location.pathname;
      update();
    }
  }, 400);
})();
