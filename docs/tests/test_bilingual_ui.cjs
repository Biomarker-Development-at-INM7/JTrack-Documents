const fs = require('fs');
const path = require('path');
const vm = require('vm');
const assert = require('assert');
const root = path.resolve(process.argv[2]);
class Element {
  constructor(tag) { this.tagName = tag; this.children = []; this.textContent = ''; }
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) { this.children = nodes; }
}
const flatten = element => [element, ...element.children.flatMap(flatten)];
for (const language of ['en', 'de']) {
  const output = new Element('div');
  const context = { window: {}, Search: {}, URLSearchParams,
    document: { readyState: 'loading',
      getElementById: id => id === 'search-results' ? output : null,
      createElement: tag => new Element(tag),
      createTextNode: text => Object.assign(new Element('text'), { textContent: text }),
      addEventListener: (_, handler) => { context.initialize = handler; }
    }
  };
  vm.createContext(context);
  const staticDir = path.join(root, language, '_static');
  for (const filename of ['jtrack-ui-data.js', 'search-context-data.js', 'search-context.js'])
    vm.runInContext(fs.readFileSync(path.join(staticDir, filename), 'utf8'), context);
  context.initialize();
  context.Search.performSearch(language === 'de' ? 'Berechtigungen' : 'permissions');
  let elements = flatten(output);
  assert(elements.some(e => e.textContent === (language === 'de' ? 'Suchergebnisse' : 'Search Results')));
  assert(elements.some(e => e.className === 'highlighted'));
  const groups = elements.filter(e => e.tagName === 'details');
  assert(groups.length > 0);
  const counts = groups.map(group => group.children[1].children.length);
  assert.deepStrictEqual(counts, counts.slice().sort((a,b) => b-a));
  assert(elements.some(e => e.textContent.includes(language === 'de' ? 'Texttreffer' : 'text matches')));
  context.Search.performSearch('zzzz-no-such-word');
  assert(flatten(output).some(e => e.textContent === context.window.JTRACK_UI.no_matches));
}
const link = { href: 'file:///preview/de/Social.html', addEventListener: (_,fn) => { link.click = fn; } };
const location = { href: 'file:///preview/en/Social.html?q=test#social-permissions', search: '?q=test', hash: '#social-permissions' };
const context = { URL, window: { location, addEventListener: (_,fn) => { context.hashchange = fn; } },
  document: { querySelectorAll: () => [link], addEventListener: (_,fn) => fn() } };
vm.createContext(context);
vm.runInContext(fs.readFileSync(path.join(root, 'en/_static/language-switcher.js'), 'utf8'), context);
assert.strictEqual(link.href, 'file:///preview/de/Social.html?q=test#social-permissions');
location.hash = '#active-labeling-ios'; context.hashchange();
assert(link.href.endsWith('?q=test#active-labeling-ios'));
console.log('PASS: English/German search UI, translated results, highlighting, count ordering, no-result messages, and switcher section/query retention.');
