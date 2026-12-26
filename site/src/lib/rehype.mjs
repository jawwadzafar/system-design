// Two small rehype plugins. No dependencies.

function slugify(text) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
}

function textOf(node) {
  if (node.type === 'text') return node.value;
  return (node.children || []).map(textOf).join('');
}

function walk(node, fn) {
  fn(node);
  for (const child of node.children || []) walk(child, fn);
}

// Wrap each h2 and what follows it in <section class="sec s-<slug>">, so the
// fixed anatomy (short answer, going deeper, sources) can be styled.
export function sectionize() {
  return (tree) => {
    const out = [];
    let current = null;
    for (const node of tree.children) {
      if (node.type === 'element' && node.tagName === 'h2') {
        const id = node.properties?.id || slugify(textOf(node));
        node.properties = { ...node.properties, id };
        current = {
          type: 'element',
          tagName: 'section',
          properties: { className: ['sec', `s-${id}`] },
          children: [node],
        };
        out.push(current);
      } else if (current) {
        current.children.push(node);
      } else {
        out.push(node);
      }
    }
    tree.children = out;
  };
}

// Content links to other pages as relative Markdown files, so they work on
// GitHub. On the site they become page addresses. External links are marked.
export function rewriteLinks({ base = '/' } = {}) {
  const root = base.endsWith('/') ? base : `${base}/`;
  return (tree) => {
    walk(tree, (node) => {
      if (node.type !== 'element' || node.tagName !== 'a') return;
      const href = node.properties?.href;
      if (typeof href !== 'string') return;
      if (/^https?:/.test(href)) {
        node.properties.rel = ['noopener'];
        return;
      }
      const m = href.match(/^(?:\.\/|\.\.\/(decisions|foundations|blocks|cases|start)\/)?([a-z0-9-]+)\.md(#.*)?$/);
      if (m) {
        const kind = m[1] || null;
        node.properties['data-kind'] = kind || 'same';
        node.properties.href = `${kind ? `${root}${kind}/` : '../'}${m[2]}/${m[3] || ''}`;
      }
    });
  };
}
