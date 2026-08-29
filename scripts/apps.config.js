/**
 * Canonical registry of every deployable unit in the toolkit.
 *
 * scripts/sync-public.js reads this list to know what to build and where to
 * copy it inside public/. This file is the single place that knows about
 * every app — adding, editing, or removing one app's entry must never
 * require touching another app's entry or its folder.
 *
 * type: 'vite'  -> a React/Vite project with its own package.json + dist/.
 *                  Built independently via `npm run build` inside its folder.
 * type: 'file'  -> one or more static HTML files copied as-is, no build step.
 *
 * extraFiles / extraDirs (vite only): files or folders that live in the app's
 * root (PDFs, guides, images) but aren't part of the Vite build, so they have
 * to be copied alongside dist/ by hand.
 *
 * rootFiles (rare, opt-in only): a file that must also land at the SITE
 * ROOT rather than inside the app's own folder, because another app links to
 * it by absolute path. This is for genuinely shared static assets only
 * (see the templates.xlsx note below) — never add an entry here to work
 * around a real cross-app dependency. If two apps need to share logic,
 * that's a sign they should not be sharing it at runtime.
 */
module.exports = [
  {
    name: 'shared',
    dest: 'shared',
    type: 'file',
    files: [
      { src: 'shared/auth.js', dest: 'auth.js' },
      { src: 'shared/auth-modal.js', dest: 'auth-modal.js' },
      { src: 'shared/auth-modal.css', dest: 'auth-modal.css' },
      { src: 'shared/auth-header.js', dest: 'auth-header.js' },
      { src: 'shared/auth-header.css', dest: 'auth-header.css' },
    ],
  },
  {
    name: 'homepage',
    dest: '.',
    type: 'file',
    files: [{ src: 'index.html', dest: 'index.html' }],
  },
  {
    name: '7-QC-Tools',
    dest: '7-QC-Tools',
    type: 'vite',
    buildCmd: 'npm run build',
    distDir: '7-QC-Tools/dist',
    landing: '7-QC-Tools/landing.html',
    extraFiles: [
      '7QC-Free.html',
      'fishbone.png',
      'Cause & Effect Diagram — Tool 02 of the 7 QC Tools.pdf',
      'Histogram.pdf',
      'Histogram (3).pdf',
    ],
    // 7-QC-Tools/src/components/Home.tsx links to an absolute "/templates.xlsx".
    // This is the one deliberate shared static asset in the toolkit — a
    // downloadable file, never edited at runtime, referenced by absolute URL.
    // It is not a shared code/runtime dependency.
    rootFiles: [{ src: '7-QC-Tools/Templates.xlsx', dest: 'templates.xlsx' }],
  },
  {
    name: 'VSM',
    dest: 'VSM',
    type: 'vite',
    buildCmd: 'npm run build',
    distDir: 'VSM/dist',
    landing: 'VSM/landing.html',
    extraFiles: ['VSM_Calculation_Guide__KAIZEN_ACADEMY.pdf'],
    extraDirs: ['docs'],
  },
  {
    name: 'TPM',
    dest: 'TPM',
    type: 'vite',
    buildCmd: 'npm run build',
    distDir: 'TPM/dist',
    extraFiles: ['TPM_KPI_Guide.md'],
  },
  {
    // Swapped from a Vite/React build to a single self-contained HTML file
    // (React inlined, no build step) — matches the single-file pattern the
    // rest of the static tools already use. The old Vite project still
    // lives in DOE-Navigator/src, DOE-Navigator/dist etc. but is no longer
    // part of the deploy path; left in place rather than deleted in case
    // it's wanted again.
    name: 'DOE-Navigator',
    dest: 'DOE-Navigator',
    type: 'file',
    files: [
      { src: 'DOE-Navigator/index.html', dest: 'index.html' },
      { src: 'DOE-Navigator/app.html', dest: 'app.html' },
      {
        src: 'DOE-Navigator/Douglas-C.-Montgomery-Design-and-Analysis-of-Experiments-Wiley-2012.pdf',
        dest: 'Douglas-C.-Montgomery-Design-and-Analysis-of-Experiments-Wiley-2012.pdf',
      },
    ],
  },
  {
    name: 'Accounting',
    dest: 'Accounting',
    type: 'file',
    files: [
      { src: 'Accounting/index.html', dest: 'index.html' },
      { src: 'Accounting/app.html', dest: 'app.html' },
    ],
  },
  {
    name: 'Flow Simulation',
    dest: 'Flow Simulation',
    type: 'file',
    files: [
      { src: 'Flow Simulation/index.html', dest: 'index.html' },
      { src: 'Flow Simulation/app.html', dest: 'app.html' },
      { src: 'Flow Simulation/Flow_Simulation_Free.html', dest: 'Flow_Simulation_Free.html' },
    ],
  },
  {
    name: 'Queue',
    dest: 'Queue',
    type: 'file',
    files: [{ src: 'Queue/index.html', dest: 'index.html' }],
  },
  {
    name: 'VSM Studio',
    dest: 'VSM-Studio',
    type: 'file',
    files: [
      { src: 'VSM Studio/index.html', dest: 'index.html' },
      { src: 'VSM Studio/app.html', dest: 'app.html' },
      { src: 'VSM Studio/support.js', dest: 'support.js' },
    ],
  },
  {
    name: 'survey',
    dest: 'survey',
    type: 'file',
    files: [
      { src: 'survey/index.html', dest: 'index.html' },
      { src: 'survey/app.html', dest: 'app.html' },
      { src: 'survey/results.html', dest: 'results.html' },
    ],
    // This app also depends on functions/src/index.ts (the /api/submitSurvey
    // and /api/surveyResult routes) and firestore.rules. Deploying "survey"
    // only syncs the two static files — deploy functions separately with
    // `firebase deploy --only functions` when those routes change.
  },
  {
    name: 'Academy-Feedback',
    dest: 'Academy-Feedback',
    type: 'file',
    files: [
      { src: 'Academy-Feedback/index.html', dest: 'index.html' },
    ],
    // This app depends on the /api/submitAcademyFeedback endpoint in
    // functions/src/index.ts. Deploy functions separately when that route changes.
  },
  {
    name: 'kaizen-sensei',
    dest: 'kaizen-sensei',
    type: 'file',
    files: [
      { src: 'kaizen-sensei/index.html', dest: 'index.html' },
      { src: 'kaizen-sensei/app.html', dest: 'app.html' },
    ],
    // The chat API depends on the /api/senseiChat route in functions/src/index.ts.
  },
  {
    name: 'BPMN Studio',
    dest: 'BPMN-Studio',
    type: 'file',
    files: [
      { src: 'BPMN Studio/index.html', dest: 'index.html' },
      { src: 'BPMN Studio/app.html', dest: 'app.html' },
      { src: 'BPMN Studio/bpmn-studio.css', dest: 'bpmn-studio.css' },
      { src: 'BPMN Studio/bpmn-studio.js', dest: 'bpmn-studio.js' },
    ],
    // Depends on /api/bpmnGenerate, /api/bpmnEnhance, /api/bpmnSop, /api/generate-bpmn-report in functions/src/index.ts.
  },
  {
    name: '5S',
    dest: '5S',
    type: 'file',
    files: [
      { src: '5S/5s-landing-page.html', dest: 'index.html' },
      { src: '5S/5s-app-v2.html', dest: 'app.html' },
    ],
  },
  {
    name: 'Capacity to Cash',
    dest: 'capacity-to-cash',
    type: 'file',
    files: [
      { src: 'Lean accounting capacity to cash/landing.html', dest: 'index.html' },
      { src: 'Lean accounting capacity to cash/app.html', dest: 'app.html' },
      { src: 'Lean accounting capacity to cash/ctc.html', dest: 'ctc.html' },
    ],
  },
];
