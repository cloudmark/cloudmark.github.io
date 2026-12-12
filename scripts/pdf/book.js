// Turns a built post into the book edition: an opener, a contents page with page numbers, numbered links, a colophon.
// scripts/post-pdfs.py sets window.BOOK = { url, date, cover, pages } before this runs. `pages` (the page each heading
// is on) comes from a first printing, so the script prints twice.
(function () {
  var B = window.BOOK, $ = function (s, r) { return (r || document).querySelector(s); };
  document.documentElement.setAttribute('data-theme', 'light');
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  addEventListener('DOMContentLoaded', function () {
    var article = $('.article'), prose = $('.prose'), title = $('h1.pt').textContent.trim();
    var book = el('main', 'book'); book.setAttribute('style', article.getAttribute('style') || '');

    // The opener. "Title: the rest" becomes a title and a subtitle.
    var cut = title.indexOf(': '), main = cut > 0 ? title.slice(0, cut) : title, sub = cut > 0 ? title.slice(cut + 2) : '';
    var series = $('.series-link'), theme = $('.part-of .badge b'), kick = series ? series.textContent : theme ? theme.textContent : '';
    var dek = $('.a-head .dek'), open = el('section', 'opener');
    open.innerHTML = (B.cover ? '<img class="art" alt="" src="' + B.cover + '">' : '') + '<div class="bar"></div><div class="words">' +
      '<p class="kicker">' + esc(kick) + '</p><h1' + (main.length > 38 ? ' class="long"' : main.length > 20 ? ' class="mid"' : '') + '>' + esc(main) + (sub ? '<span class="sub">' + esc(sub) + '</span>' : '') + '</h1>' +
      (dek ? '<p class="dek">' + dek.innerHTML + '</p>' : '') +
      '<div class="foot"><span>Mark Galea<br>' + B.date + '</span><span class="mark">cloudmark</span></div></div>';
    book.appendChild(open);

    // Numbered sections and the contents.
    var heads = [].slice.call(prose.querySelectorAll('h2[id]'));
    if (heads.length >= 4) {
      var toc = el('nav', 'toc', '<h2>Contents</h2>'), ol = el('ol');
      heads.forEach(function (h, i) {
        var page = B.pages[i];
        ol.appendChild(el('li', '', '<a href="#' + h.id + '"><span class="n">' + (i + 1) + '</span><span class="label"></span><span class="p">' + (page || '') + '</span></a>'));
        h.insertBefore(el('span', 'n', i + 1), h.firstChild);
      });
      toc.appendChild(ol); book.appendChild(toc);
    }

    // A large first letter, when the post opens with an ordinary paragraph.
    var first = [].filter.call(prose.children, function (e) { return !/^(STYLE|SCRIPT)$/.test(e.tagName); })[0];
    if (first && first.tagName === 'P' && !$('img', first) && first.firstChild && first.firstChild.nodeType === 3 && /^\s*[A-Z]/.test(first.textContent)) first.className += ' lead-in';

    // Short listings stay on one page; long lines may use the margin; a line which introduces something stays with it.
    prose.querySelectorAll('div.highlighter-rouge, pre').forEach(function (p) {
      var lines = p.textContent.trim().split('\n'), longest = Math.max.apply(null, lines.map(function (l) { return l.length; }));
      if (lines.length <= 22) p.classList.add('short');
      if (longest > 94) p.classList.add('broad');
    });
    [].forEach.call(prose.children, function (e) { if (e.tagName === 'P' && (/:\s*$/.test(e.textContent) || (e.nextElementSibling && /^(UL|OL)$/.test(e.nextElementSibling.tagName)))) e.classList.add('keep'); });

    // Tables of three columns or more may use the margin.
    prose.querySelectorAll('table').forEach(function (t) { if (t.rows[0] && t.rows[0].cells.length > 2) t.classList.add('broad'); });

    // Links get a number in the text and their address in a list at the end.
    var seen = {}, list = el('ol'), n = 0;
    prose.querySelectorAll('a[href]').forEach(function (a) {
      var href = a.getAttribute('href');
      if (/^(#|mailto:)/.test(href) || $('img', a)) return;
      var url = new URL(href, B.url).href;
      a.href = url;
      if (!seen[url]) { seen[url] = ++n; list.appendChild(el('li', '', '<span class="n">' + n + '</span><a href="' + esc(url) + '">' + esc(decodeURI(url)) + '</a>')); }
      a.insertAdjacentHTML('afterend', '<sup class="ref">' + seen[url] + '</sup>');
    });

    book.appendChild(prose);
    // Trees of formulas are measured against the paper (136mm of text, 166mm with the margin), not the window.
    var mm = 96 / 25.4;
    function fitTrees() {
      prose.querySelectorAll('.tree').forEach(function (t) {
        var list = t.firstElementChild; list.style.width = 'max-content';
        var wide = list.getBoundingClientRect().width; list.style.width = '';
        if (wide > 136 * mm) t.classList.add('broad');
        if (wide > 166 * mm) list.style.zoom = 166 * mm / wide * .99;
      });
    }
    // The script only keeps a PDF whose title says the page was finished: maths drawn, fonts and pictures there.
    var maths = new Promise(function (done) { window.MathJax ? MathJax.Hub.Register.StartupHook('End', done) : done(); });
    var loaded = new Promise(function (done) { addEventListener('load', done); });
    function nameSections() {                 // only now, because a heading may hold maths
      book.querySelectorAll('.toc .label').forEach(function (label, i) {
        var copy = heads[i].cloneNode(true);
        copy.querySelectorAll('.n, script, .MathJax_Preview, .MJX_Assistive_MathML').forEach(function (e) { e.remove(); });
        label.innerHTML = copy.innerHTML;
      });
    }
    Promise.all([maths, loaded]).then(function () { return document.fonts.ready; }).then(function () { nameSections(); fitTrees(); document.title += ' [finished]'; });
    if (n) { var links = el('section', 'links-list', '<h2>Links</h2>'); links.appendChild(list); book.appendChild(links); }
    book.appendChild(el('footer', 'colophon', '<p>First published on ' + B.date + ' at <a href="' + B.url + '">' + B.url.replace('https://', '') + '</a>, where you will find the latest version.</p><p>Set in Newsreader, Source Serif, Albert Sans and Iosevka.</p>'));
    document.body.innerHTML = ''; document.body.appendChild(book);
  });
})();
