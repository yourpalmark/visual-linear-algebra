// Attaches the Python kernel to a live lesson on a student's first visit.
//
// JupyterLite registers its Pyodide kernel while the page is still loading. On a first visit the
// registration can come after the page has already asked which kernels exist, and it does not ask
// again for about a minute: the student gets a "Select Kernel" dialog offering only "No Kernel".
// This closes that dialog, asks again until the kernel is there, then attaches it.
//
// `window.jupyterapp` exists because jupyter-lite.json sets `exposeAppInBrowser`.
(function () {
  const KERNEL = "python";
  const RETRY_MS = 500;
  const GIVE_UP_AFTER_MS = 60_000;
  const started = Date.now();

  // The dialog built from the empty list offers "No Kernel" and nothing else, so there is nothing
  // for the student to choose. A dialog with real choices is left alone.
  function closeEmptyKernelDialog() {
    const dialog = document.querySelector(".jp-Dialog");
    if (dialog?.querySelectorAll("select option").length === 1) {
      dialog.querySelector(".jp-mod-reject")?.click();
    }
  }

  async function attachKernel() {
    const app = window.jupyterapp;
    const context = app?.shell.currentWidget?.sessionContext;
    if (context?.session?.kernel) return true; // the usual case: nothing to do
    closeEmptyKernelDialog();
    if (!context?.isReady) return false;

    const specs = app.serviceManager.kernelspecs;
    await specs.refreshSpecs();
    if (!specs.specs?.kernelspecs[KERNEL]) return false;

    await context.changeKernel({ name: KERNEL });
    console.info("live-kernel: attached the kernel after a late registration");
    return true;
  }

  async function retry() {
    let attached = false;
    try {
      attached = await attachKernel();
    } catch (error) {
      console.warn("live-kernel:", error);
    }
    if (!attached && Date.now() - started < GIVE_UP_AFTER_MS) setTimeout(retry, RETRY_MS);
  }

  retry();
})();
