import { defineConfig } from 'astro/config';
import rehypeMermaid from 'rehype-mermaid';
import { sectionize, rewriteLinks } from './src/lib/rehype.mjs';

// SITE_URL and BASE_PATH are set by the deploy workflow. Locally the site
// builds at the root, so `npm run preview` works with no setup.
const base = process.env.BASE_PATH || '/';
const launchOptions = process.env.LB_CHROMIUM
  ? { executablePath: process.env.LB_CHROMIUM }
  : {};

// Book 0 pages that changed address; the old links keep working.
const moved = {
  'putting-it-live': 'deployment',
  'where-data-is-saved': 'database',
  'what-a-server-is': 'web-server',
  'ask-and-reply': 'http-and-api',
  'how-your-phone-finds-it': 'domain-dns-ip',
  'what-an-app-is': 'single-server',
};
const redirects = Object.fromEntries(
  Object.entries(moved).map(([from, to]) => [
    `/start/${from}`,
    `${base.replace(/\/?$/, '/')}start/${to}/`,
  ]),
);

export default defineConfig({
  redirects,
  site: process.env.SITE_URL || 'http://localhost:4321',
  base,
  trailingSlash: 'always',
  build: { format: 'directory' },
  markdown: {
    syntaxHighlight: false,
    rehypePlugins: [
      [rewriteLinks, { base }],
      [
        rehypeMermaid,
        {
          strategy: 'inline-svg',
          launchOptions,
          mermaidConfig: {
            theme: 'base',
            fontFamily: 'system-ui, sans-serif',
            flowchart: { useMaxWidth: true, htmlLabels: true },
            themeVariables: {
              fontSize: '15px',
              primaryColor: '#F1EDE5',
              primaryBorderColor: '#5B6268',
              primaryTextColor: '#1B1F23',
              lineColor: '#5B6268',
            },
          },
        },
      ],
      sectionize,
    ],
  },
});
