import { defineConfig } from 'astro/config';
import rehypeMermaid from 'rehype-mermaid';
import { sectionize, rewriteLinks } from './src/lib/rehype.mjs';

// SITE_URL and BASE_PATH are set by the deploy workflow. Locally the site
// builds at the root, so `npm run preview` works with no setup.
const base = process.env.BASE_PATH || '/';
const launchOptions = process.env.LB_CHROMIUM
  ? { executablePath: process.env.LB_CHROMIUM }
  : {};

export default defineConfig({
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
